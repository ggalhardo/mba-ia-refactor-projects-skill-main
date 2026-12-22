# Tasks: Automated Architectural Refactoring Skill (`refactor-arch`)

- [ ] **S1: Manual Analysis & README Documentation** (ORD-01)
  - Test/Verify: Check `README.md` for manual analysis of the 3 projects with >= 5 findings each (including CRITICAL/HIGH, MEDIUM, LOW).
  - Command: `git status`

- [ ] **S2: Skill Definition & Knowledge Files** (ORD-02)
  - Test/Verify: Check existence of `.claude/skills/refactor-arch/SKILL.md` and reference markdown files (analysis heuristics, anti-patterns catalog with min 8 items + deprecated APIs, audit report template, MVC guidelines, refactoring playbook with min 8 patterns).
  - Command: `ls .claude/skills/refactor-arch`

- [ ] **S3: Execute Skill on Project 1 (`code-smells-project`)** (ORD-03, ORD-04, ORD-05, ORD-06)
  - Test/Verify: Audit report generated at `reports/audit-project-1.md`, refactored code boots and endpoints respond correctly.
  - Command: `cd code-smells-project && python app.py` (or test script)

- [ ] **S4: Execute Skill on Project 2 (`ecommerce-api-legacy`)** (ORD-03, ORD-04, ORD-05, ORD-06)
  - Test/Verify: Skill copied to `ecommerce-api-legacy/.claude/skills/refactor-arch/`, audit report generated at `reports/audit-project-2.md`, refactored Express app boots and endpoints respond correctly.
  - Command: `cd ecommerce-api-legacy && node src/app.js` (or npm test)

- [ ] **S5: Execute Skill on Project 3 (`task-manager-api`)** (ORD-03, ORD-04, ORD-05, ORD-06)
  - Test/Verify: Skill copied to `task-manager-api/.claude/skills/refactor-arch/`, audit report generated at `reports/audit-project-3.md`, refactored Flask app boots and endpoints respond correctly.
  - Command: `cd task-manager-api && python app.py`

- [ ] **S6: Final Verification & Verification Doc** (Verification)
  - Test/Verify: Create `.specs/refactor-arch-skill/verification.md`, confirm git diff and all validation checklists.
  - Command: `git status`
