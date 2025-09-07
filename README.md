# FastAPI Tutorial with PostgreSQL

A comprehensive tutorial project to learn FastAPI with PostgreSQL database integration.

## Features

- FastAPI web framework
- PostgreSQL database integration with SQLAlchemy
- CRUD operations
- Database models and schemas
- API documentation with Swagger UI
- Environment configuration
- Database migrations with Alembic

## Prerequisites

- Python 3.8 or higher
- PostgreSQL database server
- Git

## Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd fast-api-tutorial
   ```

2. **Create and activate virtual environment:**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # Linux/Mac
   python -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables:**
   ```bash
   cp .env.example .env
   # Edit .env file with your database credentials
   ```

5. **Set up PostgreSQL database:**
   - Create a new database named `fastapi_tutorial`
   - Update database URL in `.env` file

6. **Run database migrations:**
   ```bash
   alembic upgrade head
   ```

## Running the Application

Start the development server:
```bash
uvicorn app.main:app --reload
```

The API will be available at:
- Main API: http://localhost:8000
- API Documentation: http://localhost:8000/docs
- Alternative docs: http://localhost:8000/redoc

## API Endpoints

### Users
- `GET /users/` - Get all users
- `POST /users/` - Create a new user
- `GET /users/{user_id}` - Get user by ID
- `PUT /users/{user_id}` - Update user
- `DELETE /users/{user_id}` - Delete user

### Posts
- `GET /posts/` - Get all posts
- `POST /posts/` - Create a new post
- `GET /posts/{post_id}` - Get post by ID
- `PUT /posts/{post_id}` - Update post
- `DELETE /posts/{post_id}` - Delete post

## Project Structure

```
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application entry point
│   ├── config.py            # Configuration settings
│   ├── database.py          # Database connection and session
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py          # User SQLAlchemy model
│   │   └── post.py          # Post SQLAlchemy model
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── user.py          # User Pydantic schemas
│   │   └── post.py          # Post Pydantic schemas
│   ├── crud/
│   │   ├── __init__.py
│   │   ├── user.py          # User CRUD operations
│   │   └── post.py          # Post CRUD operations
│   └── routers/
│       ├── __init__.py
│       ├── users.py         # User API routes
│       └── posts.py         # Post API routes
├── alembic/                 # Database migration files
├── tests/                   # Test files
├── .env.example             # Environment variables template
├── .gitignore
├── requirements.txt         # Python dependencies
├── alembic.ini              # Alembic configuration
└── README.md
```

## Learning Path

1. **Basic FastAPI Setup** - `app/main.py`
2. **Database Configuration** - `app/database.py`
3. **Models** - `app/models/`
4. **Schemas** - `app/schemas/`
5. **CRUD Operations** - `app/crud/`
6. **API Routes** - `app/routers/`
7. **Testing** - `tests/`

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## License

MIT License
