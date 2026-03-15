from sqlalchemy.orm import Session
from typing import Optional
from app.repositories.base import CRUDBase
from app.models.study import Study
from app.schemas.study import StudyCreate, StudyUpdate

class CRUDStudy(CRUDBase[Study, StudyCreate, StudyUpdate]):
    def get(self, db: Session, id: str) -> Optional[Study]:
        return db.query(Study).filter(Study.study_id_pk == id).first()

    def remove(self, db: Session, *, id: str) -> Study:
        obj = db.query(Study).filter(Study.study_id_pk == id).first()
        db.delete(obj)
        db.commit()
        return obj

study = CRUDStudy(Study)
