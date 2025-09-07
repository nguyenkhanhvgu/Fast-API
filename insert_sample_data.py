"""
Insert example data into PostgreSQL database
"""
import asyncio
from sqlalchemy.orm import Session
from app.database import SessionLocal, engine
from app.models.user import User
from app.models.post import Post
from app.schemas.user import UserCreate
from app.schemas.post import PostCreate
from app.crud import user as crud_user
from app.crud import post as crud_post

def create_sample_data():
    """Create sample users and posts"""
    
    # Create database session
    db = SessionLocal()
    
    try:
        print("🚀 Creating sample data...")
        
        # Sample users data
        sample_users = [
            {
                "email": "john.doe@example.com",
                "full_name": "John Doe",
                "is_active": True
            },
            {
                "email": "jane.smith@example.com", 
                "full_name": "Jane Smith",
                "is_active": True
            },
            {
                "email": "bob.wilson@example.com",
                "full_name": "Bob Wilson", 
                "is_active": True
            },
            {
                "email": "alice.johnson@example.com",
                "full_name": "Alice Johnson",
                "is_active": False
            }
        ]
        
        # Create users
        created_users = []
        for user_data in sample_users:
            # Check if user already exists
            existing_user = crud_user.get_user_by_email(db, email=user_data["email"])
            if existing_user:
                print(f"User {user_data['email']} already exists, skipping...")
                created_users.append(existing_user)
                continue
                
            user_create = UserCreate(**user_data)
            created_user = crud_user.create_user(db=db, user=user_create)
            created_users.append(created_user)
            print(f"✅ Created user: {created_user.full_name} ({created_user.email})")
        
        # Sample posts data
        sample_posts = [
            {
                "title": "Getting Started with FastAPI",
                "content": "FastAPI is a modern, fast (high-performance), web framework for building APIs with Python 3.7+ based on standard Python type hints. In this post, we'll explore the basics of FastAPI and how to create your first API endpoint.",
                "is_published": True,
                "owner_id": created_users[0].id
            },
            {
                "title": "PostgreSQL Database Integration",
                "content": "Learn how to integrate PostgreSQL with your FastAPI application using SQLAlchemy ORM. This tutorial covers database setup, models, and CRUD operations.",
                "is_published": True,
                "owner_id": created_users[0].id
            },
            {
                "title": "Building RESTful APIs",
                "content": "REST (Representational State Transfer) is an architectural style for designing networked applications. This post explains how to build RESTful APIs using FastAPI with proper HTTP methods and status codes.",
                "is_published": True,
                "owner_id": created_users[1].id
            },
            {
                "title": "Authentication and Authorization",
                "content": "Security is crucial in web applications. This draft post will cover implementing JWT-based authentication and role-based authorization in FastAPI applications.",
                "is_published": False,
                "owner_id": created_users[1].id
            },
            {
                "title": "API Documentation with Swagger",
                "content": "One of FastAPI's greatest features is automatic API documentation generation. Learn how to customize and enhance your API docs using Swagger UI and ReDoc.",
                "is_published": True,
                "owner_id": created_users[2].id
            },
            {
                "title": "Testing FastAPI Applications",
                "content": "Testing is an essential part of software development. This post covers how to write comprehensive tests for your FastAPI applications using pytest and httpx.",
                "is_published": False,
                "owner_id": created_users[2].id
            }
        ]
        
        # Create posts
        for post_data in sample_posts:
            post_create = PostCreate(**post_data)
            created_post = crud_post.create_post(db=db, post=post_create)
            print(f"✅ Created post: '{created_post.title}' by user ID {created_post.owner_id}")
        
        print(f"\n🎉 Sample data created successfully!")
        print(f"📊 Total users: {len(created_users)}")
        print(f"📝 Total posts: {len(sample_posts)}")
        
        # Display summary
        print("\n📋 Summary:")
        print("Users:")
        for user in created_users:
            print(f"  - {user.full_name} ({user.email}) - {'Active' if user.is_active else 'Inactive'}")
        
        print("\nPosts:")
        all_posts = crud_post.get_posts(db, limit=100)
        for post in all_posts:
            status = "Published" if post.is_published else "Draft"
            print(f"  - '{post.title}' - {status}")
        
    except Exception as e:
        print(f"❌ Error creating sample data: {e}")
        db.rollback()
    
    finally:
        db.close()

def check_existing_data():
    """Check what data already exists in the database"""
    db = SessionLocal()
    
    try:
        print("🔍 Checking existing data...")
        
        # Check users
        users = crud_user.get_users(db, limit=100)
        print(f"📊 Found {len(users)} users in database")
        
        # Check posts  
        posts = crud_post.get_posts(db, limit=100)
        print(f"📝 Found {len(posts)} posts in database")
        
        if users:
            print("\nExisting users:")
            for user in users:
                print(f"  - {user.full_name} ({user.email})")
                
        if posts:
            print("\nExisting posts:")
            for post in posts:
                print(f"  - '{post.title}' by user ID {post.owner_id}")
        
    except Exception as e:
        print(f"❌ Error checking data: {e}")
    
    finally:
        db.close()

if __name__ == "__main__":
    print("=" * 60)
    print("🗄️  FastAPI PostgreSQL - Sample Data Generator")
    print("=" * 60)
    
    # First check existing data
    check_existing_data()
    print()
    
    # Create sample data
    create_sample_data()
    
    print("\n" + "=" * 60)
    print("✨ You can now test the API endpoints at:")
    print("   • Main API: http://localhost:8000")
    print("   • API Docs: http://localhost:8000/docs")
    print("   • Users API: http://localhost:8000/users/")
    print("   • Posts API: http://localhost:8000/posts/")
    print("=" * 60)
