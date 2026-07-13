import json
from uuid import uuid4
from datetime import datetime
from pathlib import Path

from app.config import METADATA_DIR


class MetadataService:

    @staticmethod
    def save_metadata(
        prompt: str,
        input_voice: str,
        output_voice: str,
        generation_time: float,
    ):

        generation_id = str(uuid4())

        metadata = {
            "generation_id": generation_id,
            "prompt": prompt,
            "input_voice": input_voice,
            "output_voice": output_voice,
            "generation_time": round(generation_time, 2),
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

        metadata_file = METADATA_DIR / f"{generation_id}.json"

        with open(metadata_file, "w", encoding="utf-8") as f:
            json.dump(
                metadata,
                f,
                indent=4
            )

        return metadata