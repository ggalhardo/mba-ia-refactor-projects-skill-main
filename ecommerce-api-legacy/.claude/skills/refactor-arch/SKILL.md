---
name: refactor-arch
description: Automates architectural analysis, anti-pattern auditing, and refactoring of legacy codebases into clean MVC architecture. Agnostic to technology (Python, Node.js, etc.).
---

# Skill: Automated Architectural Refactoring (`refactor-arch`)

This skill executes 3 sequential phases to audit and refactor legacy codebases into a clean MVC architecture.

## Phase 1 — Project Analysis
- **Reference Guide:** Use `analysis-heuristics.md` to detect language, framework, dependencies, domain, and architecture.
- **Output:** Stack summary, source file count, database/storage mapping, and domain overview.

## Phase 2 — Architecture Audit
- **Reference Guide:** Use `antipatterns-catalog.md` to match code smells and `audit-report-template.md` to format findings.
- **Action:** Crosses code against the anti-patterns catalog, classifies findings by severity (`CRITICAL`, `HIGH`, `MEDIUM`, `LOW`), indicates exact file and line numbers, generates audit report, and **pauses execution requesting explicit human confirmation (`[y/n]`)** before proceeding to Phase 3.

## Phase 3 — Refactoring & Validation
- **Reference Guide:** Use `mvc-guidelines.md` for target directory structure and `refactoring-playbook.md` (with before/after examples) to transform the codebase.
- **Action:** Restructures the project into standard MVC layers (`models/`, `views/` or `routes/`, `controllers/`, `config/`), extracts configuration, centralizes error handling, and validates runtime functionality (boot and endpoint response checks).
