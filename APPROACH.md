# CT200 QA System - Assignment Approach

## Problem Statement

The objective of this project was to develop an AI-assisted backend system capable of processing structured Markdown documentation for a medical device. The system parses documentation into a hierarchical structure, stores it in a database, compares multiple document versions, generates software QA test cases using a Large Language Model (Google Gemini), and detects stale test cases whenever the source documentation changes.

The goal is to reduce the manual effort required by QA engineers when documentation evolves while maintaining traceability between documentation and generated test cases.

---

# Overall Architecture

The application follows a modular FastAPI architecture.

The backend consists of the following components:

- Markdown Parser
- SQLite Database
- SQLAlchemy ORM
- CRUD Layer
- Version Comparison Engine
- Google Gemini Integration
- Staleness Detection
- REST APIs with Swagger Documentation

The overall workflow is:

```
Markdown Document
        │
        ▼
Markdown Parser
        │
        ▼
SQLite Database
        │
        ▼
Search & Selection APIs
        │
        ▼
Google Gemini
        │
        ▼
Generated Test Cases
        │
        ▼
Version Comparison
        │
        ▼
Staleness Detection
```

---

# Markdown Parsing

The parser reads the Markdown document line by line and identifies headings using Markdown syntax (`#`, `##`, `###`, etc.).

Each heading becomes a node in a hierarchical tree representing the document structure.

For every node, the following information is extracted and stored:

- Heading
- Section Content
- Parent Node
- Heading Level
- Logical Identifier
- SHA-256 Content Hash

This hierarchical representation preserves relationships between sections and enables efficient searching, version comparison, and AI-assisted test generation.

---

# Database Design

SQLite was selected because it is lightweight, file-based, and requires no additional configuration, making it suitable for this assignment.

The database stores four primary entities:

## Documents

Stores document metadata including document name and version.

## Nodes

Stores every parsed section together with:

- Heading
- Body
- Parent ID
- Hierarchy Level
- Logical Identifier
- SHA-256 Content Hash

The content hash allows efficient comparison between document versions without comparing entire text blocks.

## Selections

Stores user-defined collections of document nodes that will later be used for AI-based test generation.

## Generations

Stores AI-generated software QA test cases together with the originating selection and source hash for future traceability.

---

# Version Comparison

The system supports multiple versions of the same Markdown document.

Both versions are parsed independently and compared using:

- Logical Identifiers
- SHA-256 Content Hashes

The comparison classifies document changes into three categories:

- Added Sections
- Removed Sections
- Modified Sections

This allows QA engineers to immediately identify which parts of the documentation have changed between releases.

---

# AI Test Generation

Google Gemini is used to automatically generate structured software QA test cases.

For every selected document section, the following information is provided to the model:

- Section Title
- Section Content

The model generates structured JSON containing:

- Test Case Title
- Objective
- Preconditions
- Test Steps
- Expected Result
- Priority

The generated output is stored in the database so that test cases can later be retrieved without regenerating them.

---

# Staleness Detection

Every generated test case is associated with the document section from which it was created.

Whenever a newer version of the documentation is parsed, the stored SHA-256 content hashes are compared with the latest hashes.

If a section has changed, the corresponding generated test cases are considered stale, indicating that they should be reviewed or regenerated before being reused.

This provides traceability between documentation changes and generated QA artifacts.

---

# Assumptions

The implementation makes the following assumptions:

- Markdown documents follow standard Markdown heading syntax.
- Heading hierarchy is reasonably well-formed.
- UTF-8 encoding is used.
- Logical identifiers remain reasonably consistent across document versions.
- Google Gemini returns valid JSON responses.

---

# Decision Log

## 1. What part of the system is most likely to silently produce incorrect results?

The version comparison module is the most likely source of silent errors.

The current implementation compares document sections primarily using logical identifiers and SHA-256 hashes. If a section is renamed while retaining the same meaning, it may be classified as a newly added section rather than a modified one.

A production implementation could improve this using semantic similarity or stable document identifiers.

---

## 2. Where was simplicity chosen over correctness?

SQLite was selected instead of introducing a separate NoSQL database.

This significantly simplified project setup while still meeting the assignment objectives.

Similarly, the generated AI responses are assumed to follow the requested JSON format without implementing advanced validation or retry mechanisms.

A production system would perform schema validation and retry generation when malformed outputs are returned.

---

## 3. What input was intentionally not handled?

The parser assumes that Markdown documents contain a reasonably valid heading hierarchy.

Extremely malformed Markdown files, such as inconsistent heading levels or unusual formatting, are not explicitly corrected.

Although the parser continues processing these files, the resulting hierarchy may not perfectly reflect the author's intended structure.

---

# Testing

Unit tests were implemented using Pytest.

The current test suite verifies:

- Markdown parsing
- Parent-child hierarchy creation
- Parser irregular structures
- Version comparison logic

These tests ensure that the core parsing and version comparison functionality behaves as expected.

---

# Future Improvements

Possible future enhancements include:

- PostgreSQL support
- MongoDB or another NoSQL database for generated AI outputs
- JWT Authentication
- Background task processing
- Semantic version matching
- Improved LLM response validation
- PDF document parsing
- Docker containerization
- Automatic regeneration of stale test cases

---

# Conclusion

The CT200 QA System demonstrates an end-to-end backend workflow for AI-assisted software QA automation.

The system successfully parses Markdown documentation into a structured hierarchy, stores it in a relational database, compares document versions, generates structured QA test cases using Google Gemini, and detects stale test cases whenever documentation changes.

Although designed as an internship assignment, the overall architecture is modular and can be extended to support larger documentation sets and more advanced production workflows.