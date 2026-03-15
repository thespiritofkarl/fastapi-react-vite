from pydantic import BaseModel
from typing import Optional

# Shared properties
class SiteBase(BaseModel):
    site_name: str

# Properties to receive on item creation
class SiteCreate(SiteBase):
    site_id_pk: str

# Properties to receive on item update
class SiteUpdate(BaseModel):
    site_name: Optional[str] = None

# Properties shared by models stored in DB
class SiteInDBBase(SiteBase):
    site_id_pk: str

    class Config:
        from_attributes = True

# Properties to return to client
class Site(SiteInDBBase):
    pass

# Properties stored in DB
class SiteInDB(SiteInDBBase):
    pass