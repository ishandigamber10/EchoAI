from pathlib import Path
from uuid import uuid4
import time
import torchaudio

from app.config import OUTPUT_DIR
from app.services.model_loader import ModelLoader
from app.services.metadata_service import MetadataService
from app.utils.logger import logger


class CloneService:

    @staticmethod
    def generate(
        voice_path: str,
        text: str,
    ):

        t0 = time.perf_counter()

        model = ModelLoader.get_model()

        t1 = time.perf_counter()

        logger.info("Starting generation...")

        wav = model.generate(
            text=text,
            audio_prompt_path=voice_path
        )

        t2 = time.perf_counter()

        output_path = OUTPUT_DIR / f"{uuid4()}.wav"

        torchaudio.save(
            str(output_path),
            wav.cpu(),
            model.sr
        )

        t3 = time.perf_counter()

        MetadataService.save_metadata(
            prompt=text,
            input_voice=voice_path,
            output_voice=str(output_path),
            generation_time=t3 - t0
        )

        logger.info("=" * 50)
        logger.info(f"Model lookup     : {t1 - t0:.2f} sec")
        logger.info(f"AI generation    : {t2 - t1:.2f} sec")
        logger.info(f"Saving audio     : {t3 - t2:.2f} sec")
        logger.info(f"TOTAL            : {t3 - t0:.2f} sec")
        logger.info("=" * 50)

        return output_path