# Reference: Refactoring Playbook (Before / After Examples)

This playbook provides concrete before/after transformation patterns for each anti-pattern.

---

### 1. Extract Configuration (Hardcoded Secrets)
**Before:**
```python
app.config["SECRET_KEY"] = "minha-chave-super-secreta-123"
```
**After (`config/settings.py`):**
```python
import os
class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "default-secure-key")
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URI", "sqlite:///app.db")
```

---

### 2. Eliminate SQL Injection
**Before:**
```python
cursor.execute("SELECT * FROM produtos WHERE id = " + str(id))
```
**After:**
```python
cursor.execute("SELECT * FROM produtos WHERE id = ?", (id,))
```

---

### 3. Deconstruct God Classes / Monoliths
**Before:**
- All logic in `models.py` (350+ lines) or `AppManager.js`.
**After:**
- Split into `models/`, `controllers/`, `routes/`, and `config/`.

---

### 4. Isolate Business Logic in Controllers / Services
**Before:**
- Heavy business validation and calculations directly inside route handlers.
**After:**
- Route delegates request parsing to Controller, which executes business logic and returns response.

---

### 5. Optimize Queries (Fix N+1)
**Before:**
```javascript
courses.forEach(c => {
    db.all("SELECT * FROM enrollments WHERE course_id = ?", [c.id], ...)
})
```
**After:**
```sql
SELECT c.title, p.amount, u.name 
FROM courses c 
JOIN enrollments e ON e.course_id = c.id 
JOIN payments p ON p.enrollment_id = e.id 
JOIN users u ON u.id = e.user_id;
```

---

### 6. Centralize Error Handling
**Before:**
```python
try:
    ...
except Exception as e:
    return jsonify({"erro": str(e)}), 500
```
**After (`middlewares/error_handler.py`):**
```python
@app.errorhandler(Exception)
def handle_exception(e):
    return jsonify({"erro": "Erro interno do servidor", "detalhes": str(e)}), 500
```

---

### 7. Modernize Deprecated APIs / Callbacks
**Before:**
- Nested synchronous callbacks (`db.all(..., () => { db.get(..., () => { ... }) })`) in Node.js.
**After:**
- Use `async/await` with `util.promisify` or native promises.

---

### 8. Composition Root / Clean Entry Point
**Before:**
- `app.py` or `app.js` containing inline DB initialization, route setups, and hardcoded routes.
**After:**
- Entry point only loads config, initializes database, registers blueprints/routes, and boots server.
