from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import OrderingFilter
from .models import ServiceProvider
from .serializers import ServiceProviderSerializer, ServiceProviderListSerializer

class ServiceProviderViewSet(viewsets.ModelViewSet):
    queryset = ServiceProvider.objects.all()
    serializer_class = ServiceProviderSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['current_status', 'is_verified']
    ordering_fields = ['rating', 'total_jobs', 'created_at']
    ordering = ['-rating']
    
    def get_serializer_class(self):
        if self.action == 'list':
            return ServiceProviderListSerializer
        return ServiceProviderSerializer
    
    @action(detail=False, methods=['get'])
    def my_profile(self, request):
        """Get current provider's profile"""
        try:
            provider = ServiceProvider.objects.get(user=request.user)
            serializer = ServiceProviderSerializer(provider)
            return Response(serializer.data)
        except ServiceProvider.DoesNotExist:
            return Response({'error': 'Provider profile not found', 'is_provider': False}, status=status.HTTP_404_NOT_FOUND)
    
    @action(detail=False, methods=['post'])
    def create_profile(self, request):
        """Create a new provider profile for the current user"""
        # Check if user already has a provider profile
        if ServiceProvider.objects.filter(user=request.user).exists():
            return Response({'error': 'Provider profile already exists'}, status=status.HTTP_400_BAD_REQUEST)
        
        # Check if user has provider role
        if request.user.role != 'provider':
            return Response({'error': 'User must have provider role'}, status=status.HTTP_403_FORBIDDEN)
        
        try:
            provider = ServiceProvider.objects.create(
                user=request.user,
                company_name=request.data.get('company_name', ''),
                license_number=request.data.get('license_number', ''),
                vehicle_type=request.data.get('vehicle_type', 'Tow Truck'),
                vehicle_plate=request.data.get('vehicle_plate', ''),
                insurance_provider=request.data.get('insurance_provider', ''),
                insurance_policy_number=request.data.get('insurance_policy_number', ''),
            )
            serializer = ServiceProviderSerializer(provider)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=False, methods=['put'])
    def update_location(self, request):
        """Update provider's current location"""
        try:
            provider = ServiceProvider.objects.get(user=request.user)
            provider.latitude = request.data.get('latitude', provider.latitude)
            provider.longitude = request.data.get('longitude', provider.longitude)
            provider.save()
            return Response({'message': 'Location updated successfully'})
        except ServiceProvider.DoesNotExist:
            return Response({'error': 'Provider profile not found'}, status=status.HTTP_404_NOT_FOUND)
    
    @action(detail=False, methods=['put'])
    def update_status(self, request):
        """Update provider's availability status"""
        try:
            provider = ServiceProvider.objects.get(user=request.user)
            status_value = request.data.get('status')
            if status_value in dict(ServiceProvider.STATUS_CHOICES):
                provider.current_status = status_value
                provider.save()
                return Response({'message': f'Status updated to {status_value}'})
            return Response({'error': 'Invalid status'}, status=status.HTTP_400_BAD_REQUEST)
        except ServiceProvider.DoesNotExist:
            return Response({'error': 'Provider profile not found'}, status=status.HTTP_404_NOT_FOUND)
    
    @action(detail=True, methods=['get'])
    def nearby(self, request, pk=None):
        """Get providers near a location"""
        latitude = request.query_params.get('latitude')
        longitude = request.query_params.get('longitude')
        radius = request.query_params.get('radius', 50)
        
        # Simple distance calculation (can be optimized with GIS)
        providers = ServiceProvider.objects.filter(
            current_status='online',
            is_verified=True
        ).order_by('-rating')[:10]
        
        serializer = ServiceProviderListSerializer(providers, many=True)
        return Response(serializer.data)
