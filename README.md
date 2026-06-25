# Folda AI Environmental Intelligence Platform

Folda is an AI-powered environmental intelligence and circular resource matching platform for SMEs. The name comes from an Old English word for earth, land, or ground, and also suggests a folder that contains connected engines for classification, circular reuse, network data, and operations.

## Product Architecture

- **Folda**: Parent platform for SME environmental intelligence, circular resource matching, and SDG 15 reporting.
- **ReSourceIQ**: AI engine for material classification, reuse suggestions, contamination checks, and value recommendation.
- **Upura**: Circular economy engine for reuse pathways, landfill diversion, circular matching, and recovery recommendations.
- **Knode**: Network/data layer connecting SME materials, sourcing signals, recovery partners, pickup activity, and impact data.
- **Vecta**: Operational bridge for pickup coordination, partner matching, logistics status, and SME-to-partner communication.

## Current Implementation

This repository starts from the EcoBridge frontend MVP and preserves the original EcoBridge project separately. The Folda copy currently includes:

- React + Vite frontend
- FastAPI backend scaffold
- PostgreSQL-ready SQLAlchemy data model
- Docker Compose orchestration for frontend, backend, and database
- Role-based onboarding for SMEs, recovery partners, and admins
- Waste/material logging flow
- Pickup request and partner listing screens
- Messaging, notifications, history, settings, and admin dashboard surfaces
- English/Pidgin language foundation for onboarding, navigation, and settings

## Backend Domain Model

The backend introduces a founder-program-ready domain model:

- Organizations and users for SMEs, recovery partners, and admins
- Material listings for reusable waste, byproducts, and circular resources
- AI assessments for ReSourceIQ classification, value estimates, and contamination risk
- Circular pathways for Upura reuse and recovery recommendations
- Pickup requests and partner matches for Vecta coordination
- Impact events for SDG 15 reporting

## API Surface

Base URL: `http://localhost:8000`

- `GET /api/health`
- `POST /api/resource-iq/classify`
- `GET /api/knode/listings`
- `POST /api/knode/listings`
- `GET /api/knode/listings/{listing_id}`
- `GET /api/vecta/pickups`
- `POST /api/vecta/pickups`
- `PATCH /api/vecta/pickups/{pickup_id}/status`
- `GET /api/impact/summary`

## Local Development

Frontend only:

```bash
cd folda-frontend
npm install
npm run dev
```

Backend only:

```bash
cd folda-backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
uvicorn app.main:app --reload
```

Full stack with Docker:

```bash
docker compose up --build
```

Services:

- Frontend: `http://localhost:5173`
- Backend: `http://localhost:8000`
- API docs: `http://localhost:8000/docs`
- PostgreSQL: `localhost:5432`

## Why PostgreSQL and Docker

PostgreSQL gives Folda reliable relational integrity for listings, partners, pickups, matches, and impact records. That matters because the venture depends on trustable recovery-chain data, not just loose marketplace posts.

Docker makes the stack repeatable for demos, judging, founder-program review, and future contributors. It lets the frontend, backend, and database start together without manual machine setup.

## Git Workflow

Use feature branches and commit in small milestones:

```bash
git switch -c feat/your-feature-name
git add .
git commit -m "feat: describe the change"
git push origin feat/your-feature-name
```

Do not push directly to `main` after the remote repository is connected.
