from django.contrib import admin
from .models import ServiceProvider

@admin.register(ServiceProvider)
class ServiceProviderAdmin(admin.ModelAdmin):
    list_display = ['company_name', 'user', 'vehicle_type', 'rating', 'current_status', 'is_verified']
    list_filter = ['is_verified', 'current_status', 'rating', 'created_at']
    search_fields = ['company_name', 'user__email', 'license_number']
    readonly_fields = ['total_jobs', 'completed_jobs', 'total_earnings', 'created_at']
