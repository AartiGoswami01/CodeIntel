# CodeIntel

An AI-powered codebase intelligence platform under development, designed to help developers understand, analyze, and navigate software repositories efficiently.

## Overview

CodeIntel aims to simplify the process of understanding unfamiliar codebases through automated repository scanning, source code analysis, and intelligent developer assistance.

## Current Features

- Recursive repository scanning
- Multi-language file extension filtering
- Source code extraction
- Configurable directory exclusions
- Basic sensitive-file filtering
- File-size limitations
- Exception handling
- Modular Python architecture
- JSON-based persistent storage
- Automated test suite using Pytest

## Technology Stack

- Python
- JSON
- Pytest
- Git and GitHub

## Project Structure

```
CodeIntel/
├── main.py
├── scanner.py
├── config.py
├── storage.py
├── test_scanner.py
├── .gitignore
└── README.md
```

## Getting Started

Clone the repository:

```bash
git clone https://github.com/AartiGoswami01/CodeIntel.git
cd CodeIntel
```

Install the testing dependency:

```bash
python -m pip install pytest
```

Run the repository scanner:

```bash
python main.py
```

Run automated tests:

```bash
python -m pytest -v test_scanner.py
```

## Development Roadmap

- [x] Repository scanning engine
- [x] Structured data extraction
- [x] JSON storage
- [x] Basic scanner optimization
- [x] Initial automated test suite
- [ ] Abstract Syntax Tree (AST) analysis
- [ ] Dependency graph generation
- [ ] FastAPI backend
- [ ] Semantic code search
- [ ] Retrieval-Augmented Generation (RAG)
- [ ] AI-powered repository assistant
- [ ] Interactive frontend
- [ ] Deployment

## Current Limitations

CodeIntel is currently an early-stage prototype. Filename-based filtering does not guarantee detection of sensitive information. Generated repository data should remain local.

## Author

Aarti Goswami

IIT (BHU) Varanasi

## Project Status

Actively under development.
