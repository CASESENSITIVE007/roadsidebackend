from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

urlpatterns = [
    path('', RedirectView.as_view(url='api/docs/', permanent=False)),
    path('admin/', admin.site.urls),
    
    # API Documentation
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    
    # API Endpoints
    path('api/users/', include('apps.users.urls')),
    path('api/providers/', include('apps.providers.urls')),
    path('api/requests/', include('apps.requests.urls')),
    path('api/services/', include('apps.services.urls')),
    path('api/locations/', include('apps.locations.urls')),
]
