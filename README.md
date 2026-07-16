# CT200 QA System

AI Engineering Assignment

## Overview

The CT200 QA System is a FastAPI-based backend that parses Markdown medical device documentation, stores it in SQLite, compares document versions, generates QA test cases using Google Gemini, and detects stale test cases when documentation changes.

---

## Features

- Parse Markdown documents into hierarchical sections
- Store documents and nodes in SQLite
- Search document sections
- Create reusable document selections
- Generate AI-powered QA test cases using Google Gemini
- Compare document versions
- Detect stale generated test cases
- REST APIs with Swagger UI
- Unit Tests using Pytest

---

## Tech Stack

- Python 3.13
- FastAPI
- SQLAlchemy
- SQLite
- Google Gemini API
- Pytest

---

## Folder Structure

```
CT200-QA-System
│
├── app
│   ├── routers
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

## Installation

Clone the repository

```bash
git clone <repository-url>
```

Create virtual environment

```bash
python -m venv venv
```

Activate

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file

```env
GEMINI_API_KEY=YOUR_API_KEY
```

---

## Run Server

```bash
uvicorn app.main:app --reload
```

Open Swagger

```
http://127.0.0.1:8000/docs
```

---

## Run Tests

```bash
pytest
```

---

## API Endpoints

### Documents

- POST `/documents/parse`
- GET `/documents`
- GET `/documents/nodes`
- GET `/documents/node/{id}`
- GET `/documents/search`

### Selection

- POST `/selection`
- GET `/selection`
- GET `/selection/{id}`

### Generation

- POST `/generation/{selection_id}`
- GET `/generation`
- GET `/generation/{generation_id}`

---

## AI Workflow

```
Markdown
      │
      ▼
Parser
      │
      ▼
SQLite
      │
      ▼
Selection
      │
      ▼
Gemini
      │
      ▼
Generated QA Test Cases
```

---

## Testing

Run

```bash
pytest
```

Expected

```
2 passed
```

---
