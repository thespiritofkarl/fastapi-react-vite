from sqlalchemy import Column, Integer, String
from app.core.database import Base

class User(Base):
    __tablename__ = "users"

    # Using String for BigQuery compatibility, although Integer can also be used if auto-increment is manually managed
    email = Column(String, primary_key=True, index=True)
