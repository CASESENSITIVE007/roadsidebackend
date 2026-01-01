# Django Backend Setup Guide

## Quick Start

### 1. Create Virtual Environment
```bash
python -m venv venv
source venv/Scripts/activate  # Windows
source venv/bin/activate      # Mac/Linux
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure Environment
```bash
cp .env.example .env
# Edit .env with your configuration
```

### 4. Run Migrations
```bash
python manage.py migrate
```

### 5. Create Superuser
```bash
python manage.py createsuperuser
```

### 6. Run Development Server
```bash
python manage.py runserver
```

API will be available at `http://localhost:8000/api/`
Admin panel at `http://localhost:8000/admin/`
API Docs at `http://localhost:8000/api/docs/`

## API Endpoints

### Authentication
- `POST /api/users/register/` - Register new user
- `POST /api/users/login/` - Login and get token
- `POST /api/users/logout/` - Logout
- `GET /api/users/me/` - Get current user
- `PUT /api/users/profile/` - Update profile

### Service Providers
- `GET /api/providers/` - List all providers
- `GET /api/providers/my_profile/` - Get my provider profile
- `PUT /api/providers/update_location/` - Update location
- `PUT /api/providers/update_status/` - Update availability status

### Assistance Requests
- `POST /api/requests/` - Create new request
- `GET /api/requests/` - List requests
- `GET /api/requests/my_requests/` - Get my requests
- `GET /api/requests/my_assignments/` - Get assigned requests (provider)
- `POST /api/requests/{id}/assign/` - Assign to provider
- `POST /api/requests/{id}/complete/` - Mark as completed
- `POST /api/requests/{id}/cancel/` - Cancel request

### Services
- `GET /api/services/` - List available services

### Locations
- `GET /api/locations/` - List service locations

## Database Models

### CustomUser
- Custom user model with role-based access
- Roles: user, provider, admin

### ServiceProvider
- Provider profile with verification
- Location tracking
- Rating and review system

### AssistanceRequest
- Service request management
- Real-time tracking
- Cost estimation and tracking

### Service
- Available services catalog
- Dynamic pricing configuration

### Location
- Service coverage areas
- Geolocation support

## Key Features

✅ Role-based authentication (User, Provider, Admin)
✅ Real-time location tracking
✅ Service request management
✅ Provider matching algorithm
✅ Rating and review system
✅ Payment tracking
✅ API documentation (Swagger)
✅ CORS enabled for frontend integration
