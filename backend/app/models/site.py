from sqlalchemy import Column, String
from sqlalchemy.orm import relationship
from app.core.database import Base

class Site(Base):
    __tablename__ = "sites"

    site_id_pk = Column(String, primary_key=True, index=True)
    site_name = Column(String, nullable=False)

    # Relationship to Study
    studies = relationship("Study", back_populates="site", cascade="all, delete-orphan")
