from rest_framework import serializers
from .models import AssistanceRequest

class AssistanceRequestSerializer(serializers.ModelSerializer):
    user_email = serializers.CharField(source='user.email', read_only=True)
    provider_name = serializers.CharField(source='provider.company_name', read_only=True)
    
    class Meta:
        model = AssistanceRequest
        fields = [
            'id', 'request_id', 'user', 'user_email', 'provider', 'provider_name',
            'latitude', 'longitude', 'location_address', 'service_type',
            'priority', 'description', 'vehicle_make', 'vehicle_model',
            'vehicle_year', 'vehicle_plate', 'status', 'estimated_arrival',
            'estimated_cost', 'final_cost', 'is_paid', 'created_at', 'completed_at'
        ]
        read_only_fields = ['id', 'request_id', 'created_at', 'completed_at']
