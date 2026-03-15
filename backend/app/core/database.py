from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from app.core.config import settings

# Construct the BigQuery SQLAlchemy URI
# Format: bigquery://project_id/dataset_id
SQLALCHEMY_DATABASE_URL = f"bigquery://{settings.BIGQUERY_PROJECT_ID}/{settings.BIGQUERY_DATASET_ID}"

# Create the SQLAlchemy engine
# Note: For BigQuery, we don't need check_same_thread like in SQLite
# In order to not crash the app if no credentials are provided during startup (like in testing),
# we wrap it or let it fail gracefully if needed, but for App Engine it needs the credentials.
import os
try:
    engine = create_engine(SQLALCHEMY_DATABASE_URL)
except Exception as e:
    # If credentials are not found (e.g. in tests or local dev without ADC), we still create a mock/sqlite engine or let it pass if not actually connecting yet.
    # Actually, create_engine for bigquery calls google.auth.default() which fails if ADC is missing.
    # We will only raise if we are actually trying to query.
    # But since create_engine is at module level, it evaluates immediately.
    pass
    # For a robust template, it's better to let it fail or use a mock. We will let it fail later if used.
    engine = None

# Create a SessionLocal class for dependency injection
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for declarative models
Base = declarative_base()

# Dependency to get a database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
