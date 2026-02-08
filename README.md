# AxiomCare

Healthcare RAG Platform with Explainable AI and Compliance Intelligence

## Overview

AxiomCare is an intelligent Q&A system that turns healthcare knowledge sources into accurate, compliant answers with full transparency into reasoning and source attribution.

## Features

### Phase 1 (Current - Week 1)
- ✅ Project structure and configuration
- ✅ Docker Compose environment (PostgreSQL, Redis, ChromaDB)
- ✅ Database models and migrations
- ✅ FastAPI application skeleton
- ✅ Health check endpoints

### Phase 1 (Upcoming)
- Document ingestion (PDF, TXT, DOCX)
- Vector-based semantic search
- LLM-powered answer generation
- Source citation and attribution
- REST API

### Phase 2 (Planned)
- Hybrid search (vector + keyword)
- Neo4j knowledge graph integration
- PHI/PII detection and classification
- Multi-agent verification system
- Complete explainability traces
- Healthcare-specific compliance checks

## Tech Stack

**Backend:**
- FastAPI (Python web framework)
- PostgreSQL (primary database)
- ChromaDB (vector store)
- Celery + Redis (async task processing)
- LangChain (LLM orchestration)
- OpenAI API (embeddings + generation)

**Frontend:**
- React 18
- Vite
- TanStack Query
- Tailwind CSS

**Infrastructure:**
- Docker & Docker Compose

## Quick Start

### Prerequisites
- Python 3.11+
- Docker Desktop
- Node.js 18+
- OpenAI API key

### Setup

1. Clone and navigate to project:
```bash
cd /Users/shaurya/workspace/axiomcare
```

2. Set up environment:
```bash
cp .env.example .env
# Edit .env and add your OPENAI_API_KEY
```

3. Start Docker services:
```bash
docker-compose up -d
```

4. Install backend dependencies:
```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

5. Run database migrations:
```bash
alembic upgrade head
```

6. Start backend:
```bash
uvicorn app.main:app --reload
```

7. Access application:
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs
- Health Check: http://localhost:8000/api/v1/health

## Development

### Running Tests
```bash
cd backend
source venv/bin/activate
pytest
```

### Database Migrations
```bash
# Create new migration
alembic revision --autogenerate -m "description"

# Apply migrations
alembic upgrade head

# Rollback migration
alembic downgrade -1
```

### Docker Commands
```bash
# Start services
docker-compose up -d

# Stop services
docker-compose down

# View logs
docker-compose logs -f

# Check service status
docker-compose ps
```

## Project Structure

```
axiomcare/
├── backend/
│   ├── app/
│   │   ├── api/v1/          # API endpoints
│   │   ├── models/          # Database models
│   │   ├── schemas/         # Pydantic schemas
│   │   ├── services/        # Business logic
│   │   ├── tasks/           # Celery tasks
│   │   ├── db/              # Database config
│   │   └── utils/           # Utilities
│   ├── alembic/             # Database migrations
│   ├── tests/               # Test suite
│   └── requirements.txt     # Python dependencies
├── frontend/                # React frontend (TBD)
├── docs/                    # Documentation
└── docker-compose.yml       # Docker services
```

## License

MIT
