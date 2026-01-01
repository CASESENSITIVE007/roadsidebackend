from django.contrib import admin
from .models import Service, ServicePricing

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'base_price', 'is_active']
    list_filter = ['is_active', 'created_at']
    search_fields = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}

@admin.register(ServicePricing)
class ServicePricingAdmin(admin.ModelAdmin):
    list_display = ['service', 'base_rate', 'per_km_rate', 'min_charge']
    search_fields = ['service__name']
