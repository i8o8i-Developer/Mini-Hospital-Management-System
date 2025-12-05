from django.contrib import admin
from .models import AvailabilitySlot, Appointment


@admin.register(AvailabilitySlot)
class AvailabilitySlotAdmin(admin.ModelAdmin):
    list_display = ['Doctor', 'Date', 'StartTime', 'EndTime', 'IsBooked', 'CreatedAt']
    list_filter = ['IsBooked', 'Date', 'Doctor']
    search_fields = ['Doctor__username', 'Doctor__first_name', 'Doctor__last_name']
    date_hierarchy = 'Date'


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ['Patient', 'Doctor', 'Date', 'TimeSlot', 'Status', 'CreatedAt']
    list_filter = ['Status', 'Date', 'Doctor']
    search_fields = ['Patient__username', 'Doctor__username']
    date_hierarchy = 'Date'
