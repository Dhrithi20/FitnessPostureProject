# backend/routes/login.py
from flask import Blueprint, request, jsonify
import sqlite3
from flask_jwt_extended import create_access_token
from extensions import bcrypt

login_bp = Blueprint('login', __name__)

@login_bp.route('', methods=['POST'])
def login_user():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')

    conn = sqlite3.connect('users.db')

    cursor = conn.cursor()
    cursor.execute("SELECT name, email, password FROM users WHERE email=?", (email,))
    user = cursor.fetchone()
    conn.close()

    if not user:
        return jsonify({"error": "Invalid email!"}), 401

    name, email, hashed_pw = user

    if not bcrypt.check_password_hash(hashed_pw, password):
        return jsonify({"error": "Incorrect password!"}), 401

    access_token = create_access_token(identity=email)
    return jsonify({
        "message": "Login successful!",
        "token": access_token,
        "user": {"name": name, "email": email}
    }), 200
