from flask import Blueprint, jsonify, request
import sqlite3
import secrets

verify_bp = Blueprint("verify_bp", __name__)

@verify_bp.route("/generate", methods=["POST"])
def generate_verification():
    data = request.get_json()
    email = data.get("email")

    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE email=?", (email,))
    user = cursor.fetchone()

    if not user:
        conn.close()
        return jsonify({"error": "User not found!"}), 404

    token = secrets.token_hex(16)
    cursor.execute("UPDATE users SET reset_token=? WHERE email=?", (token, email))
    conn.commit()
    conn.close()

    verify_link = f"http://127.0.0.1:5000/verify/{token}"
    return jsonify({
        "message": "Verification link generated!",
        "verify_link": verify_link
    })

@verify_bp.route("/<token>", methods=["GET"])
def verify_email(token):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE reset_token=?", (token,))
    user = cursor.fetchone()

    if not user:
        conn.close()
        return jsonify({"error": "Invalid or expired token!"}), 400

    cursor.execute("UPDATE users SET verified=1, reset_token=NULL WHERE reset_token=?", (token,))
    conn.commit()
    conn.close()

    return jsonify({"message": "Email verified successfully!"})
