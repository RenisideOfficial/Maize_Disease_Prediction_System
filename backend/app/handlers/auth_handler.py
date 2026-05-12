from app.schemas.user import User
from app.schemas import db
from datetime import datetime, timedelta
import jwt
from config.config import JWT_SECRET_KEY

class AuthHandler:
    
    @staticmethod
    def register_user(data):
        if User.query.filter_by(username=data['username']).first():
            return {'error': 'Username already exists'}, 400
        
        if User.query.filter_by(email=data['email']).first():
            return {'error': 'Email already exists'}, 400
        
        user = User(
            username=data['username'],
            email=data['email'],
            full_name=data.get('full_name', ''),
            role=data.get('role', 'farmer')
        )
        user.set_password(data['password'])
        
        db.session.add(user)
        db.session.commit()
        
        return {'message': 'User registered successfully', 'user': user.to_dict()}, 201
    
    @staticmethod
    def login_user(data):
        user = User.query.filter_by(username=data['username']).first()
        
        if not user or not user.check_password(data['password']):
            return {'error': 'Invalid username or password'}, 401
        
        if not user.is_active:
            return {'error': 'Account is disabled'}, 403
        
        user.last_login = datetime.utcnow()
        db.session.commit()
        
        token = jwt.encode(
            {
                'user_id': user.id,
                'username': user.username,
                'exp': datetime.utcnow() + timedelta(hours=24)
            },
            JWT_SECRET_KEY,
            algorithm='HS256'
        )
        
        return {
            'message': 'Login successful',
            'token': token,
            'user': user.to_dict()
        }, 200