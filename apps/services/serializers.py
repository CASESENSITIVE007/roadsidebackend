from rest_framework import serializers
from .models import Service, ServicePricing

class ServicePricingSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServicePricing
        fields = ['base_rate', 'per_km_rate', 'min_charge']

class ServiceSerializer(serializers.ModelSerializer):
    pricing = ServicePricingSerializer(read_only=True)
    
    class Meta:
        model = Service
        fields = ['id', 'name', 'slug', 'description', 'icon', 'base_price', 'pricing', 'is_active']
