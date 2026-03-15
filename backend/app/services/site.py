from typing import List, Optional
from sqlalchemy.orm import Session
from app.repositories import site as site_repo
from app.models.site import Site
from app.schemas.site import SiteCreate, SiteUpdate

class SiteService:
    @staticmethod
    def get_site(db: Session, site_id: str) -> Optional[Site]:
        return site_repo.site.get(db, id=site_id)

    @staticmethod
    def get_sites(db: Session, skip: int = 0, limit: int = 100) -> List[Site]:
        return site_repo.site.get_multi(db, skip=skip, limit=limit)

    @staticmethod
    def create_site(db: Session, site_in: SiteCreate) -> Site:
        return site_repo.site.create(db, obj_in=site_in)

    @staticmethod
    def update_site(db: Session, db_site: Site, site_in: SiteUpdate) -> Site:
        return site_repo.site.update(db, db_obj=db_site, obj_in=site_in)

    @staticmethod
    def delete_site(db: Session, site_id: str) -> Site:
        return site_repo.site.remove(db, id=site_id)
