from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, DoctorProfile, PatientProfile


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ['username', 'Email', 'Role', 'first_name', 'last_name', 'is_active']
    list_filter = ['Role', 'is_active', 'is_staff']
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Custom Fields', {'fields': ('Role', 'PhoneNumber', 'GoogleAccessToken', 'GoogleRefreshToken', 'GoogleTokenExpiry')}),
    )
    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        ('Custom Fields', {'fields': ('Email', 'Role', 'PhoneNumber')}),
    )


@admin.register(DoctorProfile)
class DoctorProfileAdmin(admin.ModelAdmin):
    list_display = ['User', 'Specialization', 'YearsOfExperience', 'ConsultationFee']
    search_fields = ['User__username', 'Specialization']
    list_filter = ['Specialization']


@admin.register(PatientProfile)
class PatientProfileAdmin(admin.ModelAdmin):
    list_display = ['User', 'DateOfBirth', 'Gender', 'EmergencyContact']
    search_fields = ['User__username']
    list_filter = ['Gender']
