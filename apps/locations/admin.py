from django.contrib import admin
from .models import Location

@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = ['name', 'latitude', 'longitude', 'radius', 'is_active']
    list_filter = ['is_active', 'created_at']
    search_fields = ['name']
