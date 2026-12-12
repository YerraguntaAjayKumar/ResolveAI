# ResolveAI — Enterprise Knowledge Assistant

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Frontend-FF4B4B?logo=streamlit&logoColor=white)
![Gemini](https://img.shields.io/badge/Gemini-Generative_AI-4285F4?logo=google&logoColor=white)
![ChromaDB](https://img.shields.io/badge/ChromaDB-Vector_Database-orange)
![Pytest](https://img.shields.io/badge/Pytest-34_Tests_Passed-0A9EDC?logo=pytest&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Containerization-2496ED?logo=docker&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-CI-2088FF?logo=githubactions&logoColor=white)


An AI-powered enterprise knowledge assistant that uses Retrieval-Augmented Generation (RAG) to deliver context-aware answers from organizational documents.

ResolveAI demonstrates modern software engineering practices by combining generative AI, REST APIs, microservices, secure authentication, automated testing, containerization, and continuous integration.

## Overview

Employees often spend significant time searching through organizational policies, technical documentation, and troubleshooting guides.

ResolveAI simplifies knowledge discovery by allowing employees to ask natural-language questions and receive document-grounded answers with source references.

Administrators can manage the knowledge base through a dedicated interface.

## Key Features

- Retrieval-Augmented Generation using Gemini
- Semantic search using sentence embeddings
- Persistent vector storage with ChromaDB
- PDF and TXT document ingestion
- Document-grounded answers with source references
- JWT-based authentication
- Role-Based Access Control (RBAC)
- Argon2 password hashing
- Independent FastAPI microservices
- Interactive Streamlit frontend
- REST API integration using HTTPX
- Automated testing using Pytest
- Code coverage and static analysis
- Docker and Docker Compose configuration
- GitHub Actions CI pipeline

## System Architecture

```mermaid
flowchart TD
    U[Employee / Administrator] --> UI[Streamlit Frontend]

    UI -->|HTTPX REST API| A[Authentication Service]
    UI -->|HTTPX REST API + JWT| R[RAG Service]

    A --> S[(SQLite Database)]
    A --> J[JWT Token Generation]

    R --> V[JWT Validation and RBAC]
    V --> E[Sentence Transformer]
    E --> C[(ChromaDB)]
    C --> L[Gemini API]
    L --> R

    R -->|Answer and Sources| UI

    G[GitHub Repository] --> CI[GitHub Actions]
    CI --> T[Pytest and Ruff]
    T --> B[Docker Image Builds]
```

## RAG Pipeline

### Document Ingestion

```mermaid
flowchart LR
    A[PDF / TXT] --> B[Text Extraction]
    B --> C[Text Chunking]
    C --> D[Embedding Generation]
    D --> E[(ChromaDB)]
```

### Question Answering

```mermaid
flowchart TD
    A[User Question] --> B[Query Embedding]
    B --> C[Semantic Similarity Search]
    C --> D[Top-K Document Retrieval]
    D --> E{Relevant Context?}
    E -->|Yes| F[Context-Augmented Prompt]
    E -->|No| G[No Relevant Information Found]
    F --> H[Gemini LLM]
    H --> I[Answer with Source References]
```

### RAG Configuration

| Parameter | Configuration |
|---|---|
| Embedding model | all-MiniLM-L6-v2 |
| Embedding dimensions | 384 |
| Vector database | ChromaDB |
| Similarity metric | Cosine distance |
| Chunk size | 500 characters |
| Chunk overlap | 100 characters |
| Default retrieval count | Top 3 |
| LLM provider | Google Gemini |
| Temperature | 0.2 |
| Document formats | PDF and TXT |

The retrieval pipeline filters irrelevant documents using a configurable similarity threshold and instructs the LLM to answer using retrieved context.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Frontend | Streamlit |
| Backend | FastAPI, Uvicorn |
| API Integration | REST, HTTPX, JSON |
| Generative AI | Google Gemini API |
| RAG | LangChain Text Splitters |
| Embeddings | Sentence Transformers |
| Vector Database | ChromaDB |
| Database | SQLite |
| Authentication | JWT, PyJWT |
| Password Security | Argon2, pwdlib |
| Authorization | Role-Based Access Control |
| Testing | Pytest, pytest-mock, FastAPI TestClient |
| Code Quality | Ruff, pytest-cov |
| Containerization | Docker, Docker Compose |
| Continuous Integration | GitHub Actions |
| Version Control | Git, GitHub |
| Orchestration | Kubernetes - experimental |

## Authentication and Authorization

ResolveAI implements token-based authentication and role-based access control.

```mermaid
sequenceDiagram
    participant U as User
    participant F as Streamlit
    participant A as Auth Service
    participant R as RAG Service

    U->>F: Enter credentials
    F->>A: POST /login
    A->>A: Verify password hash
    A-->>F: JWT access token
    U->>F: Ask question
    F->>R: POST /ask with Bearer token
    R->>R: Validate JWT and role
    R->>R: Retrieve context and generate answer
    R-->>F: Answer and sources
    F-->>U: Display response
```

### Role Permissions

| Operation | Employee | Administrator |
|---|---|---|
| Login | Yes | Yes |
| Ask questions | Yes | Yes |
| View knowledge base | Yes | Yes |
| Upload documents | No | Yes |
| Delete documents | No | Yes |

Public registration creates employee accounts only. Administrator accounts are provisioned separately.

## REST API Endpoints

### Authentication Service

Base URL: `http://localhost:8001`

| Method | Endpoint | Access |
|---|---|---|
| GET | /health | Public |
| POST | /register | Public |
| POST | /login | Public |
| GET | /me | Authenticated |

### RAG Service

Base URL: `http://localhost:8002`

| Method | Endpoint | Access |
|---|---|---|
| GET | /health | Public |
| POST | /ask | Authenticated |
| GET | /documents | Authenticated |
| POST | /upload | Administrator |
| DELETE | /documents/{filename} | Administrator |

Interactive API documentation:

- Authentication: http://localhost:8001/docs
- RAG: http://localhost:8002/docs

## Repository Structure

```text
ResolveAI/
|
|-- auth_service/
|   |-- main.py
|   |-- database.py
|   |-- security.py
|   |-- schemas.py
|   |-- dependencies.py
|   |-- create_admin.py
|   |-- requirements.txt
|   |-- Dockerfile
|
|-- rag_service/
|   |-- main.py
|   |-- ingestion.py
|   |-- embeddings.py
|   |-- retrieval.py
|   |-- vector_store.py
|   |-- llm.py
|   |-- security.py
|   |-- schemas.py
|   |-- dependencies.py
|   |-- seed.py
|   |-- requirements.txt
|   |-- Dockerfile
|
|-- frontend/
|   |-- app.py
|   |-- api_client.py
|   |-- requirements.txt
|   |-- Dockerfile
|
|-- tests/
|   |-- conftest.py
|   |-- test_setup.py
|   |-- test_auth.py
|   |-- test_rag.py
|   |-- test_security.py
|
|-- knowledge_base/
|   |-- employee_faq.txt
|   |-- it_policy.txt
|   |-- vpn_guide.txt
|
|-- examples/
|-- k8s/
|-- .github/workflows/ci.yml
|-- compose.yaml
|-- requirements.txt
|-- pytest.ini
|-- .env.example
|-- .gitignore
|-- .dockerignore
|-- README.md
```

## Getting Started

### Prerequisites

- Python 3.12 recommended
- Git
- Gemini API key
- Docker Desktop (optional)
- Kubernetes cluster (optional)

### Clone Repository

```bash
git clone https://github.com/YerraguntaAjayKumar/ResolveAI.git
cd ResolveAI
```

### Create Virtual Environment

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux / macOS:

```bash
source .venv/bin/activate
```

### Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Environment Configuration

Create a `.env` file using `.env.example` as a reference.

```env
GEMINI_API_KEY=your_api_key
GEMINI_MODEL=gemini-2.5-flash
JWT_SECRET=your_secure_random_secret
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
AUTH_SERVICE_URL=http://localhost:8001
RAG_SERVICE_URL=http://localhost:8002
CHROMA_PATH=./data/chroma
DATABASE_PATH=./data/users.db
```

Generate a secure JWT secret:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Never commit actual credentials or the `.env` file.

### Initialize Knowledge Base

```bash
python -m rag_service.seed
```

The first execution may download the sentence embedding model.

### Create Administrator

```bash
python -m auth_service.create_admin
```

### Run Application

Open three terminals from the project directory with the virtual environment activated.

Terminal 1 - Authentication Service:

```bash
python -m uvicorn auth_service.main:app --port 8001
```

Terminal 2 - RAG Service:

```bash
python -m uvicorn rag_service.main:app --port 8002
```

Terminal 3 - Streamlit Frontend:

```bash
python -m streamlit run frontend/app.py
```

Open http://localhost:8501

## Example RAG Interaction

Question:

> How often should I reset my password?

Response:

> Employees must reset their passwords every 90 days [1].

Source:

> [1] it_policy.txt - Page 1

This example uses a synthetic organizational policy included for demonstration purposes.

## Automated Testing

ResolveAI includes automated tests covering authentication, security, document processing, and RAG retrieval behavior.

### Test Coverage Areas

- Password hashing and verification
- User registration and login
- Duplicate account handling
- JWT validation and expiration
- Unauthorized access
- Role-based access restrictions
- Privilege escalation prevention
- Document ingestion and chunking
- Retrieval filtering
- Mocked LLM responses
- Administrator endpoint permissions

### Run Tests

```bash
python -m pytest -v
```

### Verified Local Test Results

| Test Category | Passed |
|---|---:|
| Setup and password security | 5 |
| Authentication | 13 |
| RAG functionality | 8 |
| API security and authorization | 8 |
| Total | 34 |

All 34 tests passed in the verified local test run.

External LLM calls and selected retrieval operations are mocked to make automated tests independent of external API credentials.

### Generate Coverage Report

```bash
python -m pytest --cov=auth_service --cov=rag_service --cov=frontend --cov-report=term-missing --cov-report=html
```

Open `htmlcov/index.html` to inspect coverage.

### Static Code Analysis

```bash
python -m ruff check --select E9,F63,F7,F82 auth_service rag_service frontend tests
```

## Docker Deployment

The project includes independent Dockerfiles for the authentication service, RAG service, and frontend.

```mermaid
flowchart TD
    U[User Browser] --> F[Streamlit Container :8501]
    F --> A[Auth Container :8001]
    F --> R[RAG Container :8002]
    A --> D[(Auth Data Volume)]
    R --> V[(Vector Data Volume)]
    R --> M[(Embedding Model Cache)]
    R --> G[Gemini API]
```

Build and start services:

```bash
docker compose up -d --build
```

Initialize the containerized knowledge base:

```bash
docker compose stop rag
docker compose run --rm --no-deps rag python -m rag_service.seed
docker compose up -d rag
```

Create an administrator:

```bash
docker compose exec auth python -m auth_service.create_admin
```

Check services:

```bash
docker compose ps
docker compose logs
```

Stop services:

```bash
docker compose down
```

Persistent volumes retain database and vector data across normal container restarts.

Docker build and runtime validation are ongoing.

## Continuous Integration

GitHub Actions automates code validation and Docker image build checks.

```mermaid
flowchart TD
    A[Git Push / Pull Request] --> B[GitHub Actions Runner]
    B --> C[Install Dependencies]
    C --> D[Python Syntax Validation]
    D --> E[Ruff Static Analysis]
    E --> F[Pytest Automated Tests]
    F --> G[Coverage Reports]
    G --> H{Tests Passed?}
    H -->|Yes| I[Build Auth Image]
    H -->|Yes| J[Build RAG Image]
    H -->|Yes| K[Build Frontend Image]
    H -->|No| L[Pipeline Failure]
```

Workflow capabilities:

- Event-driven automation
- Python dependency caching
- Automated test execution
- Static code analysis
- Test report artifacts
- Code coverage reports
- Parallel Docker image builds

The automated testing stage has successfully executed in GitHub Actions. Full Docker build verification is ongoing.

Automatic production deployment is not currently configured.

## Kubernetes

Kubernetes is being explored for container orchestration, service discovery, self-healing, persistent storage, and deployment management.

The planned initial deployment focuses on the authentication service using a single replica, Kubernetes Secrets, persistent storage, and health probes.

## Engineering Practices

- Separation of concerns
- Modular application architecture
- Independent microservices
- Environment-based configuration
- Secure password storage
- Stateless token validation
- API-based service communication
- Request validation and error handling
- Automated regression testing
- Mocking and test isolation
- Dependency management
- Continuous integration
- Containerized application packaging

## Current Limitations

- SQLite is intended for lightweight development workloads.
- Retrieval relevance thresholds require further evaluation.
- Generated citations are not independently verified.
- Scanned PDF documents requiring OCR are not supported.
- Production-grade monitoring and rate limiting are not implemented.
- Full container deployment and Kubernetes validation are ongoing.

## Future Enhancements

- PostgreSQL integration
- Advanced document retrieval and reranking
- RAG evaluation and hallucination detection
- Redis-based caching
- Refresh tokens and token revocation
- Conversational memory
- n8n workflow automation
- Centralized logging and monitoring
- Cloud deployment
- Kubernetes-based orchestration
- Continuous deployment

## Author

**Ajay Kumar Yerragunta**

B.E. Information Technology | Vasavi College of Engineering

- GitHub: https://github.com/YerraguntaAjayKumar
- LinkedIn: https://linkedin.com/in/ajaykumaryerragunta
- Portfolio: https://yerraguntaajaykumar.github.io/Myportfolio

---

ResolveAI is an educational enterprise AI engineering project demonstrating the integration of generative AI with modern software development practices.

