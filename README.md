
# EcoSentinel AI

### Intelligent Wildlife Conservation & Habitat Threat Monitoring Platform

EcoSentinel AI is an AI-powered environmental monitoring platform designed to support wildlife conservation through satellite imagery analysis, biodiversity monitoring and environmental threat assessment.

## Project Objectives

- Monitor habitat and vegetation changes.
- Retrieve and visualize biodiversity observations.
- Monitor environmental threats.
- Generate explainable conservation risk assessments.
- Provide an interactive conservation dashboard.

## Technology Stack

### Frontend
- React.js
- Vite
- Tailwind CSS
- Leaflet

### Backend
- Python
- FastAPI
- SQLAlchemy
- Pydantic

### Database
- SQLite (initial development)
- PostgreSQL + PostGIS (planned)

### AI and Data
- OpenCV
- Scikit-learn
- Rasterio
- GBIF API
- NASA FIRMS
- Sentinel-2 imagery

## Current Development Status

- [x] Repository created
- [x] Backend application foundation
- [x] SQLite database connection
- [x] Environmental report model
- [x] Environmental report APIs
- [ ] React frontend
- [ ] HabitatWatch AI
- [ ] BioTrack AI
- [ ] ThreatWatch
- [ ] EcoRisk Engine
- [ ] Conservation dashboard

## Backend Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/EcoSentinel-AI.git
cd EcoSentinel-AI
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows:

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r backend/requirements.txt
```

### 5. Run the backend

```bash
uvicorn app.main:app --reload --app-dir backend
```

### 6. Open API documentation

http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | / | API welcome |
| GET | /api/v1/health | Backend health |
| POST | /api/v1/reports/ | Create report |
| GET | /api/v1/reports/ | Retrieve reports |
| GET | /api/v1/reports/{id} | Retrieve one report |

## Project Vision

Turning environmental data into actionable wildlife conservation intelligence.

## Development

This project is being developed as a software-only hackathon solution under the WildVisionTech track of HackSprint 3.0.
