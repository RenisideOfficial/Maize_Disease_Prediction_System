from flask_sqlalchemy import SQLAlchemy
from app.schemas import db

def init_db(app):
    """Initialize database with app"""
    db.init_app(app)
    
    with app.app_context():
        db.create_all()
        print("✅ Database tables created")