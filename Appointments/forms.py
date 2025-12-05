"""
Forms For Appointment Management
"""

from django import forms
from .models import AvailabilitySlot, Appointment


class AvailabilitySlotForm(forms.ModelForm):
    """
    Form For Creating/Editing Availability Slots
    """
    
    class Meta:
        model = AvailabilitySlot
        fields = ['Date', 'StartTime', 'EndTime']
        widgets = {
            'Date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'StartTime': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'EndTime': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
        }


class AppointmentBookingForm(forms.Form):
    """
    Form For Booking Appointments
    """
    
    symptoms = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 4,
            'placeholder': 'Describe Your Symptoms (Optional)'
        })
    )
