# app/routes/auth.py
from flask import Blueprint, request, jsonify, current_app
from werkzeug.security import generate_password_hash
from pymongo.errors import DuplicateKeyError
from werkzeug.security import check_password_hash
from datetime import datetime

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['POST'])
def register():
    db = current_app.config['db']
    users_collection = db.users

    data = request.get_json()
    if not data:
        return jsonify({'error': 'Invalid JSON'}), 400

    email = data.get('email')
    password = data.get('password')
    username = data.get('username')

    if not email or not password or not username:
        return jsonify({'error': 'Email, username and password are required'}), 400

    if users_collection.find_one({'email': email}):
        return jsonify({'error': 'User with this email already exists'}), 409

    hashed_password = generate_password_hash(password)

    DEFAULT_AVATAR = '/default_avatar.jpg'

    user = {
        'email': email,
        'username': username,
        'password': hashed_password,
        'avatar': DEFAULT_AVATAR,
        'joined': datetime.utcnow().isoformat()
    }

    try:
        users_collection.insert_one(user)
    except DuplicateKeyError:
        return jsonify({'error': 'User with this email already exists'}), 409

    return jsonify({'message': 'User registered successfully',
                    'user_id': str(user['_id']),
                    'user': {
                        'username': user.get('username'),
                        'email': user.get('email'),
                        'avatar': user.get('avatar', ''),
                        'joined': user.get('joined', '')
                    }
                    }), 201

@auth_bp.route('/login', methods=['POST'])
def login():
    db = current_app.config['db']
    users_collection = db.users

    data = request.json
    email = data.get('email')
    password = data.get('password')

    if not email or not password:
        return jsonify({'error': 'Email and password are required'}), 400

    user = users_collection.find_one({'email': email})
    if not user:
        return jsonify({'error': 'Invalid email or password'}), 401

    if not check_password_hash(user['password'], password):
        return jsonify({'error': 'Invalid email or password'}), 401

    return jsonify({'message': 'Login successful', 
                    'user_id': str(user['_id']),
                    'user': {
                        'username': user.get('username'),
                        'email': user.get('email'),
                        'avatar': user.get('avatar', ''),
                        'joined': user.get('joined', '')
                    }
                    }), 200

@auth_bp.route('/users/<email>', methods=['PUT'])
def update_user(email):
    db = current_app.config['db']
    users_collection = db.users

    data = request.get_json()
    if not data:
        return jsonify({'error': 'Invalid JSON'}), 400

    update_fields = {}
    if 'username' in data:
        update_fields['username'] = data['username']
    if 'avatar' in data:
        update_fields['avatar'] = data['avatar']

    if not update_fields:
        return jsonify({'error': 'No valid fields to update'}), 400

    result = users_collection.update_one({'email': email}, {'$set': update_fields})

    if result.matched_count == 0:
        return jsonify({'error': 'User not found'}), 404

    updated_user = users_collection.find_one({'email': email})
    return jsonify({
        'message': 'User updated successfully',
        'user': {
            'username': updated_user.get('username'),
            'email': updated_user.get('email'),
            'avatar': updated_user.get('avatar', ''),
            'joined': updated_user.get('joined', '')
        }
    }), 200
