"""Pydantic schemas for user payloads (no auth implementation yet)."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.models.enums import UserRole


class UserBase(BaseModel):
    email: str = Field(max_length=255, examples=["inspector@roadpulse.local"])
    full_name: str | None = Field(default=None, max_length=255)
    role: UserRole = UserRole.INSPECTOR
    is_active: bool = True


class UserCreate(UserBase):
    password: str = Field(min_length=8)


class UserRead(UserBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
    updated_at: datetime
