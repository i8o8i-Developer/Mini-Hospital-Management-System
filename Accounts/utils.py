"""
Utility Functions For Accounts App
"""

import requests
from django.conf import settings


def send_welcome_email(user):
    """
    Send Welcome Email Via Serverless Function
    """
    try:
        payload = {
            'action': 'SIGNUP_WELCOME',
            'to_email': user.Email,
            'user_name': user.get_full_name() or user.username,
            'role': user.get_Role_display()
        }
        
        response = requests.post(
            settings.SERVERLESS_EMAIL_ENDPOINT,
            json=payload,
            timeout=10
        )
        
        if response.status_code == 200:
            print(f"Welcome Email Sent To {user.Email}")
            return True
        else:
            print(f"Failed To Send Welcome Email: {response.text}")
            return False
            
    except requests.exceptions.ConnectionError:
        print(f"Email Service Unavailable - Welcome Email Not Sent To {user.Email}")
        return False
    except Exception as e:
        print(f"Error Sending Welcome Email: {str(e)}")
        return False


def send_booking_confirmation_email(appointment):
    """
    Send Booking Confirmation Email Via Serverless Function
    """
    try:
        payload = {
            'action': 'BOOKING_CONFIRMATION',
            'to_email': appointment.Patient.Email,  # Required by serverless service
            'patient_email': appointment.Patient.Email,
            'patient_name': appointment.Patient.get_full_name() or appointment.Patient.username,
            'doctor_name': f"Dr. {appointment.Doctor.get_full_name() or appointment.Doctor.username}",
            'doctor_email': appointment.Doctor.Email,
            'appointment_date': str(appointment.Date),
            'appointment_time': f"{appointment.TimeSlot.StartTime.strftime('%I:%M %p')} - {appointment.TimeSlot.EndTime.strftime('%I:%M %p')}"
        }
        
        response = requests.post(
            settings.SERVERLESS_EMAIL_ENDPOINT,
            json=payload,
            timeout=10
        )
        
        if response.status_code == 200:
            print(f"Booking Confirmation Email Sent")
            return True
        else:
            print(f"Failed To Send Booking Confirmation Email: {response.text}")
            return False
            
    except requests.exceptions.ConnectionError:
        print(f"Email Service Unavailable - Booking Confirmation Email Not Sent")
        return False
    except Exception as e:
        print(f"Error Sending Booking Confirmation Email: {str(e)}")
        return False
