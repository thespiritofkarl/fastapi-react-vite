import os
import datetime
from google.cloud import storage
from app.core.config import settings

class StorageService:
    @staticmethod
    def _get_client():
        try:
            return storage.Client()
        except Exception as e:
            # Fallback for local testing if no credentials exist
            # This allows the app to start, but will fail later when actually calling GCS
            return None

    @staticmethod
    def upload_file(file_obj, destination_blob_name: str, content_type: str = "application/octet-stream"):
        """Uploads a file to the bucket."""
        client = StorageService._get_client()
        if not client:
            raise Exception("Google Cloud Storage client could not be initialized. Missing credentials?")

        bucket = client.bucket(settings.GCS_BUCKET_NAME)
        blob = bucket.blob(destination_blob_name)

        blob.upload_from_file(file_obj, content_type=content_type)
        return destination_blob_name

    @staticmethod
    def generate_download_signed_url(blob_name: str) -> str:
        """Generates a v4 signed URL for downloading a blob."""
        client = StorageService._get_client()
        if not client:
            raise Exception("Google Cloud Storage client could not be initialized.")

        bucket = client.bucket(settings.GCS_BUCKET_NAME)
        blob = bucket.blob(blob_name)

        url = blob.generate_signed_url(
            version="v4",
            expiration=datetime.timedelta(minutes=15),
            method="GET",
        )
        return url
