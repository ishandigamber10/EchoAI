from pathlib import Path
from uuid import uuid4
import shutil

from fastapi import UploadFile

from app.config import UPLOAD_DIR


class AudioService:

    @staticmethod
    def save_audio(upload_file: UploadFile) -> Path:

        extension = Path(upload_file.filename).suffix.lower()

        filename = f"{uuid4()}{extension}"

        filepath = UPLOAD_DIR / filename

        with open(filepath, "wb") as buffer:
            shutil.copyfileobj(upload_file.file, buffer)

        return filepath