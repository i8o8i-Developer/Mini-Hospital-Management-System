"""
Views For Appointment Management
"""

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction
from django.utils import timezone
from datetime import datetime
from .models import AvailabilitySlot, Appointment
from .forms import AvailabilitySlotForm, AppointmentBookingForm
from .utils import create_google_calendar_event
from Accounts.models import User
from Accounts.utils import send_booking_confirmation_email


@login_required
def create_availability(request):
    """
    Doctor Creates Availability Slot
    """
    if not request.user.is_doctor():
        messages.error(request, 'Access Denied. Doctors Only.')
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = AvailabilitySlotForm(request.POST)
        if form.is_valid():
            try:
                availability_slot = form.save(commit=False)
                availability_slot.Doctor = request.user
                availability_slot.full_clean()  # Validate with Doctor set
                availability_slot.save()
                messages.success(request, 'Availability Slot Created Successfully!')
                return redirect('doctor_dashboard')
            except Exception as e:
                messages.error(request, f'Error Creating Availability: {str(e)}')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = AvailabilitySlotForm()
    
    return render(request, 'Appointments/CreateAvailability.html', {'form': form})


@login_required
def edit_availability(request, slot_id):
    """
    Doctor Edits Availability Slot
    """
    if not request.user.is_doctor():
        messages.error(request, 'Access Denied. Doctors Only.')
        return redirect('dashboard')
    
    availability_slot = get_object_or_404(AvailabilitySlot, pk=slot_id, Doctor=request.user)
    
    if availability_slot.IsBooked:
        messages.error(request, 'Cannot Edit A Booked Slot.')
        return redirect('doctor_dashboard')
    
    if request.method == 'POST':
        form = AvailabilitySlotForm(request.POST, instance=availability_slot)
        if form.is_valid():
            try:
                form.save()
                messages.success(request, 'Availability Slot Updated Successfully!')
                return redirect('doctor_dashboard')
            except Exception as e:
                messages.error(request, f'Error Updating Availability: {str(e)}')
    else:
        form = AvailabilitySlotForm(instance=availability_slot)
    
    return render(request, 'Appointments/EditAvailability.html', {'form': form, 'slot': availability_slot})


@login_required
def delete_availability(request, slot_id):
    """
    Doctor Deletes Availability Slot
    """
    if not request.user.is_doctor():
        messages.error(request, 'Access Denied. Doctors Only.')
        return redirect('dashboard')
    
    availability_slot = get_object_or_404(AvailabilitySlot, pk=slot_id, Doctor=request.user)
    
    if availability_slot.IsBooked:
        messages.error(request, 'Cannot Delete A Booked Slot.')
        return redirect('doctor_dashboard')
    
    if request.method == 'POST':
        availability_slot.delete()
        messages.success(request, 'Availability Slot Deleted Successfully!')
        return redirect('doctor_dashboard')
    
    return render(request, 'Appointments/DeleteAvailability.html', {'slot': availability_slot})


@login_required
def view_available_doctors(request):
    """
    Patient Views Available Doctors
    """
    if not request.user.is_patient():
        messages.error(request, 'Access Denied. Patients Only.')
        return redirect('dashboard')
    
    # Get All Doctors With Available Slots
    doctors = User.objects.filter(
        Role='DOCTOR',
        availability_slots__Date__gte=timezone.now().date(),
        availability_slots__IsBooked=False
    ).distinct()
    
    return render(request, 'Appointments/ViewDoctors.html', {'doctors': doctors})


@login_required
def view_doctor_slots(request, doctor_id):
    """
    Patient Views Available Slots For A Specific Doctor
    """
    if not request.user.is_patient():
        messages.error(request, 'Access Denied. Patients Only.')
        return redirect('dashboard')
    
    doctor = get_object_or_404(User, pk=doctor_id, Role='DOCTOR')
    
    # Get Available Slots (Future + Not Booked)
    available_slots = AvailabilitySlot.objects.filter(
        Doctor=doctor,
        Date__gte=timezone.now().date(),
        IsBooked=False
    ).order_by('Date', 'StartTime')
    
    return render(request, 'Appointments/ViewDoctorSlots.html', {
        'doctor': doctor,
        'available_slots': available_slots
    })


@login_required
def book_appointment(request, slot_id):
    """
    Patient Books An Appointment
    """
    if not request.user.is_patient():
        messages.error(request, 'Access Denied. Patients Only.')
        return redirect('dashboard')
    
    availability_slot = get_object_or_404(AvailabilitySlot, pk=slot_id)
    
    # Validate Slot Availability
    if availability_slot.IsBooked:
        messages.error(request, 'This Slot Is Already Booked.')
        return redirect('view_available_doctors')
    
    if availability_slot.Date < timezone.now().date():
        messages.error(request, 'Cannot Book Past Dates.')
        return redirect('view_available_doctors')
    
    if request.method == 'POST':
        form = AppointmentBookingForm(request.POST)
        if form.is_valid():
            try:
                with transaction.atomic():
                    # Create Appointment
                    appointment = Appointment.objects.create(
                        Patient=request.user,
                        Doctor=availability_slot.Doctor,
                        TimeSlot=availability_slot,
                        Date=availability_slot.Date,
                        Symptoms=form.cleaned_data.get('symptoms', ''),
                        Status='CONFIRMED'
                    )
                    
                    # Mark Slot As Booked
                    availability_slot.IsBooked = True
                    availability_slot.save()
                    
                    # Create Google Calendar Events
                    try:
                        create_google_calendar_event(appointment)
                    except Exception as e:
                        print(f"Google Calendar Error: {str(e)}")
                    
                    # Send Email Notification
                    send_booking_confirmation_email(appointment)
                    
                    messages.success(request, 'Appointment Booked Successfully!')
                    return redirect('patient_dashboard')
            except Exception as e:
                messages.error(request, f'Error Booking Appointment: {str(e)}')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = AppointmentBookingForm()
    
    return render(request, 'Appointments/BookAppointment.html', {
        'form': form,
        'slot': availability_slot
    })


@login_required
def cancel_appointment(request, appointment_id):
    """
    Cancel An Appointment
    """
    appointment = get_object_or_404(Appointment, pk=appointment_id)
    
    # Check Permission
    if request.user != appointment.Patient and request.user != appointment.Doctor:
        messages.error(request, 'Access Denied.')
        return redirect('dashboard')
    
    if appointment.Status == 'CANCELLED':
        messages.error(request, 'Appointment Is Already Cancelled.')
        return redirect('dashboard')
    
    if request.method == 'POST':
        try:
            with transaction.atomic():
                # Update Appointment Status
                appointment.Status = 'CANCELLED'
                appointment.save()
                
                # Free Up The Slot
                appointment.TimeSlot.IsBooked = False
                appointment.TimeSlot.save()
                
                messages.success(request, 'Appointment Cancelled Successfully!')
                return redirect('dashboard')
        except Exception as e:
            messages.error(request, f'Error Cancelling Appointment: {str(e)}')
    
    return render(request, 'Appointments/CancelAppointment.html', {'appointment': appointment})


@login_required
def appointment_details(request, appointment_id):
    """
    View Appointment Details
    """
    appointment = get_object_or_404(Appointment, pk=appointment_id)
    
    # Check Permission
    if request.user != appointment.Patient and request.user != appointment.Doctor:
        messages.error(request, 'Access Denied.')
        return redirect('dashboard')
    
    return render(request, 'Appointments/AppointmentDetails.html', {'appointment': appointment})
