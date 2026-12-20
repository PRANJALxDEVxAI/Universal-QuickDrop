import time
import secrets
import json
import qrcode
from io import BytesIO


active_pairing_tokens = {}
pairing_codes = {}  # short 6-digit code -> token (for the Android app)
paired_devices = {}


def generate_pairing_token():
    token = secrets.token_urlsafe(32)
    expires_at = time.time() + 120

    active_pairing_tokens[token] = expires_at

    code = f"{secrets.randbelow(1000000):06d}"
    pairing_codes[code] = token

    return {
        "token": token,
        "code": code,
        "expires_at": expires_at
    }
    


def validate_pairing_token(token):
    token = pairing_codes.pop(token, token)  # accept the 6-digit code too
    expires_at = active_pairing_tokens.pop(token , None)
    if expires_at is None:
        return None

    if time.time() > expires_at:
        return None

    session_token = secrets.token_urlsafe(32)

    paired_devices[session_token] = {
        "paired_at": time.time()
    }
    return session_token


def generate_pairing_qr(host_ip, port=8000):
    pairing = generate_pairing_token()

    pairing_url = f"http://{host_ip}:{port}/?token={pairing['token']}"

    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=10,
        border=4
    )

    qr.add_data(pairing_url)
    qr.make(fit=True)

    image = qr.make_image(
        fill_color="black",
        back_color="white"
    )

    image_buffer = BytesIO()
    image.save(image_buffer, format="PNG")
    image_buffer.seek(0)

    return image_buffer


def validate_session_token(session_token):
    session = paired_devices.get(session_token)

    if session is None:
        return False

    session_lifetime = 24 * 60 * 60

    if time.time() - session["paired_at"] > session_lifetime:
        paired_devices.pop(session_token)
        return False

    return True
