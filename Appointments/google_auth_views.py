"""
Google Calendar OAuth Views
"""

from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .utils import get_google_auth_url, handle_google_callback


@login_required
def google_calendar_auth(request):
    """
    Initiate Google Calendar OAuth Flow
    """
    try:
        authorization_url, state = get_google_auth_url()
        request.session['google_oauth_state'] = state
        return redirect(authorization_url)
    except Exception as e:
        messages.error(request, f'Error Initiating Google Authentication: {str(e)}')
        return redirect('dashboard')


@login_required
def google_calendar_callback(request):
    """
    Handle Google Calendar OAuth Callback
    """
    try:
        state = request.session.get('google_oauth_state')
        
        if not state:
            messages.error(request, 'Invalid OAuth State.')
            return redirect('dashboard')
        
        authorization_response = request.build_absolute_uri()
        
        tokens = handle_google_callback(authorization_response, state)
        
        # Save Tokens To User
        user = request.user
        user.GoogleAccessToken = tokens['access_token']
        user.GoogleRefreshToken = tokens['refresh_token']
        user.GoogleTokenExpiry = tokens['token_expiry']
        user.save()
        
        messages.success(request, 'Google Calendar Connected Successfully!')
        return redirect('dashboard')
        
    except Exception as e:
        messages.error(request, f'Error Connecting Google Calendar: {str(e)}')
        return redirect('dashboard')
