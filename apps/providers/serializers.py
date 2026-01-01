from rest_framework import serializers
from .models import ServiceProvider
from apps.users.serializers import UserListSerializer

class ServiceProviderSerializer(serializers.ModelSerializer):
    user = UserListSerializer(read_only=True)
    user_email = serializers.CharField(source='user.email', read_only=True)
    user_phone = serializers.CharField(source='user.phone_number', read_only=True)
    
    class Meta:
        model = ServiceProvider
        fields = [
            'id', 'user', 'user_email', 'user_phone', 'company_name',
            'license_number', 'vehicle_type', 'vehicle_plate',
            'insurance_provider', 'insurance_policy_number',
            'is_verified', 'rating', 'total_reviews', 'current_status',
            'total_jobs', 'completed_jobs', 'total_earnings',
            'service_radius', 'latitude', 'longitude', 'created_at'
        ]
        read_only_fields = ['id', 'rating', 'total_reviews', 'total_jobs', 'completed_jobs', 'total_earnings', 'created_at']

class ServiceProviderListSerializer(serializers.ModelSerializer):
    user = UserListSerializer(read_only=True)
    user_email = serializers.CharField(source='user.email', read_only=True)
    
    class Meta:
        model = ServiceProvider
        fields = [
            'id', 'user', 'user_email', 'company_name', 'vehicle_type',
            'rating', 'total_reviews', 'current_status', 'service_radius'
        ]
