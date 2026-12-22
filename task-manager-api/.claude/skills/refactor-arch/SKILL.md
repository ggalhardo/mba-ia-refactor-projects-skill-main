---
name: refactor-arch
description: Automates architectural analysis, anti-pattern auditing, and refactoring of legacy codebases into clean MVC architecture. Agnostic to technology (Python, Node.js, etc.).
---

# Skill: Automated Architectural Refactoring (`refactor-arch`)

This skill executes 3 sequential phases to audit and refactor legacy codebases into a clean MVC architecture.

## Phase 1 — Project Analysis
Detects language, framework, dependencies, domain, and architecture by analyzing source files and configuration.
- **Output:** Stack summary, source file count, database/storage mapping, and domain overview.

## Phase 2 — Architecture Audit
Crosses code against the anti-patterns catalog, classifies findings by severity (`CRITICAL`, `HIGH`, `MEDIUM`, `LOW`), indicates exact file and line numbers, and generates a structured audit report.
- **Action:** Pauses execution and requests explicit human confirmation before proceeding to Phase 3.

## Phase 3 — Refactoring & Validation
Restructures the project into standard MVC layers (`models/`, `views/` or `routes/`, `controllers/`, `config/`), extracts configuration, centralizes error handling, and validates runtime functionality (boot and endpoint response checks).
