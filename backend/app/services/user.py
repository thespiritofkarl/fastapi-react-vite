from typing import List, Optional
from sqlalchemy.orm import Session
from app.repositories import user as user_repo
from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate

class UserService:
    @staticmethod
    def get_user(db: Session, email: str) -> Optional[User]:
        return user_repo.user.get_by_email(db, email=email)

    @staticmethod
    def get_users(db: Session, skip: int = 0, limit: int = 100) -> List[User]:
        return user_repo.user.get_multi(db, skip=skip, limit=limit)

    @staticmethod
    def create_user(db: Session, user_in: UserCreate) -> User:
        return user_repo.user.create(db, obj_in=user_in)

    @staticmethod
    def update_user(db: Session, db_user: User, user_in: UserUpdate) -> User:
        return user_repo.user.update(db, db_obj=db_user, obj_in=user_in)

    @staticmethod
    def delete_user(db: Session, email: str) -> User:
        return user_repo.user.remove(db, id=email)
