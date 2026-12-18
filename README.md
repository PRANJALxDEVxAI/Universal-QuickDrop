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
│
├── backend/
│   ├── server.py
│   └── shared/
│
└── README.md
```

*The structure may evolve as development progresses.*

## 🚀 Getting Started

### Prerequisites

- Python 3.10 or later
- Windows PC
- Android smartphone (for future application integration)
- Both devices connected to the same Wi-Fi network

### 1. Clone the Repository

```bash
git clone https://github.com/PRANJALxDEVxAI/Universal-QuickDrop.git
```

### 2. Navigate to the Project

```bash
cd Universal-QuickDrop
```

### 3. Install Dependencies

```bash
pip install fastapi uvicorn
```

### 4. Start the Backend Server

```bash
uvicorn backend.server:app --host 0.0.0.0 --port 8000
```

The backend will now be accessible on your local network.

## 🔌 API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Root endpoint |
| GET | `/health` | Server health check |
| GET | `/pair` | Pairing endpoint |
| GET | `/pair/token` | Generate pairing token |
| POST | `/pair/verify` | Verify pairing token |

## 🗺️ Development Roadmap

- [x] Initial FastAPI backend setup
- [x] Server health-check endpoint
- [x] Token-based pairing mechanism
- [x] QR-based pairing foundation
- [ ] Android application development
- [ ] QR scanning and device authentication
- [ ] PC-to-phone file transfers
- [ ] Phone-to-PC file transfers
- [ ] Text and link sharing
- [ ] Improved UI and device management
- [ ] Cross-network connectivity
- [ ] Windows executable distribution

## 🎯 Project Goal

The ultimate goal of Universal QuickDrop is to create a unified, lightweight, and convenient ecosystem for transferring information between personal devices.

No cloud uploads. No unnecessary messaging applications. Just your devices communicating with each other.

---

**Developed by [PRANJALxDEVxAI](https://github.com/PRANJALxDEVxAI)**

*Universal QuickDrop — Your devices, connected.*