from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import OrderingFilter
from django.utils import timezone
from uuid import uuid4
from .models import AssistanceRequest
from .serializers import AssistanceRequestSerializer

class AssistanceRequestViewSet(viewsets.ModelViewSet):
    queryset = AssistanceRequest.objects.all()
    serializer_class = AssistanceRequestSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['status', 'service_type', 'priority']
    ordering_fields = ['created_at', 'priority']
    ordering = ['-created_at']
    
    def create(self, request, *args, **kwargs):
        """Create new assistance request"""
        data = request.data.copy()
        data['request_id'] = f"REQ-{uuid4().hex[:8].upper()}"
        data['user'] = request.user.id
        
        serializer = self.get_serializer(data=data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    @action(detail=False, methods=['get'])
    def my_requests(self, request):
        """Get current user's requests"""
        requests = AssistanceRequest.objects.filter(user=request.user)
        serializer = self.get_serializer(requests, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def my_assignments(self, request):
        """Get current provider's assigned requests"""
        try:
            provider = request.user.provider_profile
        except AttributeError:
            return Response([], status=status.HTTP_200_OK)  # Return empty array if not a provider
        requests = AssistanceRequest.objects.filter(provider=provider)
        serializer = self.get_serializer(requests, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def assign(self, request, pk=None):
        """Assign request to provider (provider self-assigns)"""
        try:
            assistance_request = self.get_object()
            if assistance_request.status != 'pending':
                return Response({'error': 'Request already assigned or completed'}, status=status.HTTP_400_BAD_REQUEST)
            provider = request.user.provider_profile
            assistance_request.provider = provider
            assistance_request.status = 'assigned'
            assistance_request.save()
            return Response({'message': 'Request assigned successfully'})
        except:
            return Response({'error': 'Error assigning request'}, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=True, methods=['post'])
    def admin_assign(self, request, pk=None):
        """Admin assigns a provider to a request"""
        from apps.providers.models import ServiceProvider
        
        # Check if user is admin
        if request.user.role != 'admin':
            return Response({'error': 'Admin access required'}, status=status.HTTP_403_FORBIDDEN)
        
        assistance_request = self.get_object()
        provider_id = request.data.get('provider_id')
        
        if not provider_id:
            return Response({'error': 'provider_id is required'}, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            provider = ServiceProvider.objects.get(id=provider_id)
        except ServiceProvider.DoesNotExist:
            return Response({'error': 'Provider not found'}, status=status.HTTP_404_NOT_FOUND)
        
        assistance_request.provider = provider
        assistance_request.status = 'assigned'
        assistance_request.save()
        
        return Response({
            'message': 'Provider assigned successfully',
            'request_id': assistance_request.request_id,
            'provider_id': provider.id,
            'status': assistance_request.status
        })
    
    @action(detail=True, methods=['post'])
    def complete(self, request, pk=None):
        """Mark request as completed"""
        assistance_request = self.get_object()
        assistance_request.status = 'completed'
        assistance_request.completed_at = timezone.now()
        assistance_request.final_cost = request.data.get('final_cost', assistance_request.estimated_cost)
        assistance_request.save()
        return Response(self.get_serializer(assistance_request).data)
    
    @action(detail=True, methods=['post'])
    def cancel(self, request, pk=None):
        """Cancel request"""
        assistance_request = self.get_object()
        assistance_request.status = 'cancelled'
        assistance_request.save()
        return Response({'message': 'Request cancelled'})
