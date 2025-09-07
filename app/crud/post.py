from typing import List, Optional
from sqlalchemy.orm import Session
from app.models.post import Post
from app.schemas.post import PostCreate, PostUpdate

def get_post(db: Session, post_id: int) -> Optional[Post]:
    """
    Get a post by ID
    """
    return db.query(Post).filter(Post.id == post_id).first()

def get_posts(db: Session, skip: int = 0, limit: int = 100) -> List[Post]:
    """
    Get all posts with pagination
    """
    return db.query(Post).offset(skip).limit(limit).all()

def get_posts_by_user(db: Session, user_id: int, skip: int = 0, limit: int = 100) -> List[Post]:
    """
    Get all posts by a specific user
    """
    return db.query(Post).filter(Post.owner_id == user_id).offset(skip).limit(limit).all()

def create_post(db: Session, post: PostCreate) -> Post:
    """
    Create a new post
    """
    db_post = Post(
        title=post.title,
        content=post.content,
        is_published=post.is_published,
        owner_id=post.owner_id
    )
    db.add(db_post)
    db.commit()
    db.refresh(db_post)
    return db_post

def update_post(db: Session, post_id: int, post_update: PostUpdate) -> Optional[Post]:
    """
    Update an existing post
    """
    db_post = get_post(db, post_id)
    if not db_post:
        return None
    
    update_data = post_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_post, field, value)
    
    db.commit()
    db.refresh(db_post)
    return db_post

def delete_post(db: Session, post_id: int) -> Optional[Post]:
    """
    Delete a post
    """
    db_post = get_post(db, post_id)
    if not db_post:
        return None
    
    db.delete(db_post)
    db.commit()
    return db_post
