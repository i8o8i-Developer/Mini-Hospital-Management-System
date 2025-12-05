"""
User Models For Hospital Management System
"""

from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """
    Custom User Model With Role-Based Access
    """
    
    ROLE_CHOICES = [
        ('DOCTOR', 'Doctor'),
        ('PATIENT', 'Patient'),
    ]
    
    Role = models.CharField(max_length=10, choices=ROLE_CHOICES)
    Email = models.EmailField(unique=True)
    PhoneNumber = models.CharField(max_length=15, blank=True, null=True)
    
    # Google Calendar OAuth Tokens
    GoogleAccessToken = models.TextField(blank=True, null=True)
    GoogleRefreshToken = models.TextField(blank=True, null=True)
    GoogleTokenExpiry = models.DateTimeField(blank=True, null=True)
    
    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = ['email', 'Role']
    
    class Meta:
        db_table = 'Users'
        verbose_name = 'User'
        verbose_name_plural = 'Users'
    
    def __str__(self):
        return f"{self.username} ({self.get_Role_display()})"
    
    def is_doctor(self):
        """Check If User Is A Doctor"""
        return self.Role == 'DOCTOR'
    
    def is_patient(self):
        """Check If User Is A Patient"""
        return self.Role == 'PATIENT'


class DoctorProfile(models.Model):
    """
    Extended Profile For Doctors
    """
    
    User = models.OneToOneField(User, on_delete=models.CASCADE, related_name='doctor_profile')
    Specialization = models.CharField(max_length=100)
    YearsOfExperience = models.IntegerField(default=0)
    Qualification = models.CharField(max_length=200)
    ConsultationFee = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    Bio = models.TextField(blank=True, null=True)
    CreatedAt = models.DateTimeField(auto_now_add=True)
    UpdatedAt = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'DoctorProfiles'
        verbose_name = 'Doctor Profile'
        verbose_name_plural = 'Doctor Profiles'
    
    def __str__(self):
        return f"Dr. {self.User.get_full_name() or self.User.username}"


class PatientProfile(models.Model):
    """
    Extended Profile For Patients
    """
    
    User = models.OneToOneField(User, on_delete=models.CASCADE, related_name='patient_profile')
    DateOfBirth = models.DateField(blank=True, null=True)
    Gender = models.CharField(max_length=10, choices=[('MALE', 'Male'), ('FEMALE', 'Female'), ('OTHER', 'Other')], blank=True, null=True)
    Address = models.TextField(blank=True, null=True)
    EmergencyContact = models.CharField(max_length=15, blank=True, null=True)
    MedicalHistory = models.TextField(blank=True, null=True)
    CreatedAt = models.DateTimeField(auto_now_add=True)
    UpdatedAt = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'PatientProfiles'
        verbose_name = 'Patient Profile'
        verbose_name_plural = 'Patient Profiles'
    
    def __str__(self):
        return f"{self.User.get_full_name() or self.User.username}"
