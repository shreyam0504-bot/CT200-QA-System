# CT200 QA System

AI Engineering Assignment

---

## Overview

The **CT200 QA System** is a FastAPI-based backend application that automates software QA documentation for a medical device manual.

The system parses Markdown documentation into a hierarchical structure, stores it in SQLite, compares multiple document versions, allows users to select relevant sections, generates structured QA test cases using **Google Gemini**, and detects stale test cases whenever the documentation changes.

---

## Features

- Parse Markdown documents into hierarchical sections
- Store documents and nodes in SQLite
- Search document sections
- Create reusable document selections
- Generate AI-powered QA test cases using Google Gemini
- Compare document versions
- Detect stale generated test cases
- REST APIs with automatic Swagger documentation
- Unit tests using Pytest

---

## Tech Stack

- Python 3.13
- FastAPI
- SQLAlchemy
- SQLite
- Google Gemini API
- Pytest

---

## Project Structure

```text
CT200-QA-System
│
├── app
│   ├── routers
│   │   ├── document.py
│   │   ├── selection.py
│   │   └── generation.py
│   │
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── parser.py
│   ├── crud.py
│   ├── llm.py
│   ├── versioning.py
│   ├── staleness.py
│   └── main.py
│
├── data
│   ├── ct200_manual.md
│   └── ct200_manual_v2.md
│
├── tests
│
├── requirements.txt
├── README.md
└── APPROACH.md
```

---

# Installation

Clone the repository

```bash
git clone <repository-url>
cd CT200-QA-System
```

Create a virtual environment

```bash
python -m venv venv
```

Activate the environment

### Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file in the project root.

```env
GEMINI_API_KEY=YOUR_API_KEY
```

---

# Running the Application

Start the FastAPI server

```bash
uvicorn app.main:app --reload
```

Open Swagger UI

```
http://127.0.0.1:8000/docs
```

---

# API Endpoints

## Documents

| Method | Endpoint | Description |
|---------|----------|-------------|
| POST | `/documents/parse` | Parse Markdown document |
| GET | `/documents` | List documents |
| GET | `/documents/nodes` | List parsed nodes |
| GET | `/documents/node/{id}` | Retrieve a node |
| GET | `/documents/search` | Search document sections |

---

## Selection

| Method | Endpoint | Description |
|---------|----------|-------------|
| POST | `/selection` | Create selection |
| GET | `/selection` | List selections |
| GET | `/selection/{id}` | Retrieve selection |

---

## Generation

| Method | Endpoint | Description |
|---------|----------|-------------|
| POST | `/generation/{selection_id}` | Generate AI QA test cases |
| GET | `/generation` | List generated outputs |
| GET | `/generation/{generation_id}` | Retrieve generated output |

---

# AI Workflow

```text
Markdown Document
        │
        ▼
Markdown Parser
        │
        ▼
SQLite Database
        │
        ▼
Document Search
        │
        ▼
Selection
        │
        ▼
Google Gemini
        │
        ▼
Generated QA Test Cases
        │
        ▼
Stored with Source Hash
        │
        ▼
Version Comparison
        │
        ▼
Staleness Detection
```

Generated test cases are associated with the selected document version and the source content hash, allowing stale test cases to be identified whenever documentation changes.

---

# Version Re-ingestion Workflow

The system supports document evolution through the following workflow:

1. Parse the initial version of the Markdown manual.
2. Store all sections in SQLite.
3. Parse the updated document version.
4. Compare both versions using logical identifiers and SHA-256 hashes.
5. Detect Added, Removed, and Modified sections.
6. Identify stale AI-generated test cases.

---

# Running Tests

Execute all unit tests

```bash
pytest
```

Expected output

```text
========================
4 passed
========================
```

---

# Current Limitations

- SQLite is used instead of a dedicated NoSQL database for generated outputs.
- Version matching relies on logical identifiers and content hashes.
- Extremely malformed Markdown hierarchies are not explicitly handled.
- Gemini responses are assumed to be valid JSON.

---

# Future Improvements

- PostgreSQL support
- MongoDB / NoSQL storage for generated outputs
- JWT Authentication
- Background task processing
- Semantic version matching
- PDF document support
- Improved LLM output validation
- Docker deployment

---