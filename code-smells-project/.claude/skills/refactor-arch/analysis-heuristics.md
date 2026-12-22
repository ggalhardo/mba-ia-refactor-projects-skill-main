# Reference: Project Analysis Heuristics

## Language Detection
- **Python:** Look for `requirements.txt`, `setup.py`, `pyproject.toml`, `.py` files. Detect framework by imports (`flask`, `fastapi`, `django`).
- **Node.js:** Look for `package.json`, `.js`, `.ts` files. Detect framework by dependencies (`express`, `fastify`, `koa`).

## Framework & Dependencies
- Parse `requirements.txt` or `package.json` to extract libraries (e.g., `flask-cors`, `sqlite3`, `express`).

## Architecture Mapping
- **Monolitical / Procedural:** All logic in single or few files (`app.py`, `models.py`, `AppManager.js`).
- **Partially Structured:** Folders exist (`routes/`, `models/`), but business logic leaks into routes or database queries are raw and embedded in controllers.

## Domain Identification
- Scan route definitions and database tables to identify business domain (e.g., E-commerce, LMS/Checkout, Task Manager).
