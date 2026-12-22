# Reference: Refactoring Playbook

1. **Extract Configuration:** Move hardcoded secrets and environment variables to `config/settings.py` or `.env`.
2. **Eliminate SQL Injection:** Replace string concatenation in queries with parameterized queries (`cursor.execute("SELECT * FROM x WHERE id = ?", (id,))`).
3. **Deconstruct God Classes:** Split monolithic files (`models.py`, `AppManager.js`) into dedicated `models/`, `controllers/`, and `routes/` modules.
4. **Isolate Business Logic:** Move validation and business computation from route handlers into controller functions or service classes.
5. **Optimize Queries (Fix N+1):** Replace nested loops with JOIN queries or batch data fetching.
6. **Centralize Error Handling:** Implement error handling middleware or decorator to catch unhandled exceptions globally.
7. **Modernize Deprecated APIs:** Upgrade synchronous or obsolete API constructs to modern async/await or standard framework patterns.
8. **Composition Root / Entry Point:** Clean up `app.py` or `app.js` to act solely as a composition root that initializes config, database, and routes.
