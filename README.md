# Backend - FastAPI

Professional FastAPI backend application with PostgreSQL and Redis.

## Tech Stack

- **Framework**: FastAPI
- **Language**: Python 3.11+
- **Database**: PostgreSQL (AsyncPG)
- **Cache**: Redis
- **ORM**: SQLAlchemy 2.0 (Async)
- **Migrations**: Alembic
- **Authentication**: JWT (python-jose)
- **Password Hashing**: Passlib with bcrypt
- **Task Queue**: Celery

## Project Structure

```
backend/
├── app/
│   ├── api/                    # API endpoints
│   │   ├── v1/                # API version 1
│   │   │   ├── endpoints/    # Route handlers
│   │   │   └── router.py      # API router
│   │   └── dependencies.py    # Shared dependencies
│   ├── core/                  # Core functionality
│   │   ├── config.py          # Configuration
│   │   └── security.py        # Security utilities
│   ├── db/                    # Database
│   │   ├── base.py           # Base model
│   │   ├── session.py        # Database session
│   │   └── redis.py          # Redis client
│   ├── models/                # SQLAlchemy models
│   ├── schemas/               # Pydantic schemas
│   ├── services/              # Business logic
│   └── main.py               # Application entry point
├── alembic/                   # Database migrations
├── tests/                     # Test files
├── requirements.txt           # Python dependencies
└── pyproject.toml            # Poetry configuration
```

## Getting Started

### Installation

#### Using pip:

```bash
cd backend
pip install -r requirements.txt
```

#### Using Poetry:

```bash
cd backend
poetry install
```

### Database Setup

1. Make sure PostgreSQL is running
2. Create the database:

```bash
createdb stratifyx_db
```

3. Run migrations:

```bash
alembic upgrade head
```

### Development

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Visit:
- API: [http://localhost:8000](http://localhost:8000)
- Docs: [http://localhost:8000/api/v1/docs](http://localhost:8000/api/v1/docs)
- ReDoc: [http://localhost:8000/api/v1/redoc](http://localhost:8000/api/v1/redoc)

## Environment Variables

Copy `.env` and update with your configuration:

```env
# Database
POSTGRES_SERVER=localhost
POSTGRES_PORT=5433
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
POSTGRES_DB=stratifyx_db

# Redis
REDIS_HOST=localhost
REDIS_PORT=6380
REDIS_DB=0

# Security
SECRET_KEY=your-secret-key-here
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

## API Endpoints

### Authentication
- `POST /api/v1/auth/register` - Register new user
- `POST /api/v1/auth/login` - Login
- `POST /api/v1/auth/refresh` - Refresh token

### Users
- `GET /api/v1/users/me` - Get current user
- `GET /api/v1/users/{id}` - Get user by ID
- `PUT /api/v1/users/me` - Update current user
- `GET /api/v1/users` - List users

### Health
- `GET /api/v1/health` - Basic health check
- `GET /api/v1/health/db` - Database health check
- `GET /api/v1/health/redis` - Redis health check

## Database Migrations

Create a new migration:

```bash
alembic revision --autogenerate -m "Description"
```

Apply migrations:

```bash
alembic upgrade head
```

Rollback:

```bash
alembic downgrade -1
```

## Testing

```bash
pytest
```

With coverage:

```bash
pytest --cov=app tests/
```
