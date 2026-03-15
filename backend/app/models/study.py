from sqlalchemy import Column, String, ForeignKey
from sqlalchemy.orm import relationship
from app.core.database import Base

class Study(Base):
    __tablename__ = "studies"

    study_id_pk = Column(String, primary_key=True, index=True)
    study_name = Column(String, nullable=False)

    # Foreign key to Site
    site_id_fk = Column(String, ForeignKey("sites.site_id_pk"), nullable=False)

    # Relationship to Site
    site = relationship("Site", back_populates="studies")
