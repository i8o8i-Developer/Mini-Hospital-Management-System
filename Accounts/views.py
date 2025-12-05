"""
Views For User Authentication And Profile Management
"""

from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction
from .models import User, DoctorProfile, PatientProfile
from .forms import DoctorSignUpForm, PatientSignUpForm, LoginForm, DoctorProfileForm, PatientProfileForm
from .utils import send_welcome_email


def signup_choice(request):
    """
    Display Signup Choice Page
    """
    return render(request, 'Accounts/SignupChoice.html')


def doctor_signup(request):
    """
    Doctor Sign Up View
    """
    if request.method == 'POST':
        form = DoctorSignUpForm(request.POST)
        if form.is_valid():
            try:
                with transaction.atomic():
                    user = form.save(commit=False)
                    user.Role = 'DOCTOR'
                    user.save()
                    
                    # Create Doctor Profile
                    DoctorProfile.objects.create(
                        User=user,
                        Specialization=form.cleaned_data.get('specialization'),
                        YearsOfExperience=form.cleaned_data.get('years_of_experience', 0),
                        Qualification=form.cleaned_data.get('qualification', ''),
                        ConsultationFee=form.cleaned_data.get('consultation_fee', 0.00)
                    )
                    
                    # Send Welcome Email
                    send_welcome_email(user)
                    
                    messages.success(request, 'Account Created Successfully! Please Log In.')
                    return redirect('login')
            except Exception as e:
                messages.error(request, f'Error Creating Account: {str(e)}')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = DoctorSignUpForm()
    
    return render(request, 'Accounts/DoctorSignup.html', {'form': form})


def patient_signup(request):
    """
    Patient Sign Up View
    """
    if request.method == 'POST':
        form = PatientSignUpForm(request.POST)
        if form.is_valid():
            try:
                with transaction.atomic():
                    user = form.save(commit=False)
                    user.Role = 'PATIENT'
                    user.save()
                    
                    # Create Patient Profile
                    PatientProfile.objects.create(
                        User=user,
                        DateOfBirth=form.cleaned_data.get('date_of_birth'),
                        Gender=form.cleaned_data.get('gender'),
                        Address=form.cleaned_data.get('address', ''),
                        EmergencyContact=form.cleaned_data.get('emergency_contact', '')
                    )
                    
                    # Send Welcome Email
                    send_welcome_email(user)
                    
                    messages.success(request, 'Account Created Successfully! Please Log In.')
                    return redirect('login')
            except Exception as e:
                messages.error(request, f'Error Creating Account: {str(e)}')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = PatientSignUpForm()
    
    return render(request, 'Accounts/PatientSignup.html', {'form': form})


def user_login(request):
    """
    User Login View
    """
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=username, password=password)
            
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome Back, {user.username}!')
                return redirect('dashboard')
            else:
                messages.error(request, 'Invalid Username Or Password.')
    else:
        form = LoginForm()
    
    return render(request, 'Accounts/Login.html', {'form': form})


@login_required
def user_logout(request):
    """
    User Logout View
    """
    logout(request)
    messages.success(request, 'You Have Been Logged Out Successfully.')
    return redirect('login')


@login_required
def dashboard(request):
    """
    User Dashboard - Redirects Based On Role
    """
    if request.user.is_doctor():
        return redirect('doctor_dashboard')
    elif request.user.is_patient():
        return redirect('patient_dashboard')
    else:
        messages.error(request, 'Invalid User Role.')
        return redirect('login')


@login_required
def doctor_dashboard(request):
    """
    Doctor Dashboard View
    """
    if not request.user.is_doctor():
        messages.error(request, 'Access Denied. Doctors Only.')
        return redirect('dashboard')
    
    try:
        doctor_profile = request.user.doctor_profile
    except DoctorProfile.DoesNotExist:
        messages.error(request, 'Doctor Profile Not Found.')
        return redirect('login')
    
    # Get Doctor's Appointments
    from Appointments.models import Appointment
    appointments = Appointment.objects.filter(Doctor=request.user).select_related('Patient').order_by('-Date', '-TimeSlot__StartTime')
    
    # Get Doctor's Availability Slots
    from Appointments.models import AvailabilitySlot
    availability_slots = AvailabilitySlot.objects.filter(Doctor=request.user).order_by('Date', 'StartTime')
    
    context = {
        'doctor_profile': doctor_profile,
        'appointments': appointments,
        'availability_slots': availability_slots,
    }
    
    return render(request, 'Accounts/DoctorDashboard.html', context)


@login_required
def patient_dashboard(request):
    """
    Patient Dashboard View
    """
    if not request.user.is_patient():
        messages.error(request, 'Access Denied. Patients Only.')
        return redirect('dashboard')
    
    try:
        patient_profile = request.user.patient_profile
    except PatientProfile.DoesNotExist:
        messages.error(request, 'Patient Profile Not Found.')
        return redirect('login')
    
    # Get Patient's Appointments
    from Appointments.models import Appointment
    appointments = Appointment.objects.filter(Patient=request.user).select_related('Doctor').order_by('-Date', '-TimeSlot__StartTime')
    
    context = {
        'patient_profile': patient_profile,
        'appointments': appointments,
    }
    
    return render(request, 'Accounts/PatientDashboard.html', context)


@login_required
def edit_doctor_profile(request):
    """
    Edit Doctor Profile View
    """
    if not request.user.is_doctor():
        messages.error(request, 'Access Denied.')
        return redirect('dashboard')
    
    doctor_profile = request.user.doctor_profile
    
    if request.method == 'POST':
        form = DoctorProfileForm(request.POST, instance=doctor_profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile Updated Successfully!')
            return redirect('doctor_dashboard')
    else:
        form = DoctorProfileForm(instance=doctor_profile)
    
    return render(request, 'Accounts/EditDoctorProfile.html', {'form': form})


@login_required
def edit_patient_profile(request):
    """
    Edit Patient Profile View
    """
    if not request.user.is_patient():
        messages.error(request, 'Access Denied.')
        return redirect('dashboard')
    
    patient_profile = request.user.patient_profile
    
    if request.method == 'POST':
        form = PatientProfileForm(request.POST, instance=patient_profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile Updated Successfully!')
            return redirect('patient_dashboard')
    else:
        form = PatientProfileForm(instance=patient_profile)
    
    return render(request, 'Accounts/EditPatientProfile.html', {'form': form})
