from pathlib import Path

# -------------------------------------------------
# Base Directories
# -------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

STORAGE_DIR = BASE_DIR / "storage"

UPLOAD_DIR = STORAGE_DIR / "uploads" / "voices"

OUTPUT_DIR = STORAGE_DIR / "outputs" / "generated"

METADATA_DIR = STORAGE_DIR / "metadata"

LOG_DIR = STORAGE_DIR / "logs"

TEMP_DIR = STORAGE_DIR / "temp"

# -------------------------------------------------
# Create Runtime Directories
# -------------------------------------------------

for directory in [
    STORAGE_DIR,
    UPLOAD_DIR,
    OUTPUT_DIR,
    METADATA_DIR,
    LOG_DIR,
    TEMP_DIR,
]:
    directory.mkdir(parents=True, exist_ok=True)