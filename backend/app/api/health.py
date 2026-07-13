from fastapi import APIRouter
import torch

router = APIRouter(prefix="/api", tags=["Health"])

@router.get("/health")
def health():
    return {
        "status": "healthy",
        "cuda": torch.cuda.is_available(),
        "gpu": torch.cuda.get_device_name(0) if torch.cuda.is_available() else "CPU",
        "torch": torch.__version__,
    }