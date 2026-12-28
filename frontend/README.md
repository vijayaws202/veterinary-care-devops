# Veterinary Care Platform - Milestone 4 React Frontend

React + TypeScript + Vite frontend for the FastAPI backend from Milestones 1-3.

## Requirements
- Node.js 22 and npm
- Backend available at http://localhost:8000
- Backend endpoints: GET/POST /api/owners, /api/pets, /api/veterinarians, /api/appointments, /api/medical-records; PUT /api/appointments/{id}; PATCH /api/appointments/{id}/cancel

## Start locally (PowerShell 7.6)
From this directory:

```powershell
npm install
npm run dev
```

Open http://localhost:5173 . Vite proxies `/api`, `/healthz`, and `/readyz` to localhost:8000. Start your backend first:

```powershell
docker compose up -d db api
```

Run that command in the project root containing compose.yaml, not in the frontend folder.

## Production build
```powershell
npm run build
docker build -t veterinary-frontend:v1 .
```

The image serves static assets on port 80. In production/Kubernetes, put a reverse proxy in front that routes `/api/` to the FastAPI Service and `/` to the frontend Service. Without this reverse proxy, API requests from the built frontend will return 404 from the static Nginx server.

## Pages
- Dashboard: counts and upcoming appointments
- Owners: create/list
- Pets: create/list
- Veterinarians: create/list
- Appointments: create/list/reschedule/cancel
- Medical Records: create/list

## Troubleshooting
- HTTP 404: backend route missing or previous milestone not deployed.
- HTTP 502 / proxy error: backend not listening on localhost:8000.
- HTTP 422: backend validation rejected input.
- API errors are shown at the top of the page.

## Limitations
Development starter only. No login/RBAC, pagination, editing owners/pets, appointment conflict detection, protected medical records, or production TLS. Use synthetic data, not real patient or client data. The backend must be implemented and migrations applied first. Next milestone: integrate Nginx/Docker Compose, then Kubernetes and security.
