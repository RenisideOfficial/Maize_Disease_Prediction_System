import os

class Config:
    SECRET_KEY = 'IjyLcO/KrCP22EknbzSxJwWa9OUbeaV4KAKlTY3qkL8='
    JWT_SECRET_KEY = 'GklxkkJMqrMHfl7ys2Z3Tp56WaFtF7LjXaNqXguXCNw='
    
    # Database - using MySQL with default credentials
    SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:1234@localhost/maize_disease_db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Upload settings
    UPLOAD_FOLDER = 'uploads'
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024
    
    # Allowed extensions
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'webp'}
    
    # Model paths
    MODEL_PATH = 'models/maize_disease_model.h5'
    CLASS_INDICES_PATH = 'models/class_indices.txt'
    
JWT_SECRET_KEY = Config.JWT_SECRET_KEY