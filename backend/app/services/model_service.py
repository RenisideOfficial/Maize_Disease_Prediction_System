import tensorflow as tf
import numpy as np
from tensorflow.keras.preprocessing import image
import os

class ModelService:
    _instance = None
    _model = None
    _class_indices = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(ModelService, cls).__new__(cls)
            cls._instance._load_model()
        return cls._instance
    
    def _load_model(self):
        """Load the trained model and class indices"""
        model_path = 'model/maize_disease_model.h5'
        class_path = 'model/class_indices.txt'
        
        if not os.path.exists(model_path):
            raise FileNotFoundError(f"Model not found at {model_path}")
        
        self._model = tf.keras.models.load_model(model_path)
        
        # Load class indices
        self._class_indices = {}
        if os.path.exists(class_path):
            with open(class_path, 'r') as f:
                for line in f:
                    class_name, idx = line.strip().split(',')
                    self._class_indices[int(idx)] = class_name
        
        print(f"✅ Model loaded. Classes: {self._class_indices}")
    
    def predict(self, image_path):
        """Predict disease from image path"""
        # Load and preprocess image
        img = image.load_img(image_path, target_size=(224, 224))
        img_array = image.img_to_array(img)
        img_array = np.expand_dims(img_array, axis=0) / 255.0
        
        # Predict
        predictions = self._model.predict(img_array)
        class_idx = np.argmax(predictions[0])
        confidence = float(predictions[0][class_idx])
        
        # Get disease name
        disease_name = self._class_indices.get(class_idx, f"Class_{class_idx}")
        
        # Map to standard names (adjust based on your class mapping)
        disease_mapping = {
            'Blight': 'Northern Leaf Blight',
            'Common_Rust': 'Common Rust',
            'Gray_Leaf_Spot': 'Gray Leaf Spot',
            'Healthy': 'Healthy'
        }
        
        display_name = disease_mapping.get(disease_name, disease_name)
        
        return display_name, confidence