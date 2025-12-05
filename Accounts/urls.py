"""
URL Configuration For Accounts App
"""

from django.urls import path
from . import views

urlpatterns = [
    path('signup/', views.signup_choice, name='signup_choice'),
    path('signup/doctor/', views.doctor_signup, name='doctor_signup'),
    path('signup/patient/', views.patient_signup, name='patient_signup'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('dashboard/doctor/', views.doctor_dashboard, name='doctor_dashboard'),
    path('dashboard/patient/', views.patient_dashboard, name='patient_dashboard'),
    path('profile/doctor/edit/', views.edit_doctor_profile, name='edit_doctor_profile'),
    path('profile/patient/edit/', views.edit_patient_profile, name='edit_patient_profile'),
]
