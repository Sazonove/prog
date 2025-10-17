# app/routes/progress.py
from flask import Blueprint, request, jsonify, current_app

progress_bp = Blueprint('progress', __name__)

@progress_bp.route('/progress/<email>', methods=['GET'])
def get_user_progress(email):
    db = current_app.config['db']
    users_collection = db.users

    user = users_collection.find_one({'email': email})
    if not user:
        return jsonify({'error': 'User not found'}), 404

    return jsonify(user.get('lesson_progress', {})), 200

@progress_bp.route('/progress/<email>', methods=['PATCH'])
def update_lesson_progress(email):
    db = current_app.config['db']
    users_collection = db.users

    data = request.get_json()
    lesson_id_raw = data.get('lesson_id')
    if lesson_id_raw is None or str(lesson_id_raw).lower() == 'none':
        return jsonify({'error': 'Invalid lesson_id'}), 400

    lesson_id = str(lesson_id_raw)

    status = data.get('status')  # "completed", "in_progress", "not_started"

    if not lesson_id or not status:
        return jsonify({'error': 'lesson_id and status are required'}), 400

    update_result = users_collection.update_one(
        {'email': email},
        {'$set': {f'lesson_progress.{lesson_id}': status}}
    )

    if update_result.matched_count == 0:
        return jsonify({'error': 'User not found'}), 404

    return jsonify({'message': 'Lesson progress updated'}), 200


