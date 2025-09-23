# Django Authentication App with JWT Token Support

## 📋 Project Overview

This is a Django-based authentication application that provides both traditional session-based authentication and JWT (JSON Web Token) authentication. The project includes user registration, login, logout functionality, and API endpoints for JWT token management.

## 🏗️ Project Structure

```
auth-app/
├── manage.py                           # Django management script
├── db.sqlite3                         # SQLite database
├── PROJECT_DOCUMENTATION.md           # This documentation file
├── auth_project/                      # Main project directory
│   ├── __init__.py
│   ├── settings.py                    # Django settings configuration
│   ├── urls.py                        # Main URL configuration
│   ├── wsgi.py                        # WSGI configuration
│   └── asgi.py                        # ASGI configuration
└── accounts/                          # Authentication app
    ├── __init__.py
    ├── admin.py                       # Django admin configuration
    ├── apps.py                        # App configuration
    ├── models.py                      # Database models
    ├── views.py                       # View functions
    ├── urls.py                        # App URL patterns
    ├── forms.py                       # Django forms
    ├── tests.py                       # Unit tests
    ├── templates/accounts/            # HTML templates
    │   ├── base.html                  # Base template
    │   ├── home.html                  # Dashboard template
    │   ├── login.html                 # Login page template
    │   └── register.html              # Registration page template
    ├── templatetags/                  # Custom template tags
    │   ├── __init__.py
    │   └── form_tags.py
    └── migrations/                    # Database migrations
        └── __init__.py
```

## 🔐 JWT Token Implementation

### ✅ JWT Features Implemented

1. **JWT Authentication Classes**: Configured in Django REST Framework
2. **Token Endpoints**: API endpoints for obtaining and refreshing tokens
3. **Token Configuration**: Custom token lifetimes and settings
4. **Bearer Authentication**: Standard HTTP Authorization header support

### JWT Configuration Details

**Settings Configuration** (`auth_project/settings.py`):
```python
# Django REST Framework & JWT settings
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': (
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ),
}

SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(minutes=60),    # 60-minute access tokens
    'REFRESH_TOKEN_LIFETIME': timedelta(days=1),       # 1-day refresh tokens
    'AUTH_HEADER_TYPES': ('Bearer',),                  # Bearer token format
}
```

## 🚀 Setup Instructions

### Prerequisites
- Python 3.8+
- pip (Python package manager)
- Virtual environment (recommended)

### Installation Steps

1. **Clone/Navigate to Project Directory**:
   ```bash
   cd C:\Users\RDJ\Desktop\athapp\auth-app
   ```

2. **Set up Virtual Environment** (if not already created):
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # Windows
   ```

3. **Install Required Dependencies**:
   ```bash
   pip install Django djangorestframework djangorestframework-simplejwt
   ```

4. **Run Database Migrations**:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create Superuser** (optional):
   ```bash
   python manage.py createsuperuser
   ```

6. **Start Development Server**:
   ```bash
   python manage.py runserver
   ```

## 🌐 Application URLs

### Web Interface URLs
- **Home/Dashboard**: `http://127.0.0.1:8000/home/`
- **User Registration**: `http://127.0.0.1:8000/register/`
- **User Login**: `http://127.0.0.1:8000/login/`
- **User Logout**: `http://127.0.0.1:8000/logout/`
- **Forgot Password**: `http://127.0.0.1:8000/forgot-password/` (Request OTP)
- **Verify OTP**: `http://127.0.0.1:8000/verify-otp/` (Enter OTP)
- **Reset Password**: `http://127.0.0.1:8000/reset-password-otp/` (Set new password)
- **Legacy Token Reset**: `http://127.0.0.1:8000/reset-password/<uidb64>/<token>/`
- **Django Admin**: `http://127.0.0.1:8000/admin/`

### JWT API Endpoints
- **Obtain Token Pair**: `POST http://127.0.0.1:8000/api/token/`
- **Refresh Access Token**: `POST http://127.0.0.1:8000/api/token/refresh/`

## 🔑 JWT Token Usage Examples

### 1. Obtain JWT Tokens

**Request**:
```http
POST /api/token/
Content-Type: application/json

{
    "username": "your_username",
    "password": "your_password"
}
```

**Response**:
```json
{
    "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
```

