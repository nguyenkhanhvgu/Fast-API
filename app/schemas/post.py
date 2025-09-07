from datetime import datetime
from typing import Optional
from pydantic import BaseModel

# Base schema
class PostBase(BaseModel):
    title: str
    content: str
    is_published: Optional[bool] = False

# Schema for creating a post
class PostCreate(PostBase):
    owner_id: int

# Schema for updating a post
class PostUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    is_published: Optional[bool] = None

# Schema for returning post data (with ID and timestamps)
class Post(PostBase):
    id: int
    owner_id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True

# Schema for post with owner details
class PostWithOwner(Post):
    owner: "User"
    
    class Config:
        from_attributes = True

# Import User schema (forward reference)
from app.schemas.user import User
PostWithOwner.model_rebuild()
