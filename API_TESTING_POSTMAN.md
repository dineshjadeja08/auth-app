# API Testing Guide for Postman

## 📋 Overview

This guide provides comprehensive API testing instructions for the Django Authentication App using Postman. It covers JWT token authentication, user management, and password recovery endpoints.

## 🚀 Getting Started

### Prerequisites
- Postman installed
- Django server running at `http://127.0.0.1:8000/`
- At least one user account registered

### Base URL
```
http://127.0.0.1:8000
```

## 🔐 Authentication Endpoints

### 1. JWT Token Obtain (Login)

**Endpoint**: `POST /api/token/`

**Purpose**: Get access and refresh tokens for authentication

**Headers**:
```
Content-Type: application/json
```

**Request Body (JSON)**:
```json
{
    "username": "your_username",
    "password": "your_password"
}
```

**Expected Response (200 OK)**:
```json
{
    "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJ0b2tlbl90eXBlIjoiYWNjZXNzIiwiZXhwIjoxNjk1NDcyODAwLCJpYXQiOjE2OTU0NjkyMDAsImp0aSI6IjEyMzQ1Njc4OTAiLCJ1c2VyX2lkIjoxfQ.example_signature",
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTY5NTU1NTYwMCwiaWF0IjoxNjk1NDY5MjAwLCJqdGkiOiIwOTg3NjU0MzIxIiwidXNlcl9pZCI6MX0.example_signature"
}
```

**Error Responses**:
- `401 Unauthorized`: Invalid credentials
- `400 Bad Request`: Missing or invalid fields

**Postman Test Script**:
```javascript
pm.test("Status code is 200", function () {
    pm.response.to.have.status(200);
});

pm.test("Response has access and refresh tokens", function () {
    var jsonData = pm.response.json();
    pm.expect(jsonData).to.have.property('access');
    pm.expect(jsonData).to.have.property('refresh');
});

// Store tokens for other requests
if (pm.response.code === 200) {
    var jsonData = pm.response.json();
    pm.environment.set("access_token", jsonData.access);
    pm.environment.set("refresh_token", jsonData.refresh);
}
```

---

### 2. JWT Token Refresh

**Endpoint**: `POST /api/token/refresh/`

**Purpose**: Refresh access token using refresh token

**Headers**:
```
Content-Type: application/json
```

**Request Body (JSON)**:
```json
{
    "refresh": "{{refresh_token}}"
}
```

**Expected Response (200 OK)**:
```json
{
    "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.new_access_token_payload.new_signature"
}
```

**Error Responses**:
- `401 Unauthorized`: Invalid or expired refresh token
- `400 Bad Request`: Missing refresh token

**Postman Test Script**:
```javascript
pm.test("Status code is 200", function () {
    pm.response.to.have.status(200);
});

pm.test("Response has new access token", function () {
    var jsonData = pm.response.json();
    pm.expect(jsonData).to.have.property('access');
});

// Update stored access token
if (pm.response.code === 200) {
    var jsonData = pm.response.json();
    pm.environment.set("access_token", jsonData.access);
}
```

---

## 👤 User Management Endpoints

### 3. User Registration (Web Form Simulation)

**Endpoint**: `POST /register/`

**Purpose**: Create a new user account

**Headers**:
```
Content-Type: application/x-www-form-urlencoded
X-CSRFToken: {{csrf_token}}
```

**Request Body (Form Data)**:
```
username=testuser
email=test@example.com
password=testpass
confirm_password=testpass
```

**Note**: For web form testing, you need to first get CSRF token:

**Pre-request Script**:
```javascript
pm.sendRequest({
    url: pm.environment.get("base_url") + "/register/",
    method: 'GET'
}, function (err, res) {
    if (err) {
        console.log(err);
    } else {
        var csrfToken = res.text().match(/name="csrfmiddlewaretoken" value="([^"]+)"/);
        if (csrfToken) {
            pm.environment.set("csrf_token", csrfToken[1]);
        }
    }
});
```

**Expected Response**: `302 Redirect` to login page on success

**Postman Test Script**:
```javascript
pm.test("Registration successful", function () {
    pm.expect(pm.response.code).to.be.oneOf([200, 302]);
});
```

---

## 🔑 Password Recovery Endpoints

### 4. Request Password Reset OTP

**Endpoint**: `POST /forgot-password/`

**Purpose**: Request OTP for password reset

**Headers**:
```
Content-Type: application/x-www-form-urlencoded
X-CSRFToken: {{csrf_token}}
```

**Request Body (Form Data)**:
```
email=test@example.com
```

**Expected Response**: `302 Redirect` or `200 OK` with success message

**Postman Test Script**:
```javascript
pm.test("OTP request successful", function () {
    pm.expect(pm.response.code).to.be.oneOf([200, 302]);
});

pm.test("Response contains success message", function () {
    pm.expect(pm.response.text()).to.include("OTP");
});
```

---

### 5. Verify OTP

**Endpoint**: `POST /verify-otp/`

**Purpose**: Verify the OTP sent to email

**Headers**:
```
Content-Type: application/x-www-form-urlencoded
X-CSRFToken: {{csrf_token}}
Cookie: sessionid={{session_id}}
```

**Request Body (Form Data)**:
```
otp=123456
```

**Expected Response**: `302 Redirect` to password reset page on success

**Postman Test Script**:
```javascript
pm.test("OTP verification successful", function () {
    pm.expect(pm.response.code).to.be.oneOf([200, 302]);
});
```

---

### 6. Reset Password with OTP

**Endpoint**: `POST /reset-password-otp/`

**Purpose**: Set new password after OTP verification

**Headers**:
```
Content-Type: application/x-www-form-urlencoded
X-CSRFToken: {{csrf_token}}
Cookie: sessionid={{session_id}}
```

