# Executive Customer Support RAG System

A Retrieval-Augmented Generation (RAG) powered decision support system for customer support leaders.

## Features
- Chat system for support managers, CX leads, and executives
- Handles escalations, summaries, prioritization, and decision support
- Answers questions like:
  - “What are the top issues this week?”
  - “Why are enterprise customers churning?”
  - “Summarize all P1 incidents in the last 48 hours”
  - “What’s the root cause trend for refunds?”
- Ingests internal docs and incident reports
- Intelligent retrieval (priority, time, customer tier, clustering)

## Tech Stack
- Backend: FastAPI, LangChain, FAISS, Postgres
- Frontend: React
- Storage: Postgres (structured data)

## Project Structure

```
executive-support-rag/
├── backend/           # FastAPI backend, LangChain, DB models, API
├── frontend/          # React frontend app
├── shared/            # Shared Python types
├── TicketData.csv     # Sample ticket data
├── input sample/      # Example input files
├── Dockerfile.*       # Dockerfiles for backend/frontend
├── docker-compose.yml # Multi-container orchestration
├── README.md
└── ...
```

## Getting Started

You can run the system locally (manual setup) or with Docker.

---

### 1. Prerequisites

- **Python 3.9+**
- **Node.js 16+ and npm**
- **PostgreSQL** (local or remote)

---

### 2. Quick Start with Docker

1. **Copy and edit environment variables:**
   - In `backend/`, copy `.env.example` to `.env` and fill in your Postgres credentials.

2. **Start all services:**
   ```bash
   docker-compose up --build
   ```
   - Backend: [http://localhost:8000](http://localhost:8000)
   - Frontend: [http://localhost:3000](http://localhost:3000)

---

### 3. Manual Local Setup

#### Backend
```bash
cd backend
cp .env.example .env  # Edit as needed
pip install -r requirements.txt
# Ensure Postgres is running and DB exists
uvicorn app:app --reload
# API at http://localhost:8000
```

#### Frontend
```bash
cd ../frontend
npm install
npm start
# App at http://localhost:3000
```

---

### 4. Usage

- Access the frontend at [http://localhost:3000](http://localhost:3000)
- The frontend communicates with the backend API at [http://localhost:8000](http://localhost:8000)
- Make sure both servers are running for full functionality

---

### 5. Notes

- For production, configure environment variables and use production-ready servers
- Update the database connection in `.env` as needed for your environment
- Shared types are in `shared/types.py`, and sample data is in `TicketData.csv` and `input sample/`
