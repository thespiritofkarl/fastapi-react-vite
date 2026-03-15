from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.user import User, UserCreate, UserUpdate
from app.services.user import UserService

router = APIRouter()

@router.get("/", response_model=List[User])
def read_users(
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100,
) -> Any:
    """
    Retrieve users.
    """
    users = UserService.get_users(db, skip=skip, limit=limit)
    return users

@router.post("/", response_model=User)
def create_user(
    *,
    db: Session = Depends(get_db),
    user_in: UserCreate,
) -> Any:
    """
    Create new user.
    """
    user = UserService.get_user(db, email=user_in.email)
    if user:
        raise HTTPException(
            status_code=400,
            detail="The user with this email already exists in the system.",
        )
    user = UserService.create_user(db, user_in=user_in)
    return user

@router.get("/{email}", response_model=User)
def read_user(
    *,
    db: Session = Depends(get_db),
    email: str,
) -> Any:
    """
    Get user by email.
    """
    user = UserService.get_user(db, email=email)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@router.delete("/{email}", response_model=User)
def delete_user(
    *,
    db: Session = Depends(get_db),
    email: str,
) -> Any:
    """
    Delete a user.
    """
    user = UserService.get_user(db, email=email)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    user = UserService.delete_user(db, email=email)
    return user
