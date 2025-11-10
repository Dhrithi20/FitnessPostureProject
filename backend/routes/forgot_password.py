from flask import Blueprint, request, jsonify
import sqlite3, secrets

forgot_bp = Blueprint("forgot_bp", __name__)

@forgot_bp.route("/", methods=["POST"])
def forgot_password():
    data = request.get_json()
    email = data.get("email")

    if not email:
        return jsonify({"error": "Email is required!"}), 400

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

    reset_link = f"http://127.0.0.1:5000/reset-password/{token}"
    return jsonify({
        "message": "Password reset link generated!",
        "reset_link": reset_link
    })
