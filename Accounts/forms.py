"""
Forms For User Authentication And Profile Management
"""

from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, DoctorProfile, PatientProfile


class DoctorSignUpForm(UserCreationForm):
    """
    Doctor Sign Up Form
    """
    
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={'class': 'form-control'}))
    first_name = forms.CharField(required=True, widget=forms.TextInput(attrs={'class': 'form-control'}))
    last_name = forms.CharField(required=True, widget=forms.TextInput(attrs={'class': 'form-control'}))
    phone_number = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control'}))
    specialization = forms.CharField(required=True, widget=forms.TextInput(attrs={'class': 'form-control'}))
    years_of_experience = forms.IntegerField(required=True, widget=forms.NumberInput(attrs={'class': 'form-control', 'min': 0}))
    qualification = forms.CharField(required=True, widget=forms.TextInput(attrs={'class': 'form-control'}))
    consultation_fee = forms.DecimalField(required=True, widget=forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'step': '0.01'}))
    
    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name', 'phone_number', 'password1', 'password2']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password1'].widget.attrs.update({'class': 'form-control'})
        self.fields['password2'].widget.attrs.update({'class': 'form-control'})
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.Email = self.cleaned_data['email']
        user.PhoneNumber = self.cleaned_data.get('phone_number', '')
        if commit:
            user.save()
        return user


class PatientSignUpForm(UserCreationForm):
    """
    Patient Sign Up Form
    """
    
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={'class': 'form-control'}))
    first_name = forms.CharField(required=True, widget=forms.TextInput(attrs={'class': 'form-control'}))
    last_name = forms.CharField(required=True, widget=forms.TextInput(attrs={'class': 'form-control'}))
    phone_number = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control'}))
    date_of_birth = forms.DateField(required=False, widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date', 'min': '1900-01-01', 'max': '2010-12-31'}))
    gender = forms.ChoiceField(required=False, choices=[('', 'Select Gender'), ('MALE', 'Male'), ('FEMALE', 'Female'), ('OTHER', 'Other')], widget=forms.Select(attrs={'class': 'form-control'}))
    address = forms.CharField(required=False, widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 3}))
    emergency_contact = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control'}))
    
    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name', 'phone_number', 'password1', 'password2']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password1'].widget.attrs.update({'class': 'form-control'})
        self.fields['password2'].widget.attrs.update({'class': 'form-control'})
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.Email = self.cleaned_data['email']
        user.PhoneNumber = self.cleaned_data.get('phone_number', '')
        if commit:
            user.save()
        return user


class LoginForm(forms.Form):
    """
    User Login Form
    """
    
    username = forms.CharField(widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Username'}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Password'}))


class DoctorProfileForm(forms.ModelForm):
    """
    Doctor Profile Edit Form
    """
    
    class Meta:
        model = DoctorProfile
        fields = ['Specialization', 'YearsOfExperience', 'Qualification', 'ConsultationFee', 'Bio']
        widgets = {
            'Specialization': forms.TextInput(attrs={'class': 'form-control'}),
            'YearsOfExperience': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'Qualification': forms.TextInput(attrs={'class': 'form-control'}),
            'ConsultationFee': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'step': '0.01'}),
            'Bio': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
        }


class PatientProfileForm(forms.ModelForm):
    """
    Patient Profile Edit Form
    """
    
    class Meta:
        model = PatientProfile
        fields = ['DateOfBirth', 'Gender', 'Address', 'EmergencyContact', 'MedicalHistory']
        widgets = {
            'DateOfBirth': forms.DateInput(attrs={'class': 'form-control', 'type': 'date', 'min': '1900-01-01', 'max': '2010-12-31'}),
            'Gender': forms.Select(attrs={'class': 'form-control'}),
            'Address': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'EmergencyContact': forms.TextInput(attrs={'class': 'form-control'}),
            'MedicalHistory': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
        }