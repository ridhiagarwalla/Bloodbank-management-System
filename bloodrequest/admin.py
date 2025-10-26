from django.contrib import admin
from .models import BloodRequest, DonorRequest


@admin.register(BloodRequest)
class BloodRequestAdmin(admin.ModelAdmin):
    list_display = [
        'id', 'requester_name', 'blood_group', 'quantity', 
        'urgency', 'status', 'date_requested', 'required_date'
    ]
    list_filter = [
        'blood_group', 'urgency', 'status', 'date_requested', 'required_date'
    ]
    search_fields = [
        'requester_name', 'requester_email', 'requester_phone', 
        'hospital_name', 'notes'
    ]
    readonly_fields = ['date_requested']
    ordering = ['-date_requested']
    
    fieldsets = (
        ('Requester Information', {
            'fields': ('requester_name', 'requester_email', 'requester_phone', 'hospital_name')
        }),
        ('Request Details', {
            'fields': ('blood_group', 'quantity', 'urgency', 'required_date', 'notes')
        }),
        ('Status', {
            'fields': ('status', 'date_requested')
        }),
    )


@admin.register(DonorRequest)
class DonorRequestAdmin(admin.ModelAdmin):
    list_display = [
        'blood_request', 'donor', 'status', 'contact_date', 'response_date'
    ]
    list_filter = [
        'status', 'contact_date', 'response_date', 'blood_request__blood_group'
    ]
    search_fields = [
        'blood_request__requester_name', 'donor__name', 'donor__email'
    ]
    readonly_fields = ['contact_date', 'response_date']
    ordering = ['-contact_date']
    
    fieldsets = (
        ('Request & Donor', {
            'fields': ('blood_request', 'donor')
        }),
        ('Contact Information', {
            'fields': ('status', 'contact_date', 'response_date', 'notes')
        }),
    )