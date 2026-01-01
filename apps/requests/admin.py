from django.contrib import admin
from .models import AssistanceRequest

@admin.register(AssistanceRequest)
class AssistanceRequestAdmin(admin.ModelAdmin):
    list_display = ['request_id', 'user', 'service_type', 'status', 'priority', 'created_at']
    list_filter = ['status', 'service_type', 'priority', 'created_at']
    search_fields = ['request_id', 'user__email', 'location_address']
    readonly_fields = ['request_id', 'created_at', 'completed_at']
