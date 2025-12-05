"""
Models For Appointment Management
"""

from django.db import models
from django.core.exceptions import ValidationError
from django.utils import timezone
from Accounts.models import User


class AvailabilitySlot(models.Model):
    """
    Doctor Availability Time Slots
    """
    
    Doctor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='availability_slots', limit_choices_to={'Role': 'DOCTOR'})
    Date = models.DateField()
    StartTime = models.TimeField()
    EndTime = models.TimeField()
    IsBooked = models.BooleanField(default=False)
    CreatedAt = models.DateTimeField(auto_now_add=True)
    UpdatedAt = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'AvailabilitySlots'
        verbose_name = 'Availability Slot'
        verbose_name_plural = 'Availability Slots'
        unique_together = ['Doctor', 'Date', 'StartTime']
        ordering = ['Date', 'StartTime']
    
    def __str__(self):
        return f"Dr. {self.Doctor.username} - {self.Date} ({self.StartTime} - {self.EndTime})"
    
    def clean(self):
        """
        Validate Availability Slot
        """
        # Check If End Time Is After Start Time
        if self.EndTime <= self.StartTime:
            raise ValidationError('End Time Must Be After Start Time.')
        
        # Check If Date Is In The Future
        if self.Date < timezone.now().date():
            raise ValidationError('Cannot Create Availability For Past Dates.')
        
        # Check For Overlapping Slots (Only If Doctor Is Set)
        if self.Doctor_id:
            overlapping_slots = AvailabilitySlot.objects.filter(
                Doctor=self.Doctor,
                Date=self.Date,
                StartTime__lt=self.EndTime,
                EndTime__gt=self.StartTime
            ).exclude(pk=self.pk)
            
            if overlapping_slots.exists():
                raise ValidationError('This Slot Overlaps With An Existing Availability.')
    
    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)
    
    def is_available(self):
        """
        Check If Slot Is Available For Booking
        """
        return not self.IsBooked and self.Date >= timezone.now().date()


class Appointment(models.Model):
    """
    Patient Appointment Bookings
    """
    
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('CONFIRMED', 'Confirmed'),
        ('CANCELLED', 'Cancelled'),
        ('COMPLETED', 'Completed'),
    ]
    
    Patient = models.ForeignKey(User, on_delete=models.CASCADE, related_name='patient_appointments', limit_choices_to={'Role': 'PATIENT'})
    Doctor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='doctor_appointments', limit_choices_to={'Role': 'DOCTOR'})
    TimeSlot = models.ForeignKey(AvailabilitySlot, on_delete=models.CASCADE, related_name='appointments')
    Date = models.DateField()
    Status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='CONFIRMED')
    Symptoms = models.TextField(blank=True, null=True)
    Notes = models.TextField(blank=True, null=True)
    
    # Google Calendar Event IDs
    DoctorCalendarEventId = models.CharField(max_length=255, blank=True, null=True)
    PatientCalendarEventId = models.CharField(max_length=255, blank=True, null=True)
    
    CreatedAt = models.DateTimeField(auto_now_add=True)
    UpdatedAt = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'Appointments'
        verbose_name = 'Appointment'
        verbose_name_plural = 'Appointments'
        ordering = ['-Date', '-TimeSlot__StartTime']
    
    def __str__(self):
        return f"{self.Patient.username} - Dr. {self.Doctor.username} on {self.Date}"
    
    def clean(self):
        """
        Validate Appointment
        """
        # Check If Slot Is Already Booked
        if self.TimeSlot.IsBooked:
            raise ValidationError('This Time Slot Is Already Booked.')
        
        # Check If Slot Belongs To The Selected Doctor
        if self.TimeSlot.Doctor != self.Doctor:
            raise ValidationError('Invalid Time Slot For This Doctor.')
        
        # Check If Date Matches
        if self.TimeSlot.Date != self.Date:
            raise ValidationError('Date Mismatch Between Appointment And Time Slot.')
    
    def save(self, *args, **kwargs):
        if not self.pk:  # Only Validate On Creation
            self.full_clean()
        super().save(*args, **kwargs)
