from django.db import models
from apps.users.models import CustomUser

class ServiceProvider(models.Model):
    STATUS_CHOICES = [
        ('online', 'Online'),
        ('busy', 'Busy'),
        ('offline', 'Offline'),
    ]
    
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name='provider_profile')
    company_name = models.CharField(max_length=255)
    license_number = models.CharField(max_length=100, unique=True)
    vehicle_type = models.CharField(max_length=100)  # e.g., "Tow Truck", "Pickup"
    vehicle_plate = models.CharField(max_length=20)
    insurance_provider = models.CharField(max_length=255, blank=True, default='')
    insurance_policy_number = models.CharField(max_length=100, blank=True, default='')
    
    # Verification
    is_verified = models.BooleanField(default=False)
    license_image = models.ImageField(upload_to='licenses/', null=True, blank=True)
    insurance_image = models.ImageField(upload_to='insurance/', null=True, blank=True)
    vehicle_image = models.ImageField(upload_to='vehicles/', null=True, blank=True)
    
    # Rating and Status
    rating = models.FloatField(default=5.0)
    total_reviews = models.IntegerField(default=0)
    current_status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='offline')
    
    # Stats
    total_jobs = models.IntegerField(default=0)
    completed_jobs = models.IntegerField(default=0)
    total_earnings = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    
    # Location
    service_radius = models.IntegerField(default=50)  # in km
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.user.email} - {self.company_name}"
    
    class Meta:
        ordering = ['-rating', '-created_at']
