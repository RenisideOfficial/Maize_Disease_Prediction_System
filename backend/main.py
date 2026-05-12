from flask import Flask
from flask_cors import CORS
from config.config import Config
from app.schemas import db, bcrypt
import os

# Import models to register them with SQLAlchemy
from app.schemas import user
from app.schemas import prediction

# Import blueprints
from app.routes.auth_routes import auth_bp
from app.routes.prediction_routes import prediction_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # Enable CORS
    CORS(app)
    
    # Initialize extensions
    db.init_app(app)
    bcrypt.init_app(app)
    
    # Create upload folder if not exists
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    
    # Register blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(prediction_bp)
    
    # Create database tables
    with app.app_context():
        db.create_all()
        print("✅ Database tables created")
        print("🚀 Server running on http://localhost:5000")
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=5000)