import os
import socket
import sys
from pathlib import Path

from fastapi import Depends, FastAPI, File, HTTPException, Request, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, StreamingResponse
from pydantic import BaseModel

from services.pairing_service import (
    generate_pairing_token,
    validate_pairing_token,
    validate_session_token,
    generate_pairing_qr,
)
from services import transfer_service as ts

PORT = 8000


def resource_path(name):
    """Works both normally and inside the PyInstaller .exe."""
    base = getattr(sys, "_MEIPASS", Path(__file__).resolve().parents[1])
    return Path(base) / name


def get_local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        return s.getsockname()[0]
    except Exception:
        return "127.0.0.1"
    finally:
        s.close()


app = FastAPI(
    title="Universal QuickDrop",
    description="Local file transfer service",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"]
)


def require_auth(request: Request):
    """The PC itself (localhost) is trusted. Phones need a paired session token."""
    if request.client and request.client.host in ("127.0.0.1", "::1", "localhost"):
        return
    token = request.headers.get("X-Session") or request.query_params.get("s")
    if not token or not validate_session_token(token):
        raise HTTPException(status_code=401, detail="Not paired")


def local_only(request: Request):
    if not request.client or request.client.host not in ("127.0.0.1", "::1", "localhost"):
        raise HTTPException(status_code=403, detail="Only available on the PC")


# ---------- basic ----------
@app.get("/")
def home():
    return FileResponse(resource_path("static/index.html"))


@app.get("/favicon.ico")
def favicon():
    return FileResponse(resource_path("static/favicon.ico"))


@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "QuickDrop"}


@app.get("/info")
def info(request: Request):
    is_pc = request.client.host in ("127.0.0.1", "::1", "localhost")
    return {"is_pc": is_pc, "ip": get_local_ip(), "port": PORT}


# ---------- pairing ----------
@app.get("/pair")
def pair():
    return {
        "status": "success",
        "message": "Device pairing endpoint is ready!",
        "app": "Universal QuickDrop",
    }


@app.get("/pair/token")
def create_pairing_token(_=Depends(local_only)):
    return generate_pairing_token()


class PairRequest(BaseModel):
    token: str


@app.post("/pair/verify")
def verify_pairing(request: PairRequest):
    session_token = validate_pairing_token(request.token)
    if session_token is None:
        return {"status": "failed", "message": "Invalid or Expired pairing token."}
    return {"status": "paired", "session_token": session_token}


@app.get("/pair/qr")
def create_pairing_qr(host_ip: str = "", _=Depends(local_only)):
    qr_image = generate_pairing_qr(host_ip or get_local_ip(), PORT)
    return StreamingResponse(qr_image, media_type="image/png")


@app.get("/auth/check")
def auth_check(_=Depends(require_auth)):
    return {"ok": True}


# ---------- files ----------
@app.post("/files/upload")
def upload(file: UploadFile = File(...), _=Depends(require_auth)):
    return ts.save_uploaded_file(file)


@app.get("/files")
def files(_=Depends(require_auth)):
    return ts.list_files()


@app.get("/files/{file_id}/download")
def download(file_id: str, _=Depends(require_auth)):
    meta = ts.get_file(file_id)
    if meta is None:
        raise HTTPException(status_code=404, detail="File not found")
    return FileResponse(meta["path"], filename=meta["filename"])


@app.delete("/files/{file_id}")
def remove_file(file_id: str, _=Depends(require_auth)):
    if not ts.delete_file(file_id):
        raise HTTPException(status_code=404, detail="File not found")
    return {"deleted": True}


# ---------- text & links ----------
class TextIn(BaseModel):
    text: str


@app.post("/text")
def send_text(body: TextIn, _=Depends(require_auth)):
    if not body.text.strip():
        raise HTTPException(status_code=400, detail="Empty text")
    return ts.add_text(body.text.strip())


@app.get("/text")
def get_texts(_=Depends(require_auth)):
    return ts.list_texts()


@app.delete("/text/{text_id}")
def remove_text(text_id: str, _=Depends(require_auth)):
    if not ts.delete_text(text_id):
        raise HTTPException(status_code=404, detail="Not found")
    return {"deleted": True}
