const express = require('express');
const config = require('./config/settings');
const { initDb } = require('./models/database');
const apiRoutes = require('./routes/apiRoutes');
const errorHandler = require('./middlewares/errorHandler');

const app = express();
app.use(express.json());

// Routes
app.use(apiRoutes);

// Health Check
app.get('/health', (req, res) => {
    res.json({ status: 'ok', timestamp: new Date().toISOString() });
});

// Centralized Error Handling
app.use(errorHandler);

initDb().then(() => {
    app.listen(config.port, () => {
        console.log(`Frankenstein LMS API (Refactored MVC) rodando na porta ${config.port}...`);
    });
}).catch(err => {
    console.error("Erro ao inicializar o banco de dados:", err);
});

module.exports = app;
