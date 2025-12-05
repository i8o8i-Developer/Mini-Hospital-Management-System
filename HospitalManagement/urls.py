"""
URL Configuration For Hospital Management System
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.shortcuts import redirect
from Appointments.google_auth_views import google_calendar_auth, google_calendar_callback

urlpatterns = [
    path('', lambda request: redirect('login'), name='home'),
    path('admin/', admin.site.urls),
    path('accounts/', include('Accounts.urls')),
    path('appointments/', include('Appointments.urls')),
    path('auth/google/', google_calendar_auth, name='google_calendar_auth'),
    path('auth/google/callback/', google_calendar_callback, name='google_calendar_callback'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