### 2. Refresh Access Token

**Request**:
```http
POST /api/token/refresh/
Content-Type: application/json

{
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
```

**Response**:
```json
{
    "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
```

### 3. Use Token for Authenticated Requests

**Request**:
```http
GET /protected-endpoint/
Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...
```

## 📝 Form Validation Rules

### Registration Form
- **Username**: Required, unique
- **Email**: Required, valid email format
- **Password**: 
  - Minimum 6 characters
  - Must contain only letters (A–Z, a–z)
- **Confirm Password**: Must match password

### Login Form
- **Username**: Required
- **Password**: Must match registration validation rules

### Forgot Password Form
- **Email**: Required, valid email format

### Reset Password Form
- **New Password**: 
  - Minimum 6 characters
  - Must contain only letters (A–Z, a–z)
- **Confirm New Password**: Must match new password

## 🎨 Frontend Features

- **Bootstrap 5**: Modern UI framework
- **Responsive Design**: Mobile-friendly interface
- **Flash Messages**: Success/error notifications
- **Form Validation**: Client and server-side validation
- **Clean UI**: Professional card-based layout
- **Password Recovery**: Secure email-based password reset
- **User-Friendly Navigation**: Clear links between forms

## 🛠️ Technical Stack

### Backend
- **Django 5.2.6**: Web framework
- **Django REST Framework**: API development
- **SimpleJWT**: JWT token implementation
- **SQLite**: Database (development)
- **Python 3.13**: Programming language

### Frontend
- **HTML5/CSS3**: Markup and styling
- **Bootstrap 5**: UI framework
- **Django Templates**: Server-side rendering

### Development Tools
- **Virtual Environment**: Isolated Python environment
- **Django Admin**: Built-in administration interface
- **Django Debug Toolbar**: Development debugging (can be added)

## 🔒 Security Features

1. **JWT Token Security**:
   - Short-lived access tokens (60 minutes)
   - Refresh token rotation
   - Bearer token authentication

2. **Django Security**:
   - CSRF protection
   - Password validation
   - Session security
   - SQL injection protection

3. **Form Validation**:
   - Server-side validation
   - Custom password rules
   - Email format validation

4. **Password Recovery Security**:
   - Token-based password reset
   - Time-limited reset links (24 hours)
   - Secure token generation using Django's built-in token generator
   - No password exposure in URLs or logs

## 🧪 Testing

### Manual Testing Checklist
- [ ] User registration works
- [ ] User login/logout works
- [ ] JWT token generation works
- [ ] Token refresh works
- [ ] Protected routes require authentication
- [ ] Form validation displays errors correctly
- [ ] Forgot password form accepts valid email
- [ ] OTP generation and email delivery works
- [ ] OTP verification with valid code works
- [ ] OTP verification rejects invalid/expired codes
- [ ] Password reset after OTP verification works
- [ ] Used OTPs cannot be reused
- [ ] Expired OTPs are rejected
- [ ] Session management works correctly throughout flow
- [ ] OTP cleanup management command works

### Running Tests
```bash
python manage.py test
```

## 📊 Environment Information

**Current Setup**:
- **OS**: Windows
- **Python Version**: 3.13.7
- **Environment Type**: Virtual Environment
- **Python Executable**: `C:/Users/RDJ/Desktop/athapp/.venv/Scripts/python.exe`

**Installed Packages**:
- asgiref (3.9.1)
- Django (5.2.6)
- djangorestframework
- djangorestframework-simplejwt
- PyMySQL
- sqlparse (0.5.3)
- tzdata (2025.2)

## 🚀 Running the Project

**Quick Start**:
```bash
# Navigate to project directory
cd C:\Users\RDJ\Desktop\athapp\auth-app

# Activate virtual environment
C:/Users/RDJ/Desktop/athapp/.venv/Scripts/activate

# Run development server
python manage.py runserver
```

**Access Application**:
- Open browser and go to `http://127.0.0.1:8000/`
- Register a new account or login with existing credentials
- Use API endpoints for JWT token operations

## 📞 API Integration Examples

