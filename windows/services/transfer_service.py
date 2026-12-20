from pathlib import Path
import hashlib
from uuid import uuid4
import time

TRANSFER_DIR = Path.home() / "QuickDrop_Files"

stored_files = {}

CHUNK_SIZE = 1024 * 1024

def save_uploaded_file(upload_file):
    TRANSFER_DIR.mkdir(parents = True , exist_ok = True)
    file_id = uuid4().hex
    file_path = TRANSFER_DIR / f"{file_id}.bin"

    original_name = Path(upload_file.filename or "upload.bin").name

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


def get_file(file_id):
    return stored_files.get(file_id)


def list_files():
    items = sorted(stored_files.values(), key=lambda m: m["uploaded_at"], reverse=True)
    return [{k: v for k, v in m.items() if k != "path"} for m in items]


def delete_file(file_id):
    meta = stored_files.pop(file_id, None)
    if meta is None:
        return False
    Path(meta["path"]).unlink(missing_ok=True)
    return True


# ---- text / link sharing ----
shared_texts = []


def add_text(text):
    item = {"id": uuid4().hex, "text": text, "at": time.time()}
    shared_texts.insert(0, item)
    del shared_texts[100:]
    return item


def list_texts():
    return shared_texts


def delete_text(text_id):
    for i, t in enumerate(shared_texts):
        if t["id"] == text_id:
            shared_texts.pop(i)
            return True
    return False
