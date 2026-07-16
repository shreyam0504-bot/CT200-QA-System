# CT200 QA System - Approach

## Problem Statement

The goal was to build an AI-assisted QA backend capable of parsing structured Markdown documentation, managing document versions, generating software test cases using an LLM, and identifying stale test cases when documentation changes.

---

# Overall Architecture

The application follows a modular FastAPI architecture.

The backend consists of:

- Markdown Parser
- SQLite Database
- CRUD Layer
- Version Comparison Engine
- Gemini Integration
- REST APIs

---

# Markdown Parsing

The parser scans the Markdown file line by line.

Heading levels are identified using Markdown syntax (`#`, `##`, `###`, etc.).

Each heading becomes a node in a hierarchical tree.

For every node the following metadata is stored:

- Heading
- Content
- Parent Node
- Heading Level
- Logical ID
- SHA256 Content Hash

---

# Database Design

SQLite was selected because it is lightweight and sufficient for the assignment.

The system stores:

- Documents
- Nodes
- Selections
- Generated Test Cases

---

# Version Comparison

Two versions of the manual are parsed independently.

Sections are compared using logical identifiers and SHA256 hashes.

The comparison identifies:

- Added Sections
- Removed Sections
- Modified Sections

---

# AI Test Generation

Google Gemini is used to generate structured software QA test cases.

Each request contains:

- Section title
- Section body

Gemini returns structured JSON containing:

- Test Case Title
- Objective
- Preconditions
- Steps
- Expected Result
- Priority

---

# Staleness Detection

Generated test cases become stale whenever the source document content changes.

This is detected by comparing stored hashes against hashes from the latest document version.

---

# Assumptions

- Markdown headings uniquely identify document sections.
- Input documents follow standard Markdown syntax.
- UTF-8 encoding is used.
- Gemini returns valid JSON.

---

# Future Improvements

- PostgreSQL support
- JWT Authentication
- Background task processing
- Vector search for semantic retrieval
- PDF document support
- Better duplicate version detection