**Request Body (Form Data)**:
```
password=newpassword
confirm_password=newpassword
```

**Expected Response**: `302 Redirect` to login page on success

**Postman Test Script**:
```javascript
pm.test("Password reset successful", function () {
    pm.expect(pm.response.code).to.be.oneOf([200, 302]);
});
```

---

## 🛡️ Protected Endpoints Testing

### 7. Access Protected Resource

**Endpoint**: `GET /home/`

**Purpose**: Test JWT authentication on protected routes

**Headers**:
```
Authorization: Bearer {{access_token}}
```

**Expected Response (200 OK)**: HTML content of home page

**Error Responses**:
- `401 Unauthorized`: Invalid or expired token
- `403 Forbidden`: Valid token but insufficient permissions

**Postman Test Script**:
```javascript
pm.test("Status code is 200", function () {
    pm.response.to.have.status(200);
});

pm.test("Response contains protected content", function () {
    pm.expect(pm.response.text()).to.include("Welcome");
});
```

---

## 🧪 Complete Testing Flow

### Test Sequence 1: Full Authentication Flow

1. **Register New User** → `POST /register/`
2. **Get JWT Tokens** → `POST /api/token/`
3. **Access Protected Resource** → `GET /home/`
4. **Refresh Token** → `POST /api/token/refresh/`
5. **Access Protected Resource Again** → `GET /home/`

### Test Sequence 2: Password Recovery Flow

1. **Request Password Reset** → `POST /forgot-password/`
2. **Verify OTP** → `POST /verify-otp/`
3. **Reset Password** → `POST /reset-password-otp/`
4. **Login with New Password** → `POST /api/token/`

---

## 🔧 Postman Environment Setup

Create a Postman environment with these variables:

```json
{
  "name": "Django Auth App",
  "values": [
    {
      "key": "base_url",
      "value": "http://127.0.0.1:8000",
      "enabled": true
    },
    {
      "key": "access_token",
      "value": "",
      "enabled": true
    },
    {
      "key": "refresh_token",
      "value": "",
      "enabled": true
    },
    {
      "key": "csrf_token",
      "value": "",
      "enabled": true
    },
    {
      "key": "session_id",
      "value": "",
      "enabled": true
    }
  ]
}
```

---

## 📋 Postman Collection Structure

### Collection: Django Authentication API

**Folder: Authentication**
- JWT Token Obtain
- JWT Token Refresh

**Folder: User Management**
- User Registration

**Folder: Password Recovery**
- Request Password Reset OTP
- Verify OTP
- Reset Password with OTP

**Folder: Protected Routes**
- Access Home Page
- Access Admin Panel

---

## 🚨 Common Error Responses

### JWT Token Errors

**Invalid Token (401)**:
```json
{
    "detail": "Given token not valid for any token type",
    "code": "token_not_valid",
    "messages": [
        {
            "token_class": "AccessToken",
            "token_type": "access",
            "message": "Token is invalid or expired"
        }
    ]
}
```

**Missing Token (401)**:
```json
{
    "detail": "Authentication credentials were not provided."
}
```

### Form Validation Errors

**Registration Errors (400)**:
```html
<!-- HTML response with error messages -->
<div class="text-danger">
    <div>This field is required.</div>
    <div>Passwords do not match.</div>
</div>
```

**OTP Verification Errors**:
```html
<!-- HTML response with error messages -->
<div class="text-danger">
    <div>Invalid or expired OTP. Please try again.</div>
</div>
```

---

## 📊 Performance Testing

### Load Testing Scenarios

1. **Concurrent Token Generation**:
   - Endpoint: `POST /api/token/`
   - Users: 10-50 concurrent
   - Duration: 1-5 minutes

2. **Token Refresh Load**:
   - Endpoint: `POST /api/token/refresh/`
   - Users: 10-30 concurrent
   - Duration: 2 minutes

3. **Protected Resource Access**:
   - Endpoint: `GET /home/`
   - Users: 20-100 concurrent
   - Duration: 3 minutes

---

## 🔍 Debugging Tips

### 1. Token Inspection
Use [jwt.io](https://jwt.io) to decode and inspect JWT tokens:
- Copy access token from response
- Paste into jwt.io debugger
- Verify payload and expiration

### 2. Console Output Monitoring
For OTP testing in development:
- Check Django console for OTP codes
- Look for email backend console output
- Monitor session data in browser dev tools

### 3. Database Verification
```sql
-- Check OTP records
SELECT * FROM accounts_passwordresetotp WHERE user_id = 1;

-- Check user accounts
SELECT * FROM auth_user WHERE username = 'testuser';
```

---

## 📦 Postman Collection Export

```json
{
  "info": {
    "name": "Django Auth App API",
    "description": "Comprehensive API testing collection for Django Authentication App",
    "schema": "https://schema.getpostman.com/json/collection/v2.1.0/collection.json"
  },
  "variable": [
    {
      "key": "base_url",
      "value": "http://127.0.0.1:8000"
    }
  ]
}
```

---

## 🎯 Success Criteria

### Authentication Tests
- ✅ JWT tokens obtained successfully
- ✅ Access token refreshes correctly
- ✅ Protected routes accessible with valid token
- ✅ Invalid tokens rejected appropriately

### Password Recovery Tests
- ✅ OTP generated and sent
- ✅ OTP verification works
- ✅ Password reset completes successfully
- ✅ Login works with new password

### Security Tests
- ✅ Expired tokens rejected
- ✅ Invalid OTPs rejected
- ✅ CSRF protection active
- ✅ Session management secure

---

**Last Updated**: September 23, 2025  
**Version**: 1.0  
**Status**: ✅ Ready for Comprehensive API Testing