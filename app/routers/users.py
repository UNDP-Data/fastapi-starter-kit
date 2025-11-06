"""
User endpoints to create and authenticate users.
"""

from uuid import UUID

from fastapi import APIRouter, Depends, status

from ..authentication import authenticate
from ..entities import User, UserBase

router = APIRouter(
    prefix="/users",
    tags=["users"],
    dependencies=[Depends(authenticate)],
)


@router.post(
    path="",
    response_model=User,
    status_code=status.HTTP_201_CREATED,
)
async def create_user(user: UserBase):
    """
    Create a new user.
    """
    # arbitrary user creation logic can be implemented here
    return User(**user.model_dump())


@router.get(
    path="/{uid}",
    response_model=User,
)
async def read_user(uid: UUID):
    """
    Read a user.
    """
    # arbitrary logic to read a user can be implemented here
    return User(uid=uid, email="john.doe@undp.org", position="Placeholder")


@router.put(
    path="/{uid}",
    response_model=User,
)
async def update_user(uid: UUID, user: UserBase):
    """
    Update a user.
    """
    # arbitrary logic to update a user can be implemented here
    return User(uid=uid, **user.model_dump())


@router.delete(
    path="/{uid}",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_user(uid: UUID):
    """
    Delete a user.
    """
    # arbitrary logic to delete a user can be implemented here
