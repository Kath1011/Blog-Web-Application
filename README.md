# Blog Web Application - Python Frameworks Comparison

A comprehensive blog application built with three different Python web frameworks:
- **Django** - Full-featured web framework
- **Flask** - Lightweight microframework  
- **FastAPI** - Modern, fast web framework for building APIs

All three implementations use MySQL as the database backend.

## Project Structure

```
Blog-Web-Application/
├── django_blog/          # Django implementation
├── flask_blog/           # Flask implementation
├── fastapi_blog/         # FastAPI implementation
├── requirements.txt      # All dependencies
├── .env                 # Environment variables
└── README.md           # This file
```

## Prerequisites

1. Python 3.8+ installed
2. MySQL server installed and running
3. Virtual environment (recommended)

## Setup Instructions

### 1. Create Virtual Environment
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux/Mac
source .venv/bin/activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Database Setup
Create a MySQL database named `blog_db`:
```sql
CREATE DATABASE blog_db;
CREATE USER 'blog_user'@'localhost' IDENTIFIED BY 'your_password';
GRANT ALL PRIVILEGES ON blog_db.* TO 'blog_user'@'localhost';
FLUSH PRIVILEGES;
```

### 4. Environment Configuration
Create a `.env` file with your database credentials:
```
DB_NAME=blog_db
DB_USER=blog_user
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=3306
```

## Running Each Framework

### Django Blog
```bash
cd django_blog
python manage.py migrate
python manage.py runserver
```
Access at: http://localhost:8000

### Flask Blog
```bash
cd flask_blog
flask db upgrade
flask run
```
Access at: http://localhost:5000

### FastAPI Blog
```bash
cd fastapi_blog
uvicorn main:app --reload
```
Access at: http://localhost:8000
API docs at: http://localhost:8000/docs

## Features Implemented

Each framework includes:
- Blog post CRUD operations (Create, Read, Update, Delete)
- User authentication and authorization
- Comment system
- Category/tag management
- Responsive UI templates
- REST API endpoints (FastAPI focus)

## Learning Objectives

This project helps beginners understand:
1. **Framework Differences**: Architecture, conventions, and philosophies
2. **Database Integration**: ORM vs raw SQL
3. **Routing Systems**: URL patterns and request handling
4. **Template Engines**: Django templates vs Jinja2
5. **API Development**: RESTful API design patterns
6. **Authentication**: User management systems

## Framework Comparison

| Feature | Django | Flask | FastAPI |
|---------|--------|-------|---------|
| Learning Curve | Medium | Easy | Medium |
| Built-in Features | Extensive | Minimal | Focused on APIs |
| ORM | Django ORM | SQLAlchemy | SQLAlchemy |
| Admin Panel | ✅ | ❌ | ❌ |
| API Documentation | ❌ | ❌ | ✅ Auto-generated |
| Performance | Good | Good | Excellent |

## Next Steps for Learning

1. Start with Django to understand full-stack development
2. Move to Flask to learn minimal, flexible architecture
3. Try FastAPI to understand modern API development
4. Compare code patterns and approaches
5. Experiment with adding new features
