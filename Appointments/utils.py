"""
Utility Functions For Appointments App
"""

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from datetime import datetime, timedelta, timezone
from django.conf import settings
from django.utils import timezone as django_timezone


def create_google_calendar_event(appointment):
    """
    Create Google Calendar Events For Doctor And Patient
    """
    
    # Create Event For Doctor
    if appointment.Doctor.GoogleAccessToken:
        try:
            doctor_event_id = _create_calendar_event(
                user=appointment.Doctor,
                summary=f"Appointment With {appointment.Patient.get_full_name() or appointment.Patient.username}",
                description=f"Patient: {appointment.Patient.get_full_name() or appointment.Patient.username}\nContact: {appointment.Patient.Email}",
                start_time=appointment.TimeSlot.StartTime,
                end_time=appointment.TimeSlot.EndTime,
                date=appointment.Date
            )
            appointment.DoctorCalendarEventId = doctor_event_id
        except Exception as e:
            print(f"Failed To Create Doctor Calendar Event: {str(e)}")
    
    # Create Event For Patient
    if appointment.Patient.GoogleAccessToken:
        try:
            patient_event_id = _create_calendar_event(
                user=appointment.Patient,
                summary=f"Appointment With Dr. {appointment.Doctor.get_full_name() or appointment.Doctor.username}",
                description=f"Doctor: Dr. {appointment.Doctor.get_full_name() or appointment.Doctor.username}\nSpecialization: {appointment.Doctor.doctor_profile.Specialization}\nContact: {appointment.Doctor.Email}",
                start_time=appointment.TimeSlot.StartTime,
                end_time=appointment.TimeSlot.EndTime,
                date=appointment.Date
            )
            appointment.PatientCalendarEventId = patient_event_id
        except Exception as e:
            print(f"Failed To Create Patient Calendar Event: {str(e)}")
    
    # Save Event IDs
    appointment.save()


def _create_calendar_event(user, summary, description, start_time, end_time, date):
    """
    Internal Function To Create Calendar Event
    """
    
    # Build Credentials
    credentials = Credentials(
        token=user.GoogleAccessToken,
        refresh_token=user.GoogleRefreshToken,
        token_uri='https://oauth2.googleapis.com/token',
        client_id=settings.GOOGLE_CLIENT_ID,
        client_secret=settings.GOOGLE_CLIENT_SECRET
    )
    
    # Build Calendar Service
    service = build('calendar', 'v3', credentials=credentials)
    
    # Combine Date And Time - Assume Times Are In Local Timezone
    # Get local Timezone
    local_tz = datetime.now().astimezone().tzinfo
    
    start_datetime = datetime.combine(date, start_time, tzinfo=local_tz)
    end_datetime = datetime.combine(date, end_time, tzinfo=local_tz)
    
    # Convert to UTC for Google Calendar API
    start_datetime_utc = start_datetime.astimezone(timezone.utc)
    end_datetime_utc = end_datetime.astimezone(timezone.utc)
    
    # Create Event
    event = {
        'summary': summary,
        'description': description,
        'start': {
            'dateTime': start_datetime_utc.isoformat(),
            'timeZone': 'UTC',
        },
        'end': {
            'dateTime': end_datetime_utc.isoformat(),
            'timeZone': 'UTC',
        },
        'reminders': {
            'useDefault': False,
            'overrides': [
                {'method': 'email', 'minutes': 24 * 60},
                {'method': 'popup', 'minutes': 30},
            ],
        },
    }
    
    # Insert Event
    created_event = service.events().insert(calendarId='primary', body=event).execute()
    
    return created_event.get('id')


def get_google_auth_url():
    """
    Generate Google OAuth2 Authorization URL
    """
    from google_auth_oauthlib.flow import Flow
    
    flow = Flow.from_client_config(
        {
            "web": {
                "client_id": settings.GOOGLE_CLIENT_ID,
                "client_secret": settings.GOOGLE_CLIENT_SECRET,
                "auth_uri": "https://accounts.google.com/o/oauth2/auth",
                "token_uri": "https://oauth2.googleapis.com/token",
                "redirect_uris": [settings.GOOGLE_REDIRECT_URI]
            }
        },
        scopes=settings.GOOGLE_SCOPES
    )
    
    flow.redirect_uri = settings.GOOGLE_REDIRECT_URI
    
    authorization_url, state = flow.authorization_url(
        access_type='offline',
        include_granted_scopes='true',
        prompt='consent'
    )
    
    return authorization_url, state


def handle_google_callback(authorization_response, state):
    """
    Handle Google OAuth2 Callback
    """
    from google_auth_oauthlib.flow import Flow
    
    flow = Flow.from_client_config(
        {
            "web": {
                "client_id": settings.GOOGLE_CLIENT_ID,
                "client_secret": settings.GOOGLE_CLIENT_SECRET,
                "auth_uri": "https://accounts.google.com/o/oauth2/auth",
                "token_uri": "https://oauth2.googleapis.com/token",
                "redirect_uris": [settings.GOOGLE_REDIRECT_URI]
            }
        },
        scopes=settings.GOOGLE_SCOPES,
        state=state
    )
    
    flow.redirect_uri = settings.GOOGLE_REDIRECT_URI
    
    flow.fetch_token(authorization_response=authorization_response)
    
    credentials = flow.credentials
    
    return {
        'access_token': credentials.token,
        'refresh_token': credentials.refresh_token,
        'token_expiry': credentials.expiry
    }
