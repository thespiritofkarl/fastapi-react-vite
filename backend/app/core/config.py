from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "FastAPI BigQuery React Template"
    API_V1_STR: str = "/api/v1"

    # BigQuery Settings
    BIGQUERY_PROJECT_ID: str = "your-project-id"
    BIGQUERY_DATASET_ID: str = "your_dataset_id"
    # Credentials path is usually set via environment variable GOOGLE_APPLICATION_CREDENTIALS

    # Google Cloud Storage Settings
    GCS_BUCKET_NAME: str = "your-bucket-name"

    class Config:
        env_file = ".env"

settings = Settings()
