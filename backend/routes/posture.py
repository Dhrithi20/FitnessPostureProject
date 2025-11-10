from flask import Blueprint, request, jsonify
import os

posture_bp = Blueprint("posture", __name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@posture_bp.route("/upload-posture", methods=["POST"])
def upload_posture():
    # Ensure file exists in request
    if 'file' not in request.files:
        return jsonify({"error": "No file part in request"}), 400

    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No file selected"}), 400

    # Save the file
    file_path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(file_path)

    # Simulated posture analysis logic
    return jsonify({
        "message": "Posture analyzed successfully!",
        "file_saved": file.filename,
        "recommendation": "Keep your spine straight and shoulders relaxed."
    }), 200
