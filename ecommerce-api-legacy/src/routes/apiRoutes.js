const express = require('express');
const router = express.Router();
const CheckoutController = require('../controllers/checkoutController');

router.post('/api/checkout', CheckoutController.checkout);
router.get('/api/admin/financial-report', CheckoutController.financialReport);
router.delete('/api/users/:id', CheckoutController.deleteUser);

module.exports = router;
