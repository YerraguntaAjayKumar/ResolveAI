# ResolveAI

### AI-Powered Enterprise Knowledge Assistant

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi)
![Streamlit](https://img.shields.io/badge/Streamlit-Frontend-FF4B4B?logo=streamlit)
![Docker](https://img.shields.io/badge/Docker-Containerized-2496ED?logo=docker)
![Tests](https://img.shields.io/badge/Tests-40%20Passed-brightgreen)
![Coverage](https://img.shields.io/badge/Coverage-44%25-yellow)
![CI](https://github.com/YerraguntaAjayKumar/ResolveAI/actions/workflows/ci.yml/badge.svg?branch=final)

## Overview

ResolveAI is an AI-powered enterprise knowledge assistant
that enables employees to retrieve relevant information
from organizational documents using natural language.

The application combines Retrieval-Augmented Generation
(RAG), semantic search, secure authentication, role-based
authorization, and independent backend microservices.

The project demonstrates practical software engineering
through REST API development, automated testing,
containerization, service orchestration, and continuous
integration.

## Key Features

### AI and Knowledge Retrieval

- Retrieval-Augmented Generation (RAG)
- Google Gemini LLM integration
- Sentence-transformer embeddings
- Semantic similarity search using ChromaDB
- PDF and text document ingestion
- Document chunking and vector indexing
- Source-aware answer generation
- Similarity-based retrieval filtering
- Fallback responses for irrelevant queries

### Authentication and Security

- JWT-based authentication
- Argon2 password hashing
- Role-based access control (RBAC)
- Employee and administrator roles
- Token expiration and validation
- Protected REST API endpoints
- Administrator-only document management
- Request validation and upload size restrictions
- Parameterized SQLite queries

### Software Engineering

- Independent authentication and RAG microservices
- Modular FastAPI backend architecture
- Streamlit frontend
- Automated unit and API testing
- Mocking and dependency replacement
- Structured exception handling
- Service health and readiness endpoints

### DevOps

- Independent Docker images for three services
- Docker Compose orchestration
- Dependency-aware container startup
- Database and vector-store readiness checks
- Persistent storage using Docker volumes
- GitHub Actions continuous integration
- Automated Docker image build validation
- Static code analysis using Ruff

## System Architecture

```mermaid
flowchart TD
    U[Employee / Administrator] --> F[Streamlit Frontend :8501]

    F --> A[Authentication Service :8001]
    F --> R[RAG Service :8002]

    A --> DB[(SQLite Database)]
    A --> JWT[JWT Authentication]

    R --> V[JWT Validation and RBAC]
    V --> RET[Retrieval Pipeline]

    RET --> E[Sentence Transformer]
    E --> C[(ChromaDB Vector Store)]

    RET --> G[Google Gemini API]
    G --> ANS[Grounded Answer and Sources]
    ANS --> F

    ADM[Administrator] --> F
    F --> DOC[Document Management]
    DOC --> R
```

## RAG Pipeline

```mermaid
flowchart LR
    D[PDF / TXT Documents] --> P[Text Extraction]
    P --> C[Chunking]
    C --> E[Embeddings]
    E --> V[(ChromaDB)]

    Q[User Question] --> QE[Query Embedding]
    QE --> S[Semantic Search]
    V --> S
    S --> F[Distance Filtering]
    F --> CT[Retrieved Context]
    CT --> L[Gemini LLM]
    L --> A[Answer and Sources]
```

### How It Works

1. Organizational documents are uploaded or seeded.
2. Text is extracted and divided into smaller chunks.
3. Sentence transformers generate vector embeddings.
4. Embeddings and source metadata are stored in ChromaDB.
5. An employee submits a natural-language question.
6. The retrieval service searches for relevant chunks.
7. Retrieved results are filtered by similarity distance.
8. Relevant context is supplied to Gemini.
9. The generated answer and document sources are returned.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| Backend | FastAPI, Uvicorn |
| API Validation | Pydantic |
| Generative AI | Google Gemini |
| Embedding Model | all-MiniLM-L6-v2 |
| Vector Database | ChromaDB |
| Relational Database | SQLite |
| Authentication | JWT, PyJWT |
| Password Security | Argon2, pwdlib |
| Document Processing | PyPDF, LangChain Text Splitters |
| Automated Testing | Pytest, Pytest-cov |
| Mocking | unittest.mock, Pytest-mock |
| Static Analysis | Ruff |
| Containerization | Docker, Docker Compose |
| Continuous Integration | GitHub Actions |
| Version Control | Git, GitHub |

## Microservices

| Service | Port | Responsibility |
|---|---:|---|
| Authentication | 8001 | Registration, login, JWT and user management |
| RAG | 8002 | Document indexing, retrieval and answer generation |
| Frontend | 8501 | User interface and service integration |

## Repository Structure

```text
ResolveAI/
|
|-- auth_service/
|   |-- main.py
|   |-- database.py
|   |-- security.py
|   |-- dependencies.py
|   |-- schemas.py
|   |-- create_admin.py
|   |-- requirements.txt
|   `-- Dockerfile
|
|-- rag_service/
|   |-- main.py
|   |-- ingestion.py
|   |-- embeddings.py
|   |-- vector_store.py
|   |-- retrieval.py
|   |-- llm.py
|   |-- security.py
|   |-- dependencies.py
|   |-- schemas.py
|   |-- seed.py
|   |-- requirements.txt
|   `-- Dockerfile
|
|-- frontend/
|   |-- app.py
|   |-- api_client.py
|   |-- requirements.txt
|   `-- Dockerfile
|
|-- knowledge_base/
|
|-- tests/
|   |-- test_auth.py
|   |-- test_rag.py
|   |-- test_security.py
|   |-- test_readiness.py
|   `-- test_setup.py
|
|-- .github/
|   `-- workflows/
|       `-- ci.yml
|
|-- compose.yaml
|-- requirements.txt
|-- requirements-lock.txt
|-- pytest.ini
|-- .env.example
`-- README.md
```

## REST API Reference

### Authentication Service

| Method | Endpoint | Description | Access |
|---|---|---|---|
| GET | `/health` | Service liveness | Public |
| GET | `/ready` | Database readiness | Public |
| POST | `/register` | Register employee | Public |
| POST | `/login` | Authenticate and issue JWT | Public |
| GET | `/me` | Retrieve current user | Authenticated |

### RAG Service

| Method | Endpoint | Description | Access |
|---|---|---|---|
| GET | `/health` | Service liveness | Public |
| GET | `/ready` | Vector-store readiness | Public |
| POST | `/ask` | Retrieve AI-generated answer | Authenticated |
| GET | `/documents` | List indexed documents | Authenticated |
| POST | `/upload` | Upload and index document | Admin |
| DELETE | `/documents/{filename}` | Delete document | Admin |

### Interactive API Documentation

- Authentication: http://localhost:8001/docs
- RAG service: http://localhost:8002/docs

## Authentication and Authorization

```mermaid
sequenceDiagram
    participant U as User
    participant F as Frontend
    participant A as Auth Service
    participant R as RAG Service

    U->>F: Username and password
    F->>A: POST /login
    A->>A: Verify password hash
    A-->>F: JWT access token
    U->>F: Submit question
    F->>R: POST /ask with Bearer token
    R->>R: Validate token and role
    R->>R: Retrieve context and generate answer
    R-->>F: Answer and sources
    F-->>U: Display response
```

### Access Control

| Operation | Employee | Administrator |
|---|---|---|
| Ask questions | Yes | Yes |
| View indexed documents | Yes | Yes |
| Upload documents | No | Yes |
| Delete documents | No | Yes |

## Getting Started

### Prerequisites

- Git
- Docker Desktop with Docker Compose
- Google Gemini API key
- Python 3.12 recommended for local development

### Clone Repository

```bash
git clone -b final https://github.com/YerraguntaAjayKumar/ResolveAI.git
cd ResolveAI
```

### Environment Configuration

Create a local environment file.

```powershell
Copy-Item .env.example .env
```

Configure the following values in `.env`:

```env
JWT_SECRET=your_unique_generated_secret
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-2.5-flash
ACCESS_TOKEN_EXPIRE_MINUTES=30
AUTH_SERVICE_URL=http://localhost:8001
RAG_SERVICE_URL=http://localhost:8002
DATABASE_PATH=./data/users.db
CHROMA_PATH=./data/chroma
```

Generate a secure JWT secret:

```bash
python -c "import secrets; print(secrets.token_urlsafe(48))"
```

Replace the placeholder JWT secret with the generated value.

Never commit actual credentials or API keys.

## Docker Deployment

Build and start all services:

```bash
docker compose up -d --build --wait
```

Check container status:

```bash
docker compose ps
```

Index the sample knowledge base:

```bash
docker compose exec rag python -m rag_service.seed
```

Create an administrator account:

```bash
docker compose exec auth python -m auth_service.create_admin
```

Open the application:

http://localhost:8501

View application logs:

```bash
docker compose logs -f
```

Stop the application:

```bash
docker compose down
```

Named Docker volumes preserve application data across
normal container restarts and recreation.

## Local Development

Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Start the authentication service:

```bash
python -m uvicorn auth_service.main:app --port 8001 --reload
```

Start the RAG service in a separate terminal:

```bash
python -m uvicorn rag_service.main:app --port 8002 --reload
```

Index sample documents:

```bash
python -m rag_service.seed
```

Start the frontend in another terminal:

```bash
python -m streamlit run frontend/app.py
```

## Health and Readiness Monitoring

The application distinguishes between service liveness
and dependency readiness.

| Endpoint | Purpose |
|---|---|
| `/health` | Confirms that the service is responding |
| `/ready` | Confirms that the required database is accessible |

Authentication readiness response:

```json
{
  "status": "ready",
  "database": "connected"
}
```

RAG readiness response:

```json
{
  "status": "ready",
  "vector_store": "connected",
  "indexed_chunks": 3
}
```

The indexed chunk count depends on the knowledge base.

Unavailable dependencies return HTTP 503.

Docker Compose waits for both backend services to become
healthy before starting the frontend.

## Automated Testing

ResolveAI includes automated tests covering authentication,
authorization, retrieval, validation, password security,
and service failure scenarios.

### Verified Test Results

| Test Suite | Tests Passed |
|---|---:|
| Authentication | 13 |
| RAG | 8 |
| Readiness | 6 |
| Security | 8 |
| Setup and password hashing | 5 |
| **Total** | **40** |

### Coverage Baseline

| Metric | Result |
|---|---:|
| Tests passed | 40/40 |
| Test pass rate | 100% |
| Statement coverage | 44% |
| Covered statements | 268/614 |
| Failed tests | 0 |
| Docker services running | 3/3 |
| Verified health and readiness endpoints | 4/4 |

Results recorded on December 15, 2026, from the local
test suite and Docker deployment.

### Run Tests

```bash
python -m pytest -v --tb=short
```

### Generate Coverage Report

```bash
python -m pytest --cov=auth_service --cov=rag_service --cov=frontend --cov-report=term-missing --cov-report=html
```

Open `htmlcov/index.html` to inspect the coverage report.

### Static Code Analysis

```bash
python -m ruff check --select E9,F63,F7,F82 auth_service rag_service frontend tests
```

## Continuous Integration

GitHub Actions automates software validation whenever
repository changes trigger the CI workflow.

```mermaid
flowchart TD
    A[Git Push / Pull Request] --> B[Install Dependencies]
    B --> C[Python Compilation]
    C --> D[Ruff Static Analysis]
    D --> E[Automated Tests]
    E --> F[Coverage and Test Reports]
    F --> G{Tests Passed?}
    G -->|Yes| H[Build Auth Docker Image]
    G -->|Yes| I[Build RAG Docker Image]
    G -->|Yes| J[Build Frontend Docker Image]
    G -->|No| K[Pipeline Failure]
```

The workflow includes:

- Python environment setup
- Dependency installation
- Syntax validation
- Static code analysis
- Automated regression testing
- HTML coverage and JUnit XML reports
- Test artifact uploads
- Docker image build validation

[View GitHub Actions](https://github.com/YerraguntaAjayKumar/ResolveAI/actions)

## Engineering Decisions

| Decision | Rationale |
|---|---|
| Independent microservices | Separation of authentication and retrieval responsibilities |
| FastAPI | Typed REST APIs and automatic API documentation |
| JWT | Stateless access-token validation |
| Argon2 | Secure password hashing |
| ChromaDB | Persistent semantic vector retrieval |
| Sentence transformers | Local embedding generation |
| Gemini | Context-aware natural-language generation |
| Docker Compose | Reproducible multi-service local deployment |
| Mocking | Isolated and repeatable failure-scenario testing |
| Readiness checks | Dependency-aware service startup |

## Current Limitations

- The current statement coverage baseline is 44%.
- Frontend and vector-store testing require expansion.
- Gemini answer generation requires internet access and an API key.
- Readiness checks do not guarantee external LLM availability.
- Retrieval quality depends on document quality and embedding similarity.
- SQLite is intended for the current project scale.
- The CI pipeline validates builds but does not automatically deploy them.

## Future Enhancements

- Increase automated test coverage to 80% or higher.
- Expand frontend and vector-store testing.
- Introduce RAG evaluation datasets and retrieval metrics.
- Add API rate limiting and request monitoring.
- Improve dependency version management.
- Expand end-to-end integration testing.
- Explore production deployment and scalable storage.

## Author

**Ajay Kumar Yerragunta**

Information Technology Undergraduate  
Vasavi College of Engineering, Hyderabad

- [GitHub](https://github.com/YerraguntaAjayKumar)
- [LinkedIn](https://www.linkedin.com/in/ajaykumaryerragunta/)
- [Portfolio](https://yerraguntaajaykumar.github.io/Myportfolio/)

---

ResolveAI demonstrates the integration of AI, backend
engineering, software testing, application security,
and DevOps in an enterprise knowledge-management use case.
