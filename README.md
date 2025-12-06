# API Documentation
Swagger UI: http://localhost:8000/
ReDoc: http://localhost:8000/redoc/
# Usage Examples
1. Register a User
bashcurl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "johndoe",
    "email": "john@example.com",
    "password": "SecurePass123!",
    "password2": "SecurePass123!",
    "first_name": "John",
    "last_name": "Doe"
  }'
2. Login
bashcurl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "johndoe",
    "password": "SecurePass123!"
  }'
Response:
json{
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
3. Create a Task
bashcurl -X POST http://localhost:8000/api/tasks/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -d '{
    "title": "Complete project documentation",
    "description": "Write comprehensive README and API docs",
    "completed": false
  }'
4. Get All Tasks (with Pagination)
bashcurl -X GET "http://localhost:8000/api/tasks/?page=1&page_size=10" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
5. Filter Tasks by Status
bash# Get completed tasks
curl -X GET "http://localhost:8000/api/tasks/?completed=true" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"

# Get pending tasks
curl -X GET "http://localhost:8000/api/tasks/?completed=false" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
6. Search Tasks
bashcurl -X GET "http://localhost:8000/api/tasks/?search=documentation" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
7. Update a Task
bash# Full update (PUT)
curl -X PUT http://localhost:8000/api/tasks/1/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -d '{
    "title": "Updated title",
    "description": "Updated description",
    "completed": true
  }'

# Partial update (PATCH)
curl -X PATCH http://localhost:8000/api/tasks/1/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -d '{
    "completed": true
  }'
8. Delete a Task
bashcurl -X DELETE http://localhost:8000/api/tasks/1/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
Query Parameters
Pagination

page: Page number (default: 1)
page_size: Items per page (default: 10)

# Filtering

completed: Filter by status (true or false)
created_after: Filter tasks created after date (ISO format)
created_before: Filter tasks created before date (ISO format)

# Run All Tests
python manage.py test
# User registration and validation
 JWT authentication (login, token refresh)
 CRUD operations for tasks
 User isolation (users can only access their own tasks)
 Filtering and search functionality
 Pagination
 Authorization checks
 Input validation

# Security Features

 JWT-based authentication with access and refresh tokens
 Password hashing using Django's default PBKDF2 algorithm
 User isolation - users can only access their own tasks
 Input validation and sanitization
 CSRF protection enabled
 Email uniqueness validation

# Database Schema
User Model (Django's built-in)

id: Primary key
username: Unique username
email: Email address
password: Hashed password
first_name: First name (optional)
last_name: Last name (optional)
date_joined: Registration timestamp

# Task Model

id: Primary key (auto-generated)
user: Foreign key to User
title: Task title (max 255 chars)
description: Task description (text)
completed: Boolean status (default: False)
created_at: Creation timestamp
updated_at: Last update timestamp

# Admin Panel
Access the Django admin panel at http://localhost:8000/admin/
Use the superuser credentials created earlier to manage:

Users
Tasks
Authentication tokens


