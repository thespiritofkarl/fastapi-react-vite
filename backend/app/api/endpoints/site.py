from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.site import Site, SiteCreate, SiteUpdate
from app.services.site import SiteService

router = APIRouter()

@router.get("/", response_model=List[Site])
def read_sites(
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100,
) -> Any:
    """
    Retrieve sites.
    """
    sites = SiteService.get_sites(db, skip=skip, limit=limit)
    return sites

@router.post("/", response_model=Site)
def create_site(
    *,
    db: Session = Depends(get_db),
    site_in: SiteCreate,
) -> Any:
    """
    Create new site.
    """
    site = SiteService.get_site(db, site_id=site_in.site_id_pk)
    if site:
        raise HTTPException(
            status_code=400,
            detail="The site with this ID already exists in the system.",
        )
    site = SiteService.create_site(db, site_in=site_in)
    return site

@router.get("/{site_id}", response_model=Site)
def read_site(
    *,
    db: Session = Depends(get_db),
    site_id: str,
) -> Any:
    """
    Get site by ID.
    """
    site = SiteService.get_site(db, site_id=site_id)
    if not site:
        raise HTTPException(status_code=404, detail="Site not found")
    return site

@router.delete("/{site_id}", response_model=Site)
def delete_site(
    *,
    db: Session = Depends(get_db),
    site_id: str,
) -> Any:
    """
    Delete a site.
    """
    site = SiteService.get_site(db, site_id=site_id)
    if not site:
        raise HTTPException(status_code=404, detail="Site not found")
    site = SiteService.delete_site(db, site_id=site_id)
    return site
