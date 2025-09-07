from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, EmailStr

# Base schema
class UserBase(BaseModel):
    email: EmailStr
    full_name: str
    is_active: Optional[bool] = True

# Schema for creating a user
class UserCreate(UserBase):
    pass

# Schema for updating a user
class UserUpdate(BaseModel):
    email: Optional[EmailStr] = None
    full_name: Optional[str] = None
    is_active: Optional[bool] = None

# Schema for returning user data (with ID and timestamps)
class User(UserBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True

# Schema for user with posts
class UserWithPosts(User):
    posts: List["Post"] = []
    
    class Config:
        from_attributes = True

# Import Post schema (forward reference)
from app.schemas.post import Post
UserWithPosts.model_rebuild()
