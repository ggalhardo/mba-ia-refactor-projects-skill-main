const { db } = require('./database');

const UserModel = {
    findByEmail: (email) => {
        return new Promise((resolve, reject) => {
            db.get("SELECT * FROM users WHERE email = ?", [email], (err, row) => {
                if (err) return reject(err);
                resolve(row);
            });
        });
    },
    findById: (id) => {
        return new Promise((resolve, reject) => {
            db.get("SELECT * FROM users WHERE id = ?", [id], (err, row) => {
                if (err) return reject(err);
                resolve(row);
            });
        });
    },
    create: (name, email, pass) => {
        return new Promise((resolve, reject) => {
            db.run("INSERT INTO users (name, email, pass) VALUES (?, ?, ?)", [name, email, pass], function(err) {
                if (err) return reject(err);
                resolve(this.lastID);
            });
        });
    },
    delete: (id) => {
        return new Promise((resolve, reject) => {
            db.run("DELETE FROM users WHERE id = ?", [id], function(err) {
                if (err) return reject(err);
                resolve(this.changes);
            });
        });
    }
};

const CourseModel = {
    findActiveById: (id) => {
        return new Promise((resolve, reject) => {
            db.get("SELECT * FROM courses WHERE id = ? AND active = 1", [id], (err, row) => {
                if (err) return reject(err);
                resolve(row);
            });
        });
    },
    findAll: () => {
        return new Promise((resolve, reject) => {
            db.all("SELECT * FROM courses", [], (err, rows) => {
                if (err) return reject(err);
                resolve(rows);
            });
        });
    }
};

const EnrollmentModel = {
    create: (userId, courseId) => {
        return new Promise((resolve, reject) => {
            db.run("INSERT INTO enrollments (user_id, course_id) VALUES (?, ?)", [userId, courseId], function(err) {
                if (err) return reject(err);
                resolve(this.lastID);
            });
        });
    },
    findByCourseId: (courseId) => {
        return new Promise((resolve, reject) => {
            db.all("SELECT * FROM enrollments WHERE course_id = ?", [courseId], (err, rows) => {
                if (err) return reject(err);
                resolve(rows);
            });
        });
    }
};

const PaymentModel = {
    create: (enrollmentId, amount, status) => {
        return new Promise((resolve, reject) => {
            db.run("INSERT INTO payments (enrollment_id, amount, status) VALUES (?, ?, ?)", [enrollmentId, amount, status], function(err) {
                if (err) return reject(err);
                resolve(this.lastID);
            });
        });
    },
    findByEnrollmentId: (enrollmentId) => {
        return new Promise((resolve, reject) => {
            db.get("SELECT * FROM payments WHERE enrollment_id = ?", [enrollmentId], (err, row) => {
                if (err) return reject(err);
                resolve(row);
            });
        });
    }
};

const AuditModel = {
    log: (action) => {
        return new Promise((resolve, reject) => {
            db.run("INSERT INTO audit_logs (action, created_at) VALUES (?, datetime('now'))", [action], function(err) {
                if (err) return reject(err);
                resolve(this.lastID);
            });
        });
    }
};

module.exports = {
    UserModel,
    CourseModel,
    EnrollmentModel,
    PaymentModel,
    AuditModel
};
