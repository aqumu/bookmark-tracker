from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

# ----------------------------
# Base user models
# ----------------------------


class UserBase(BaseModel):
    """Shared user properties."""

    public_name: Optional[str] = None


class UserCreate(UserBase):
    """Used for creating a user profile (optional if using Supabase Auth)."""

    pass


class UserUpdate(BaseModel):
    """Used for profile editing via /users/me PUT."""

    public_name: Optional[str] = Field(None, max_length=50)


class UserResponse(BaseModel):
    id: str
    public_name: Optional[str] = None
    created_at: Optional[datetime] = None

    class Config:
        orm_mode = True


# ----------------------------
# Stats and quota
# ----------------------------


class UserStats(BaseModel):
    """Bookmark statistics returned by /users/stats."""

    total_bookmarks: int
    today_bookmarks: int
    last_activity: Optional[datetime]


class UserQuota(BaseModel):
    """Daily quota info."""

    daily_limit: int
    used_today: int
    remaining: int
