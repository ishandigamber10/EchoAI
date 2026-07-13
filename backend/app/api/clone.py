from fastapi import APIRouter, UploadFile, File, Form
from fastapi.responses import FileResponse
import traceback

from app.services.audio_service import AudioService
from app.services.clone_service import CloneService

router = APIRouter(
    prefix="/api",
    tags=["Clone"]
)


@router.post("/clone")
async def clone(
    audio: UploadFile = File(...),
    text: str = Form(...)
):
    try:

        print("=" * 70)
        print("Saving uploaded audio...")

        saved_path = AudioService.save_audio(audio)

        print(f"Saved to: {saved_path}")

        print("Generating voice...")

        output_path = CloneService.generate(
            voice_path=str(saved_path),
            text=text
        )

        print(f"Output: {output_path}")

        print("=" * 70)

        return FileResponse(
            path=str(output_path),
            media_type="audio/wav",
            filename=output_path.name
        )

    except Exception:

        traceback.print_exc()

        raise