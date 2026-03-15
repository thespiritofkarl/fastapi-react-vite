from typing import List, Optional
from sqlalchemy.orm import Session
from app.repositories import study as study_repo
from app.models.study import Study
from app.schemas.study import StudyCreate, StudyUpdate

class StudyService:
    @staticmethod
    def get_study(db: Session, study_id: str) -> Optional[Study]:
        return study_repo.study.get(db, id=study_id)

    @staticmethod
    def get_studies(db: Session, skip: int = 0, limit: int = 100) -> List[Study]:
        return study_repo.study.get_multi(db, skip=skip, limit=limit)

    @staticmethod
    def create_study(db: Session, study_in: StudyCreate) -> Study:
        return study_repo.study.create(db, obj_in=study_in)

    @staticmethod
    def update_study(db: Session, db_study: Study, study_in: StudyUpdate) -> Study:
        return study_repo.study.update(db, db_obj=db_study, obj_in=study_in)

    @staticmethod
    def delete_study(db: Session, study_id: str) -> Study:
        return study_repo.study.remove(db, id=study_id)
