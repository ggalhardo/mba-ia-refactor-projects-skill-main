require('dotenv').config();

module.exports = {
    port: process.env.PORT || 3000,
    paymentGatewayKey: process.env.PAYMENT_GATEWAY_KEY || "live_sk_99a8b7c6d5e4f3a2b1",
    dbPath: process.env.DB_PATH || ":memory:"
};
