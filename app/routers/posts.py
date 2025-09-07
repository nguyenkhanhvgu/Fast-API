from typing import List
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.post import Post, PostCreate, PostUpdate, PostWithOwner
from app.crud import post as crud_post
from app.crud import user as crud_user

router = APIRouter()

@router.get("/", response_model=List[PostWithOwner])
def read_posts(
    skip: int = 0, 
    limit: int = 100, 
    user_id: int = Query(None, description="Filter posts by user ID"),
    db: Session = Depends(get_db)
):
    """
    Retrieve all posts with pagination, optionally filtered by user
    """
    if user_id:
        posts = crud_post.get_posts_by_user(db, user_id=user_id, skip=skip, limit=limit)
    else:
        posts = crud_post.get_posts(db, skip=skip, limit=limit)
    return posts

@router.post("/", response_model=Post, status_code=status.HTTP_201_CREATED)
def create_post(post: PostCreate, db: Session = Depends(get_db)):
    """
    Create a new post
    """
    # Verify that the user exists
    db_user = crud_user.get_user(db, user_id=post.owner_id)
    if not db_user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )
    
    return crud_post.create_post(db=db, post=post)

@router.get("/{post_id}", response_model=PostWithOwner)
def read_post(post_id: int, db: Session = Depends(get_db)):
    """
    Get a specific post by ID, including owner details
    """
    db_post = crud_post.get_post(db, post_id=post_id)
    if db_post is None:
        raise HTTPException(
            status_code=404,
            detail="Post not found"
        )
    return db_post

@router.put("/{post_id}", response_model=Post)
def update_post(post_id: int, post_update: PostUpdate, db: Session = Depends(get_db)):
    """
    Update an existing post
    """
    db_post = crud_post.update_post(db, post_id=post_id, post_update=post_update)
    if db_post is None:
        raise HTTPException(
            status_code=404,
            detail="Post not found"
        )
    return db_post

@router.delete("/{post_id}", response_model=Post)
def delete_post(post_id: int, db: Session = Depends(get_db)):
    """
    Delete a post
    """
    db_post = crud_post.delete_post(db, post_id=post_id)
    if db_post is None:
        raise HTTPException(
            status_code=404,
            detail="Post not found"
        )
    return db_post
