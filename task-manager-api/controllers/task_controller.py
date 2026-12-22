from flask import request, jsonify
from database import db
from models.task import Task
from models.user import User
from models.category import Category
from datetime import datetime

class TaskController:
    @staticmethod
    def get_tasks():
        try:
            tasks = Task.query.all()
            result = []
            for t in tasks:
                task_data = t.to_dict()
                
                # Business logic for overdue
                if t.due_date:
                    if t.due_date < datetime.utcnow() and t.status not in ['done', 'cancelled']:
                        task_data['overdue'] = True
                    else:
                        task_data['overdue'] = False
                else:
                    task_data['overdue'] = False

                if t.user_id:
                    user = User.query.get(t.user_id)
                    task_data['user_name'] = user.name if user else None
                else:
                    task_data['user_name'] = None

                if t.category_id:
                    cat = Category.query.get(t.category_id)
                    task_data['category_name'] = cat.name if cat else None
                else:
                    task_data['category_name'] = None

                result.append(task_data)

            return jsonify(result), 200
        except Exception as e:
            return jsonify({'error': str(e)}), 500

    @staticmethod
    def get_task(task_id):
        try:
            task = Task.query.get(task_id)
            if not task:
                return jsonify({'error': 'Task não encontrada'}), 404

            data = task.to_dict()
            if task.due_date:
                if task.due_date < datetime.utcnow() and task.status not in ['done', 'cancelled']:
                    data['overdue'] = True
                else:
                    data['overdue'] = False
            else:
                data['overdue'] = False

            return jsonify(data), 200
        except Exception as e:
            return jsonify({'error': str(e)}), 500

    @staticmethod
    def create_task():
        try:
            data = request.get_json()
            if not data or not data.get('title'):
                return jsonify({'error': 'Título é obrigatório'}), 400

            title = data.get('title')
            if len(title) < 3 or len(title) > 200:
                return jsonify({'error': 'Título deve ter entre 3 e 200 caracteres'}), 400

            status = data.get('status', 'pending')
            if status not in ['pending', 'in_progress', 'done', 'cancelled']:
                return jsonify({'error': 'Status inválido'}), 400

            priority = data.get('priority', 3)
            if not (1 <= priority <= 5):
                return jsonify({'error': 'Prioridade deve ser entre 1 e 5'}), 400

            task = Task(
                title=title,
                description=data.get('description', ''),
                status=status,
                priority=priority,
                user_id=data.get('user_id'),
                category_id=data.get('category_id')
            )

            due_date = data.get('due_date')
            if due_date:
                try:
                    task.due_date = datetime.strptime(due_date, '%Y-%m-%d')
                except ValueError:
                    return jsonify({'error': 'Formato de data inválido. Use YYYY-MM-DD'}), 400

            tags = data.get('tags')
            if tags:
                task.tags = ','.join(tags) if isinstance(tags, list) else tags

            db.session.add(task)
            db.session.commit()
            return jsonify(task.to_dict()), 201
        except Exception as e:
            db.session.rollback()
            return jsonify({'error': str(e)}), 500
