from pathlib import Path
import hashlib
from uuid import uuid4
import time

TRANSFER_DIR = Path(__file__).resolve().parents(1)

stored_files = {}

CHUNK_SIZE = 1024 * 1024

def save_uploaded_file(upload_file):
    TRANSFER_DIR.mkdir(parents = True , exist_ok = True)
    file_id = uuid4().hex
    file_path = TRANSFER_DIR / f"{file_id}.bin"

    original_name = Path(upload_file.filename or "upload bin").name

    file_hash = hashlib.sha256()
    file_size = 0

    try:
        with file_path.open("wb") as output_file:

            while True:
                chunk = upload_file.file.read(CHUNK_SIZE)
                if not chunk:
                    break

                output_file.write(chunk)
                file_hash.update(chunk)
                file_size += len(chunk)


    except Exception:
        file_path.unlink(missing_ok=True)
        raise

    metadata = {
        "id": file_id,
        "filename": original_name,
        "size": file_size,
        "sha256": file_hash.hexdigest(),
        "uploaded_at": time.time(),
        "path": str(file_path)
    }

    stored_files[file_id] = metadata

    return metadata