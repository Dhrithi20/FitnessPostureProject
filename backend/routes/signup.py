# backend/routes/signup.py
from flask import Blueprint, request, jsonify
import sqlite3, uuid
from extensions import bcrypt  # ✅ use shared bcrypt instance

signup_bp = Blueprint('signup', __name__)

@signup_bp.route('', methods=['POST'])
def signup_user():
    data = request.get_json()
    name = data.get('name')
    email = data.get('email')
    password = data.get('password')

    if not all([name, email, password]):
        return jsonify({"error": "All fields are required!"}), 400

    conn = sqlite3.connect('users.db')

    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE email=?", (email,))
    if cursor.fetchone():
        conn.close()
        return jsonify({"error": "Email already registered!"}), 400

    hashed_pw = bcrypt.generate_password_hash(password).decode('utf-8')
    user_id = str(uuid.uuid4())
    cursor.execute(
        "INSERT INTO users (id, name, email, password, verified) VALUES (?, ?, ?, ?, 0)",
        (user_id, name, email, hashed_pw)
    )
    conn.commit()
    conn.close()

    return jsonify({"message": "User registered successfully with secure password hashing!"}), 201
