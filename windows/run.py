"""Start QuickDrop on Windows: double-click the .exe (or run `python run.py`)."""
import sys
import threading
import time
import webbrowser

import uvicorn

from backend.server import app, PORT, get_local_ip


def open_browser():
    time.sleep(1.5)
    webbrowser.open(f"http://localhost:{PORT}")


if __name__ == "__main__":
    print("=" * 50)
    print(" Universal QuickDrop is starting...")
    print(f" On this PC:   http://localhost:{PORT}")
    print(f" On your phone: http://{get_local_ip()}:{PORT}  (same Wi-Fi)")
    print(" Keep this window open. Press Ctrl+C to stop.")
    print("=" * 50)
    threading.Thread(target=open_browser, daemon=True).start()
    uvicorn.run(app, host="0.0.0.0", port=PORT, log_level="warning")
