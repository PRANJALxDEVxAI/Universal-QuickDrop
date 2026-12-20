# Universal QuickDrop

**Seamless file, text, and link sharing between your PC and smartphone — without relying on cloud storage or third-party messaging platforms.**

Universal QuickDrop is a local device-to-device transfer application designed to make sharing files and information between Windows PCs and Android smartphones simple, fast, and convenient. Using QR-based device pairing, the project aims to establish a direct connection between devices over the same Wi-Fi network.

## ✨ Key Features

- **QR-Based Pairing:** Connect your smartphone and PC through a QR-based pairing mechanism.
- **Bidirectional Transfers:** Designed to support file sharing in both directions.
- **Text & Link Sharing:** Quickly transfer copied text, notes, and URLs.
- **Local Network Communication:** Transfer data without depending on cloud storage services.
- **Secure Pairing:** Token-based verification to help establish authenticated device connections.
- **Future Cross-Network Support:** Planned support for connecting devices across different networks.

## 🛠️ Tech Stack

| Component | Technology |
|---|---|
| Backend | Python |
| API Framework | FastAPI |
| Server | Uvicorn |
| Authentication | Token-based verification |
| Android Application | Kotlin (Planned) |
| Android UI | Jetpack Compose (Planned) |

## 📂 Project Structure

```text
Universal-QuickDrop/
├── windows/
│   ├── run.py              # starts the server + opens the browser
│   ├── backend/server.py   # FastAPI app
│   ├── services/           # pairing + file/text transfer logic
│   └── static/index.html   # the web UI (PC and phone)
├── android/                # tiny Android app (WebView wrapper, built with Capacitor)
├── .github/workflows/build.yml   # builds QuickDrop.exe and the APK automatically
└── requirements.txt
```

## 🚀 Quick Start

### Option A: Download the apps (easiest)
1. Push this repo to GitHub. The **Build EXE and APK** workflow runs automatically (or run it from the **Actions** tab).
2. Open the finished run and download **QuickDrop-Windows-EXE** and **QuickDrop-Android-APK**.
3. Run `QuickDrop.exe` on your PC. Install the APK on your phone (allow "install unknown apps").

### Option B: Run from source
```bash
pip install -r requirements.txt
cd windows
python run.py
```

### Connect your phone (same Wi-Fi)
- **Easiest:** scan the QR code on the PC screen with your phone camera. It opens QuickDrop in the phone browser, already paired.
- **With the Android app:** type the PC address and the 6-digit code shown on the PC screen.

If the phone can't connect, allow QuickDrop through **Windows Firewall** (private networks).

## 🔌 API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Web UI |
| GET | `/health` | Health check |
| GET | `/pair/token` | New pairing token + 6-digit code (PC only) |
| GET | `/pair/qr` | Pairing QR code image (PC only) |
| POST | `/pair/verify` | Verify token/code, returns session token |
| POST | `/files/upload` | Upload a file |
| GET | `/files` | List shared files |
| GET | `/files/{id}/download` | Download a file |
| DELETE | `/files/{id}` | Delete a file |
| POST / GET | `/text` | Send / list text and links |
| DELETE | `/text/{id}` | Delete a text |

Received files are saved in `~/QuickDrop_Files`.

## 🗺️ Development Roadmap

- [x] Initial FastAPI backend setup
- [x] Server health-check endpoint
- [x] Token-based pairing mechanism
- [x] QR-based pairing foundation
- [x] Android application development
- [x] QR scanning and device authentication
- [x] PC-to-phone file transfers
- [x] Phone-to-PC file transfers
- [x] Text and link sharing
- [x] Improved UI and device management
- [ ] Cross-network connectivity
- [x] Windows executable distribution

## 🎯 Project Goal

The ultimate goal of Universal QuickDrop is to create a unified, lightweight, and convenient ecosystem for transferring information between personal devices.

No cloud uploads. No unnecessary messaging applications. Just your devices communicating with each other.

---

**Developed by [PRANJALxDEVxAI](https://github.com/PRANJALxDEVxAI)**

*Universal QuickDrop — Your devices, connected.*