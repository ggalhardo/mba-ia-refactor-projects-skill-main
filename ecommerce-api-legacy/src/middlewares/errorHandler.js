function errorHandler(err, req, res, next) {
    console.error("Centralized Error Handler:", err);
    res.status(500).json({
        error: "Internal Server Error",
        details: err.message || "Unexpected error occurred"
    });
}

module.exports = errorHandler;
