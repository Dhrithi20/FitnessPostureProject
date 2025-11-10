from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

profile_bp = Blueprint("profile_bp", __name__)

@profile_bp.route("", methods=["GET"])
@jwt_required()
def get_profile():
    user_email = get_jwt_identity()
    return jsonify({
        "message": f"Welcome back, {user_email}! 🎯",
        "status": "JWT token is valid."
    })
