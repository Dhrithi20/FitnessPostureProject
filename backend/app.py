from flask import Flask
from flask_cors import CORS
from flask_jwt_extended import JWTManager
import os

# Create Flask app
app = Flask(__name__)
CORS(app)

# ✅ JWT Setup
app.config["JWT_SECRET_KEY"] = os.environ.get("JWT_SECRET_KEY", "super-secret-key")
jwt = JWTManager(app)

# Import and register blueprints *AFTER* app and jwt are initialized
from routes.signup import signup_bp
from routes.login import login_bp
from routes.forgot_password import forgot_bp
from routes.profile import profile_bp
from routes.posture import posture_bp
from routes.diet import diet_bp

app.register_blueprint(signup_bp, url_prefix="/signup")
app.register_blueprint(login_bp, url_prefix="/login")
app.register_blueprint(forgot_bp, url_prefix="/forgot-password")
app.register_blueprint(profile_bp, url_prefix="/profile")
app.register_blueprint(posture_bp, url_prefix="/posture")
app.register_blueprint(diet_bp, url_prefix="/diet")

if __name__ == "__main__":
    print("✅ Flask app starting... JWT Initialized:", "flask-jwt-extended" in app.extensions)
    app.run(debug=True)
