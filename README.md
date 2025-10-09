# Workflow Automation Dashboard

A full-stack **workflow automation platform** built with **FastAPI**, **React (Vite + TypeScript)**, **PostgreSQL**, and **Docker**.  
It lets you **create, schedule, and manage automations** — such as sending Slack messages or running custom jobs — via a modern dashboard UI.

---

## Features

### Frontend
- Built with **React + TypeScript + Vite**
- Real-time dashboard for viewing and managing automations
- Buttons to **Run**, **Enable**, and **Disable** jobs
- Styled with a dark theme for modern UX

### Backend
- **FastAPI** application running under **Uvicorn**
- Database powered by **SQLAlchemy + PostgreSQL**
- **APScheduler** for background job scheduling (cron-based)
- **Slack integration** using webhooks
- **Hot-reload scheduler** — changes to automations take effect without restarting

### Dockerized Stack
- Backend, database, and frontend all run in containers  
- Easy setup with a single command:
  ```bash
  docker compose up --build
  ```

---

## Tech Stack
- **Frontend** — React + TypeScript + Vite  
- **Backend** — FastAPI + SQLAlchemy (async)  
- **Database** — PostgreSQL  
- **Scheduler** — APScheduler (AsyncIO)  
- **Integrations** — Slack Webhooks  
- **Containerization** — Docker + Docker Compose  

---

## 📁 Project Structure
```bash
workflow_automation_dashboard/
├── backend/
│   ├── core/                # Database and config setup
│   ├── models/              # SQLAlchemy ORM models
│   ├── routes/              # FastAPI routes (automations, logs)
│   ├── services/            # Scheduler and automation runner
│   ├── main.py              # FastAPI entrypoint
│   └── Dockerfile
│
├── frontend/
│   ├── src/
│   │   ├── components/      # UI components (AutomationTable)
│   │   ├── pages/           # Dashboard view
│   │   ├── api.ts           # Axios API config
│   │   └── main.tsx         # React entrypoint
│   └── package.json
│
├── docker-compose.yml
└── README.md
```

---

## ⚙️ Setup Guide ⚙️

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/workflow_automation_dashboard.git
cd workflow_automation_dashboard
```

### 2. Environment Variables
Create a `.env` file in the **backend** directory:
```env
DATABASE_URL=postgresql+asyncpg://postgres:postgres@db:5432/automation_db
SLACK_WEBHOOK_URL=https://hooks.slack.com/services/your/webhook/url
ALLOWED_ORIGINS=["http://localhost:5173"]
LOAD_SCHEDULED_JOBS=True
```

### 3. Run with Docker
```bash
docker compose up --build
```

**Backend:** http://localhost:8000  
**Frontend:** http://localhost:5173  
**API Docs:** http://localhost:8000/docs  

---

## How It Works

1. Automations are stored in the database with fields like:
   - `name`, `trigger`, `action`, `config`, `schedule_cron`, `enabled`
2. The scheduler loads active automations on startup.
3. When triggered, each automation calls a runner that executes an action (e.g., Slack message).
4. Actions and errors are logged in the `automation_logs` table.
5. The React dashboard communicates with the backend via REST API to manage and execute automations.

---

## 💻 Development (Frontend Only)

Run without Docker if needed:
```bash
cd frontend
npm install
npm run dev
```

---

## Future Enhancements
- Add new action types (email, HTTP requests, file triggers)
- Support interval- and date-based scheduling
- Add webhook endpoints for external triggers
- UI to create and edit automations directly from the dashboard

---
