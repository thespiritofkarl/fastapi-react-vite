from typing import Optional
from sqlalchemy.orm import Session
from app.repositories.base import CRUDBase
from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate

class CRUDUser(CRUDBase[User, UserCreate, UserUpdate]):
    def get_by_email(self, db: Session, *, email: str) -> Optional[User]:
        return db.query(User).filter(User.email == email).first()

    def get(self, db: Session, id: str) -> Optional[User]:
        return db.query(User).filter(User.email == id).first()

    def remove(self, db: Session, *, id: str) -> User:
        obj = db.query(User).filter(User.email == id).first()
        db.delete(obj)
        db.commit()
        return obj

user = CRUDUser(User)
