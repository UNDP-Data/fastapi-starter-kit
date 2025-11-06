"""
User-related entities (models).
"""

from uuid import UUID, uuid4

from pydantic import BaseModel, EmailStr, Field

__all__ = ["UserBase", "User"]


class UserBase(BaseModel):
    """
    Base user entity used to create and modify users.
    """

    email: EmailStr = Field(
        description="User email",
        examples=["john.doe@undp.org", "jane.doe@un.org"],
    )
    position: str = Field(
        min_length=3,
        max_length=64,
        description="User's position or job title.",
        examples=["Policy Specialist", "Economic Advisor"],
    )


class User(UserBase):
    """
    User entity representing an individual user in the database.
    """

    uid: UUID = Field(default_factory=uuid4)
