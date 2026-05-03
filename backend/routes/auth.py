from flask import Blueprint, request, jsonify
from models import db, Admin
from werkzeug.security import generate_password_hash, check_password_hash

auth = Blueprint('auth', __name__)

# Signup
@auth.route('/signup', methods=['POST'])
def signup():
    data = request.json
    
    if not all([data.get('full_name'), data.get('email'), data.get('password'), data.get('confirm_password')]):
        return jsonify({'error': 'All fields required'}), 400

    if data['password'] != data['confirm_password']:
        return jsonify({'error': 'Passwords do not match'}), 400

    if len(data['password']) < 8:
        return jsonify({'error': 'Password must be 8 characters'}), 400

    existing = Admin.query.filter_by(email=data['email']).first()
    if existing:
        return jsonify({'error': 'Email already exists'}), 400

    hashed = generate_password_hash(data['password'])

    admin = Admin(
        full_name=data['full_name'],
        email=data['email'],
        password=hashed
    )

    db.session.add(admin)
    db.session.commit()

    return jsonify({'message': 'Signup successful'})


# Login
@auth.route('/login', methods=['POST'])
def login():
    data = request.json

    admin = Admin.query.filter_by(email=data['email']).first()

    if not admin or not check_password_hash(admin.password, data['password']):
        return jsonify({'error': 'Invalid email or password'}), 401

    return jsonify({
        'message': 'Login success',
        'admin_id': admin.id
    })