# API Testing Guide

Complete guide for creating credentials and testing all API endpoints.

## 📋 Table of Contents
1. [Creating Credentials](#creating-credentials)
2. [API Endpoints Overview](#api-endpoints-overview)
3. [Manual API Testing (cURL)](#manual-api-testing-curl)
4. [Running Unit Tests](#running-unit-tests)


---

## 🔐 Creating Credentials

### Option 1: Create Admin User (Django Superuser)

**Via Terminal:**
```bash
# Activate virtual environment
source venv/bin/activate

# Create superuser
python manage.py createsuperuser
```

Follow the prompts:
- Username: `admin`
- Email: `admin@example.com`
- Password: `admin123` (or your choice)

**Note:** Superusers automatically have admin role and can access all tasks.

### Option 2: Create Regular User (Via API)

**Register a new user:**
```bash
curl -X POST http://127.0.0.1:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "email": "test@example.com",
    "password": "testpass123",
    "password_confirm": "testpass123",
    "role": "user"
  }'
```

**Register an admin user:**
```bash
curl -X POST http://127.0.0.1:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "adminuser",
    "email": "adminuser@example.com",
    "password": "adminpass123",
    "password_confirm": "adminpass123",
    "role": "admin"
  }'
```

**Response:**
```json
{
  "user": {
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "username": "testuser",
    "email": "test@example.com",
    "role": "user"
  },
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

**Save the `access` token for authenticated requests!**

---

## 📡 API Endpoints Overview

### Public Endpoints (No Authentication Required)
- `GET /api/` - API root/info
- `GET /api/health/` - Health check
- `POST /api/auth/register/` - User registration
- `POST /api/auth/login/` - User login
- `POST /api/auth/refresh/` - Refresh JWT token
- `GET /api/docs/` - Swagger UI documentation
- `GET /api/schema/` - OpenAPI schema

### Protected Endpoints (Authentication Required)
- `GET /api/tasks/` - List tasks
- `POST /api/tasks/` - Create task
- `GET /api/tasks/{id}/` - Get task details
- `PUT /api/tasks/{id}/` - Update task (full)
- `PATCH /api/tasks/{id}/` - Update task (partial)
- `DELETE /api/tasks/{id}/` - Delete task

---

## 🧪 Manual API Testing (cURL)

### Step 1: Start the Server

```bash
source venv/bin/activate
python manage.py runserver
```

Server will run at: `http://127.0.0.1:8000`

### Step 2: Test Public Endpoints

#### 1. API Root
```bash
curl -X GET http://127.0.0.1:8000/api/
```

#### 2. Health Check
```bash
curl -X GET http://127.0.0.1:8000/api/health/
```

#### 3. Register User
```bash
curl -X POST http://127.0.0.1:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "email": "test@example.com",
    "password": "testpass123",
    "password_confirm": "testpass123",
    "role": "user"
  }'
```

**Save the `access` token from response!**

#### 4. Login
```bash
curl -X POST http://127.0.0.1:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "password": "testpass123"
  }'
```

**Save the `access` token from response!**

#### 5. Refresh Token
```bash
curl -X POST http://127.0.0.1:8000/api/auth/refresh/ \
  -H "Content-Type: application/json" \
  -d '{
    "refresh": "YOUR_REFRESH_TOKEN_HERE"
  }'
```

### Step 3: Test Protected Endpoints

**Replace `YOUR_ACCESS_TOKEN` with the token from login/register response.**

#### 1. List Tasks
```bash
curl -X GET http://127.0.0.1:8000/api/tasks/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

#### 2. Create Task
```bash
curl -X POST http://127.0.0.1:8000/api/tasks/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "My First Task",
    "description": "This is a test task",
    "completed": false
  }'
```

**Save the task `id` from response!**

#### 3. Get Task Details
```bash
curl -X GET http://127.0.0.1:8000/api/tasks/550e8400-e29b-41d4-a716-446655440000/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

#### 4. Update Task (Full Update)
```bash
curl -X PUT http://127.0.0.1:8000/api/tasks/550e8400-e29b-41d4-a716-446655440000/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Updated Task Title",
    "description": "Updated description",
    "completed": true
  }'
```

#### 5. Partial Update Task
```bash
curl -X PATCH http://127.0.0.1:8000/api/tasks/550e8400-e29b-41d4-a716-446655440000/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "completed": true
  }'
```

#### 6. Delete Task
```bash
curl -X DELETE http://127.0.0.1:8000/api/tasks/550e8400-e29b-41d4-a716-446655440000/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### Step 4: Test Filtering and Search

#### Filter by Completion Status
```bash
curl -X GET "http://127.0.0.1:8000/api/tasks/?completed=true" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

#### Search Tasks
```bash
curl -X GET "http://127.0.0.1:8000/api/tasks/?search=test" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

#### Order Tasks
```bash
curl -X GET "http://127.0.0.1:8000/api/tasks/?ordering=-created_at" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

#### Combined Filters
```bash
curl -X GET "http://127.0.0.1:8000/api/tasks/?completed=false&search=test&ordering=title" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### Step 5: Test Permissions

#### Test as Regular User
1. Register/login as regular user
2. Create a task
3. Try to access another user's task (should return 404)

#### Test as Admin User
1. Register/login as admin user (role: "admin")
2. Should be able to see all tasks from all users

---

## 🧪 Running Unit Tests

### Run All Tests
```bash
source venv/bin/activate
python manage.py test
```

### Run Specific Test Class
```bash
# Authentication tests
python manage.py test api.tests.UserAuthenticationTests

# Task CRUD tests
python manage.py test api.tests.TaskCRUDTests

# Filtering tests
python manage.py test api.tests.TaskFilteringTests

# Health check tests
python manage.py test api.tests.HealthCheckTests
```

### Run Specific Test Method
```bash
python manage.py test api.tests.TaskCRUDTests.test_create_task
```

### Run with Verbose Output
```bash
python manage.py test --verbosity=2
```

---

## 🐛 Troubleshooting

### 401 Unauthorized
- Check token is valid and not expired
- Ensure "Bearer " prefix is included
- Token format: `Authorization: Bearer <token>`

### 404 Not Found
- Check URL is correct
- Check task ID exists
- Regular users can't access other users' tasks

### 400 Bad Request
- Check JSON format is valid
- Check required fields are provided
- Check data types match expected format

### Token Expired
- Use refresh token to get new access token
- Or login again to get new tokens

---

Happy Testing! 🚀

