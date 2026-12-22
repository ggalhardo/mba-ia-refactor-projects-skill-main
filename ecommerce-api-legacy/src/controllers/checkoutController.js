const {
    UserModel,
    CourseModel,
    EnrollmentModel,
    PaymentModel,
    AuditModel
} = require('../models/entities');
const { badCrypto, logAndCache } = require('../utils');
const config = require('../config/settings');

const CheckoutController = {
    checkout: async (req, res, next) => {
        try {
            const { usr, eml, pwd, c_id, card } = req.body;
            if (!usr || !eml || !c_id || !card) {
                return res.status(400).send("Bad Request");
            }

            const course = await CourseModel.findActiveById(c_id);
            if (!course) {
                return res.status(404).send("Curso não encontrado");
            }

            let user = await UserModel.findByEmail(eml);
            let userId;
            if (!user) {
                const hash = badCrypto(pwd || "123456");
                userId = await UserModel.create(usr, eml, hash);
            } else {
                userId = user.id;
            }

            const status = card.startsWith("4") ? "PAID" : "DENIED";
            if (status === "DENIED") {
                return res.status(400).send("Pagamento recusado");
            }

            const enrId = await EnrollmentModel.create(userId, c_id);
            await PaymentModel.create(enrId, course.price, status);
            await AuditModel.log(`Checkout curso ${c_id} por ${userId}`);

            logAndCache(`last_checkout_${userId}`, course.title);
            return res.status(200).json({ msg: "Sucesso", enrollment_id: enrId });
        } catch (err) {
            next(err);
        }
    },

    financialReport: async (req, res, next) => {
        try {
            const courses = await CourseModel.findAll();
            const report = [];

            for (const c of courses) {
                const courseData = { course: c.title, revenue: 0, students: [] };
                const enrollments = await EnrollmentModel.findByCourseId(c.id);

                for (const enr of enrollments) {
                    const student = await UserModel.findById(enr.user_id);
                    const payment = await PaymentModel.findByEnrollmentId(enr.id);

                    if (payment && payment.status === 'PAID') {
                        courseData.revenue += payment.amount;
                    }

                    courseData.students.push({
                        student: student ? student.name : 'Unknown',
                        paid: payment ? payment.amount : 0
                    });
                }
                report.push(courseData);
            }

            return res.status(200).json(report);
        } catch (err) {
            next(err);
        }
    },

    deleteUser: async (req, res, next) => {
        try {
            const { id } = req.params;
            await UserModel.delete(id);
            return res.status(200).send("Usuário deletado com sucesso.");
        } catch (err) {
            next(err);
        }
    }
};

module.exports = CheckoutController;
