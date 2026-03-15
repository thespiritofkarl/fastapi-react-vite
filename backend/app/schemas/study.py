from pydantic import BaseModel
from typing import Optional

# Shared properties
class StudyBase(BaseModel):
    study_name: str
    site_id_fk: str

# Properties to receive on item creation
class StudyCreate(StudyBase):
    study_id_pk: str

# Properties to receive on item update
class StudyUpdate(BaseModel):
    study_name: Optional[str] = None
    site_id_fk: Optional[str] = None

# Properties shared by models stored in DB
class StudyInDBBase(StudyBase):
    study_id_pk: str

    class Config:
        from_attributes = True

# Properties to return to client
class Study(StudyInDBBase):
    pass

# Properties stored in DB
class StudyInDB(StudyInDBBase):
    pass