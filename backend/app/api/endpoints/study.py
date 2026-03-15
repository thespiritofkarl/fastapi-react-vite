from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.study import Study, StudyCreate, StudyUpdate
from app.services.study import StudyService
from app.services.site import SiteService

router = APIRouter()

@router.get("/", response_model=List[Study])
def read_studies(
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100,
) -> Any:
    """
    Retrieve studies.
    """
    studies = StudyService.get_studies(db, skip=skip, limit=limit)
    return studies

@router.post("/", response_model=Study)
def create_study(
    *,
    db: Session = Depends(get_db),
    study_in: StudyCreate,
) -> Any:
    """
    Create new study.
    """
    # Verify site exists
    site = SiteService.get_site(db, site_id=study_in.site_id_fk)
    if not site:
        raise HTTPException(
            status_code=400,
            detail="The referenced site ID does not exist.",
        )

    study = StudyService.get_study(db, study_id=study_in.study_id_pk)
    if study:
        raise HTTPException(
            status_code=400,
            detail="The study with this ID already exists in the system.",
        )
    study = StudyService.create_study(db, study_in=study_in)
    return study

@router.get("/{study_id}", response_model=Study)
def read_study(
    *,
    db: Session = Depends(get_db),
    study_id: str,
) -> Any:
    """
    Get study by ID.
    """
    study = StudyService.get_study(db, study_id=study_id)
    if not study:
        raise HTTPException(status_code=404, detail="Study not found")
    return study

@router.delete("/{study_id}", response_model=Study)
def delete_study(
    *,
    db: Session = Depends(get_db),
    study_id: str,
) -> Any:
    """
    Delete a study.
    """
    study = StudyService.get_study(db, study_id=study_id)
    if not study:
        raise HTTPException(status_code=404, detail="Study not found")
    study = StudyService.delete_study(db, study_id=study_id)
    return study
