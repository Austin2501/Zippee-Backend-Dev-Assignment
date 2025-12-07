# Task Manager API

A RESTful API for managing tasks built with Django and Django REST Framework. This project is part of the Zippee developer assignment.

## What is This Project?

This is a Task Manager API that provides a complete backend solution for managing tasks with user authentication, role-based access control, and comprehensive CRUD operations. The API supports JWT authentication, task filtering, search functionality, and pagination.

## Features

- ✅ User registration and authentication with JWT
- ✅ Complete CRUD operations for tasks
- ✅ Role-based access control (Admin and Regular User)
- ✅ Task filtering by completion status
- ✅ Search functionality for tasks
- ✅ Pagination support
- ✅ Swagger/OpenAPI documentation
- ✅ Comprehensive unit tests
- ✅ SQLite database (default)

## Prerequisites

- Python 3.9 or higher
- pip (Python package manager)
- Virtual environment (recommended)

## Setup and Run the Application

### Step 1: Navigate to Project Directory

### Step 2: Create and Activate Virtual Environment

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

You should see `(venv)` in your terminal prompt, indicating the virtual environment is active.

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- Django 4.2.27
- Django REST Framework
- djangorestframework-simplejwt (JWT authentication)
- drf-spectacular (Swagger documentation)
- django-cors-headers
- django-filter
- python-decouple

### Step 4: Set Up Environment Variables (Optional)

Create a `.env` file in the root directory (optional, defaults are provided):

```bash
touch .env
```

Add the following to `.env` (optional):
```
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
CORS_ALLOWED_ORIGINS=http://localhost:3000,http://localhost:8000
```

**Note:** The project will work with default values if `.env` is not created.

### Step 5: Run Database Migrations

First, create the initial migrations:

```bash
python manage.py makemigrations
```

Then apply the migrations to create the database:

```bash
python manage.py migrate
```

This will create:
- User model (custom user with roles)
- Task model
- All necessary authentication tables

### Step 6: Run the Development Server

```bash
python manage.py runserver
```

The API will be available at `http://127.0.0.1:8000/`

### Step 7: Create Admin User (Optional)

If you want to access the Django admin panel or create an admin user via command line:

```bash
python manage.py createsuperuser
```

Follow the prompts to set username, email, and password.

## API Testing

For detailed API testing instructions and endpoint documentation, please refer to the [TESTING_GUIDE.md](TESTING_GUIDE.md) file.

You can also access the interactive Swagger documentation at:
- Swagger UI: `http://127.0.0.1:8000/api/docs/`
- OpenAPI Schema: `http://127.0.0.1:8000/api/schema/`, also can get schema and import to postman(for manual api testing).

## Permissions

- **Regular Users:** Can only view, create, update, and delete their own tasks
- **Admin Users:** Can view, create, update, and delete all tasks
- **Unauthenticated Users:** Can only access health check and documentation endpoints
