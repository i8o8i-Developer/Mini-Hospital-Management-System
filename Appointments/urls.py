"""
URL Configuration For Appointments App
"""

from django.urls import path
from . import views

urlpatterns = [
    # Availability Management (Doctor)
    path('availability/create/', views.create_availability, name='create_availability'),
    path('availability/edit/<int:slot_id>/', views.edit_availability, name='edit_availability'),
    path('availability/delete/<int:slot_id>/', views.delete_availability, name='delete_availability'),
    
    # Booking (Patient)
    path('doctors/', views.view_available_doctors, name='view_available_doctors'),
    path('doctors/<int:doctor_id>/slots/', views.view_doctor_slots, name='view_doctor_slots'),
    path('book/<int:slot_id>/', views.book_appointment, name='book_appointment'),
    
    # Appointment Management
    path('<int:appointment_id>/', views.appointment_details, name='appointment_details'),
    path('<int:appointment_id>/cancel/', views.cancel_appointment, name='cancel_appointment'),
]
