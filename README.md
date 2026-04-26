# O'Reilly FastAPI Blog - Improved Structure

A robust FastAPI application restructured with Django-like app patterns and microservices architecture principles.

## 🎯 Key Improvements

### 1. **Django-like App Structure**
Each feature is now organized as a self-contained app with:
- `models.py` - Database models
- `schemas.py` - Pydantic schemas for validation
- `services.py` - Business logic layer
- `routes.py` - API endpoints
- `dependencies.py` - FastAPI dependencies
- `resources.py` - Helper functions and utilities

### 2. **Service Layer Pattern**
- Separated business logic from route handlers
- Reusable service classes with CRUD operations
- Better testability and maintainability
- Clear separation of concerns

### 3. **Core Utilities Module**
Centralized common functionality in `core/`:
- `models.py` - Base model with common fields
- `schemas.py` - Base schemas and mixins
- `security.py` - Authentication utilities
- `exceptions.py` - Custom exception classes
- `middleware.py` - Request/response middleware
- `error_handlers.py` - Global error handling
- `health.py` - Health check endpoints
- `services.py` - Base service class

### 4. **Enhanced Error Handling**
- Custom exception classes for different error types
- Global exception handlers
- Consistent error response format
- Better error logging

### 5. **Security Improvements**
- Security headers middleware
- Request ID tracking
- Password validation requirements
- JWT token management with session tracking
- CORS configuration

### 6. **Database Improvements**
- Proper connection pooling
- Session management
- UUID primary keys
- Timestamps on all models
- Database indexes on frequently queried fields

### 7. **API Enhancements**
- Pagination support
- Proper HTTP status codes
- Request/response validation
- OpenAPI documentation
- Health check endpoints

### 8. **Testing Infrastructure**
- pytest configuration
- Test fixtures
- In-memory database for tests
- Comprehensive test coverage

## 📁 Project Structure

```
O-rielly-fastAPI/
├── core/                      # Shared utilities (like Django's contrib)
│   ├── __init__.py
│   ├── models.py             # Base model
│   ├── schemas.py            # Base schemas
│   ├── security.py           # Auth utilities
│   ├── exceptions.py         # Custom exceptions
│   ├── middleware.py         # Middleware
│   ├── error_handlers.py     # Error handlers
│   ├── services.py           # Base service
│   └── health.py             # Health checks
├── users/                     # Users app (like Django app)
│   ├── __init__.py
│   ├── models.py
│   ├── schemas.py
│   ├── services.py
│   ├── routes.py
│   ├── dependencies.py
│   └── resources.py
├── blogs/                     # Blogs app (like Django app)
│   ├── __init__.py
│   ├── models.py
│   ├── schemas.py
│   ├── services.py
│   ├── routes.py
│   └── resources.py
├── settings/                  # Configuration
│   ├── __init__.py
│   ├── config.py
│   └── database.py
├── tests/                     # Test suite
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_health.py
│   ├── test_users.py
│   └── test_blogs.py
├── migrations/                # Alembic migrations
├── main.py                    # Application entry point
├── pyproject.toml
└── README.md
```

## 🚀 Getting Started

### Prerequisites
- Python 3.14+
- PostgreSQL

### Installation

1. **Clone the repository**
```bash
git clone <repository-url>
cd O-rielly-fastAPI
```

2. **Create virtual environment**
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment**
Create a `.env` file:
```env
DATABASE_URL=postgresql://postgres:admin@localhost:5432/fastapi
SECRET_KEY=your-secret-key-change-in-production
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

5. **Run the application**
```bash
python main.py
```

6. **Access the API**
- API: http://localhost:8000
- Documentation: http://localhost:8000/docs
- Health Check: http://localhost:8000/api/health

## 🧪 Running Tests

```bash
# Install test dependencies
pip install pytest httpx

# Run tests
pytest

# Run with coverage
pytest --cov=. --cov-report=html
```

## 📝 API Endpoints

### Health Checks
- `GET /api/health` - Health check
- `GET /api/health/live` - Liveness check
- `GET /api/health/ready` - Readiness check

### Users
- `POST /api/users/register` - Register new user
- `POST /api/users/login` - Login
- `POST /api/users/token` - Get access token (OAuth2)
- `GET /api/users/me` - Get current user
- `POST /api/users/logout` - Logout

### Blogs
- `GET /api/blogs/posts` - List all posts (with pagination)
- `POST /api/blogs/posts` - Create post (auth required)
- `GET /api/blogs/posts/{id}` - Get single post
- `PATCH /api/blogs/posts/{id}` - Update post (auth required)
- `DELETE /api/blogs/posts/{id}` - Delete post (auth required)

## 🔧 Architecture Patterns

### 1. Layered Architecture
```
Routes (Controllers) → Services (Business Logic) → Models (Data Layer)
```

### 2. Dependency Injection
- FastAPI's `Depends()` for database sessions
- Authentication dependencies
- Service layer injection

### 3. Repository Pattern
- Service classes abstract database operations
- Easy to swap data sources
- Testable with mock services

### 4. Middleware Pipeline
```
Request → Security Headers → Request Logging → CORS → Route Handler → Response
```

## 🛡️ Security Features

- Argon2 password hashing
- JWT token authentication
- Session management with revocation
- Security headers (XSS, Clickjacking protection)
- Input validation with Pydantic
- SQL injection protection (SQLAlchemy ORM)

## 📊 Monitoring & Observability

- Request logging with timing
- Request ID tracking
- Health check endpoints
- Error tracking and logging
- Process time headers

## 🔄 Migration from Old Structure

Key changes made:
1. ✅ Fixed database session management
2. ✅ Added service layer for business logic
3. ✅ Improved error handling
4. ✅ Added proper validation
5. ✅ Fixed security issues (hardcoded secrets)
6. ✅ Added pagination
7. ✅ Improved schema validation
8. ✅ Added comprehensive tests
9. ✅ Better code organization
10. ✅ Added middleware for security and logging

## 📚 Best Practices Implemented

- ✅ Separation of concerns
- ✅ DRY (Don't Repeat Yourself)
- ✅ Single Responsibility Principle
- ✅ Dependency Injection
- ✅ Layered architecture
- ✅ Comprehensive error handling
- ✅ Input validation
- ✅ Security best practices
- ✅ Test-driven development support
- ✅ Clean code principles

## 🤝 Contributing

1. Create feature branch
2. Write tests
3. Implement feature
4. Submit pull request

## 📄 License

MIT License

## 📧 Support

For issues and questions, please open an issue on GitHub.
