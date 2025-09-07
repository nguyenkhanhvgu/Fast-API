from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import users, posts
from app.database import engine
from app.models import user, post

# Create database tables
user.Base.metadata.create_all(bind=engine)
post.Base.metadata.create_all(bind=engine)

# Create FastAPI instance
app = FastAPI(
    title="FastAPI Tutorial",
    description="A tutorial project for learning FastAPI with PostgreSQL",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(users.router, prefix="/users", tags=["users"])
app.include_router(posts.router, prefix="/posts", tags=["posts"])

@app.get("/")
async def root():
    """
    Root endpoint - welcome message
    """
    return {
        "message": "Welcome to FastAPI Tutorial!",
        "docs": "/docs",
        "redoc": "/redoc",
        "version": "1.0.0"
    }

@app.get("/health")
async def health_check():
    """
    Health check endpoint
    """
    return {"status": "healthy", "message": "FastAPI server is running!"}
