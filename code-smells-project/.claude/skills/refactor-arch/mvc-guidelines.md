# Reference: MVC Architecture Guidelines

## Target Architecture (MVC)
1. **Models (`models/`):** Encapsulate data persistence, ORM definitions or raw database queries, entity schemas, and data validation rules. No HTTP or routing logic.
2. **Views / Routes (`routes/` or `views/`):** Define API endpoints and HTTP routes, parse request parameters/body, invoke controllers, and return JSON responses. No direct SQL or heavy business logic.
3. **Controllers (`controllers/`):** Contain the core business logic, orchestrate use cases, validate business rules, and interact with Models.
4. **Config (`config/`):** Centralize environment variables, connection strings, and application configuration (no hardcoded secrets).
5. **Middlewares (`middlewares/`):** Centralized error handling, authentication, and logging.
