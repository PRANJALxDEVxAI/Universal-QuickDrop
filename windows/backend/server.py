from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from pydantic import BaseModel

from services.pairing_service import (
    generate_pairing_token,
    validate_pairing_token,
    generate_pairing_qr
)




app = FastAPI(
    title="Universal QuickDrop",
    description="Local file transfer service",
    version="0.1.0"
)


@app.get("/")
def home():
    return {
        "app": "Universal QuickDrop",
        "message": "QuickDrop server is running!"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "QuickDrop"
    }


@app.get("/pair")
def pair():
    return {
        "status": "success",
        "message": "Device pairing endpoint is ready!",
        "app": "Universal QuickDrop"
    }

@app.get("/pair/token")
def create_pairing_token():
    return generate_pairing_token()

class PairRequest(BaseModel):
    token : str

@app.post("/pair/verify")
def verify_pairing(request: PairRequest):
    session_token = validate_pairing_token(request.token)
    if session_token is None:
        return{
            "status" : "failed",
            "message" : "Invalid or Expired pairing token."
        }

    return {
        "status" : "paired",
        "session_token" : session_token
    }


@app.get("/pair/qr")
def create_pairing_qr(host_ip: str):
    qr_image = generate_pairing_qr(host_ip)

    return StreamingResponse(
        qr_image,
        media_type="image/png"
    )