### Using cURL
```bash
# Get JWT tokens
curl -X POST http://127.0.0.1:8000/api/token/ \
     -H "Content-Type: application/json" \
     -d '{"username": "testuser", "password": "testpass"}'

# Refresh token
curl -X POST http://127.0.0.1:8000/api/token/refresh/ \
     -H "Content-Type: application/json" \
     -d '{"refresh": "your_refresh_token"}'
```

### Using JavaScript/Fetch
```javascript
// Get JWT tokens
const response = await fetch('http://127.0.0.1:8000/api/token/', {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json',
    },
    body: JSON.stringify({
        username: 'testuser',
        password: 'testpass'
    })
});
const tokens = await response.json();
console.log(tokens);
```

## 🔑 Password Recovery System

### ✅ Password Recovery Features Implemented

1. **OTP-Based Password Reset**: Secure 6-digit OTP sent via email
2. **Time-Limited OTPs**: Reset codes expire after 10 minutes
3. **Single-Use OTPs**: Each OTP can only be used once
4. **User-Friendly Interface**: Clean, intuitive multi-step process
5. **Security Best Practices**: No password exposure, secure OTP generation
6. **Professional Email Templates**: HTML-formatted OTP emails
7. **Auto-Cleanup**: Expired OTPs are automatically managed

### Password Recovery Flow (OTP Method)

#### 1. Request Password Reset

**URL**: `http://127.0.0.1:8000/forgot-password/`

**Process**:
1. User enters their email address
2. System generates 6-digit OTP
3. OTP sent via email (expires in 10 minutes)
4. User redirected to OTP verification page

#### 2. Verify OTP

**URL**: `http://127.0.0.1:8000/verify-otp/`

**Process**:
1. User enters 6-digit OTP from email
2. System validates OTP (must be unused and not expired)
3. OTP marked as used
4. User redirected to password reset page

#### 3. Set New Password

**URL**: `http://127.0.0.1:8000/reset-password-otp/`

**Process**:
1. User enters new password and confirmation
2. Password validated according to rules
3. Password securely updated
4. User redirected to login page

### OTP Security Features

**6-Digit Numeric OTP**:
- Randomly generated using secure methods
- 10-minute expiration window
- Single-use only (automatically invalidated after use)

**Session Management**:
- Email stored in session during OTP process
- User ID stored after OTP verification
- Sessions cleared after password reset

**Database Model**:
```python
class PasswordResetOTP(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    otp = models.CharField(max_length=6)
    created_at = models.DateTimeField(default=timezone.now)
    is_used = models.BooleanField(default=False)
    expires_at = models.DateTimeField()
```

### Email Configuration

**Development Mode** (Console Backend):
```python
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
DEFAULT_FROM_EMAIL = 'noreply@authapp.com'
```

**Production Mode** (SMTP Backend):
```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'your-app-password'
```

### Password Recovery Usage Examples

#### 1. Request Password Reset

**Web Interface**:
1. Go to `http://127.0.0.1:8000/login/`
2. Click "Forgot your password?" link
3. Enter email address
4. Click "Send OTP"
5. Check console output (development) or email (production) for 6-digit OTP

#### 2. Verify OTP and Reset Password

**Process**:
1. Enter 6-digit OTP on verification page
2. Click "Verify OTP" (or wait for auto-submit)
3. Enter new password on reset page
4. Confirm new password
5. Click "Reset Password"
6. Login with new password

#### 3. Cleanup Expired OTPs

**Management Command**:
```bash
python manage.py cleanup_otps
```

### OTP Email Template Features

**Professional HTML Email**:
- Responsive design
- Large, clear OTP display
- Expiration warnings
- Security tips and guidelines
- Professional branding

**Email Content**:
- Personalized greeting
- Prominent 6-digit OTP code
- 10-minute expiration notice
- Security best practices
- Step-by-step instructions

## 🔮 Future Enhancements

- [x] Password reset functionality ✅ **COMPLETED**
- [ ] Email verification for new registrations
- [ ] Social authentication (Google, Facebook)
- [ ] User profile management
- [ ] API rate limiting
- [ ] Enhanced logging
- [ ] Docker containerization
- [ ] Production deployment configuration
- [ ] Two-factor authentication (2FA)
- [ ] Account lockout after failed attempts

---

**Last Updated**: September 23, 2025  
**Version**: 1.0  
**Status**: ✅ Fully Functional with JWT Token Support