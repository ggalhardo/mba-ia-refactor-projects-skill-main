# Reference: Anti-Patterns Catalog

1. **[CRITICAL] SQL Injection & Raw Queries in Models/Controllers**
   - *Detection:* String concatenation in SQL queries (`cursor.execute("SELECT * FROM x WHERE id = " + str(id))`).
2. **[CRITICAL] Hardcoded Credentials / Secrets**
   - *Detection:* Hardcoded `SECRET_KEY`, API keys, or passwords in source code.
3. **[CRITICAL] God Class / God Method**
   - *Detection:* Massive files (`models.py`, `AppManager.js`) handling database, business logic, routing, and validation simultaneously (>300 lines).
4. **[HIGH] Business Logic in Controllers / Routes**
   - *Detection:* Direct database queries or complex calculations inside route handlers.
5. **[HIGH] N+1 Query Problem / Inefficient Loops**
   - *Detection:* Nested loops querying database per item (e.g., in financial reports).
6. **[MEDIUM] Lack of Centralized Error Handling**
   - *Detection:* Inline `try/except` returning raw error strings across all routes instead of an error handling middleware.
7. **[MEDIUM] Deprecated APIs / Obsolete Patterns**
   - *Detection:* Use of deprecated methods, synchronous callbacks in Node.js without async/await, or outdated framework constructs.
8. **[LOW] Magic Numbers & Hardcoded Strings**
   - *Detection:* Unnamed numeric constants or magic strings scattered in validation logic.
