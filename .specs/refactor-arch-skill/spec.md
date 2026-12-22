# Specification: Automated Architectural Refactoring Skill (`refactor-arch`)

## Context and Scope
Create an agnostic custom agent skill (`/refactor-arch`) that analyzes a codebase, audits for anti-patterns and SOLID/MVC violations, generates an audit report, asks for human confirmation, and refactors the project into a clean MVC architecture, validating runtime functionality.

## Requirements & IDs
- **ORD-01 (Manual Analysis):** Manually analyze the 3 target projects (`code-smells-project`, `ecommerce-api-legacy`, `task-manager-api`), documenting at least 5 findings each (including CRITICAL/HIGH, MEDIUM, LOW) in `README.md`.
- **ORD-02 (Skill Structure):** Create the skill with `SKILL.md` and reference markdown files covering project analysis, anti-patterns catalog (min. 8 items including deprecated APIs), audit report template, architecture guidelines (MVC), and refactoring playbook (min. 8 patterns with before/after).
- **ORD-03 (Phase 1 - Analysis):** Detect stack (language, framework, dependencies, domain, architecture) and print summary.
- **ORD-04 (Phase 2 - Audit):** Cross code against anti-patterns, classify by severity, output exact file/line, generate report, pause and ask for confirmation.
- **ORD-05 (Phase 3 - Refactoring & Validation):** Restructure project to MVC, extract config, centralize error handling, ensure application boots and endpoints respond correctly.
- **ORD-06 (Execution & Reports):** Run skill on all 3 projects, save reports to `reports/audit-project-{1,2,3}.md`, commit refactored code.

## Invariants
- Do not delete, skip, or weaken existing tests/code behavior.
- Prompt for confirmation in Phase 2 before modifying code.
- Support Python/Flask and Node.js/Express projectsagnostically.

## Out of Scope
- Modifying infrastructure, deployment files, or CI/CD pipelines (`.github/workflows`, `deploy/`, etc.).
