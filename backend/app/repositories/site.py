from sqlalchemy.orm import Session
from typing import Optional
from app.repositories.base import CRUDBase
from app.models.site import Site
from app.schemas.site import SiteCreate, SiteUpdate

class CRUDSite(CRUDBase[Site, SiteCreate, SiteUpdate]):
    def get(self, db: Session, id: str) -> Optional[Site]:
        return db.query(Site).filter(Site.site_id_pk == id).first()

    def remove(self, db: Session, *, id: str) -> Site:
        obj = db.query(Site).filter(Site.site_id_pk == id).first()
        db.delete(obj)
        db.commit()
        return obj

site = CRUDSite(Site)
