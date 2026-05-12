import tensorflow as tf
import numpy as np
from tensorflow.keras.preprocessing import image
import os
import traceback

class ModelService:
    def __init__(self):
        """Initialize the model service and load the model"""
        print("🔧 Initializing ModelService...")
        self._model = None
        self._class_indices = None
        self._load_model()
    
    def _load_model(self):
        """Load the trained model and class indices"""
        try:
            # Get the backend directory (parent of app folder)
            current_dir = os.path.dirname(os.path.abspath(__file__))  # backend/app/services
            app_dir = os.path.dirname(current_dir)  # backend/app
            backend_dir = os.path.dirname(app_dir)  # backend (root)
            
            model_path = os.path.join(backend_dir, 'model', 'maize_disease_model.h5')
            class_path = os.path.join(backend_dir, 'model', 'class_indices.txt')
            
            print(f"📂 Current file: {__file__}")
            print(f"📂 Backend directory: {backend_dir}")
            print(f"📂 Looking for model at: {model_path}")
            print(f"📂 Looking for class indices at: {class_path}")
            
            # Check if files exist
            if not os.path.exists(model_path):
                raise FileNotFoundError(f"Model not found at {model_path}")
            if not os.path.exists(class_path):
                raise FileNotFoundError(f"Class indices not found at {class_path}")
            
            # Load model
            print("🔄 Loading TensorFlow model...")
            self._model = tf.keras.models.load_model(model_path)
            print(f"✅ Model loaded from {model_path}")
            
            # Load class indices
            self._class_indices = {}
            with open(class_path, 'r') as f:
                for line in f:
                    parts = line.strip().split(',')
                    if len(parts) == 2:
                        class_name, idx = parts
                        self._class_indices[int(idx)] = class_name
            
            print(f"✅ Class mapping from file: {self._class_indices}")
            
            # Define display names in correct order based on training class mapping
            # From training: {'Blight': 0, 'Common_Rust': 1, 'Gray_Leaf_Spot': 2, 'Healthy': 3}
            self.display_names = {
                'Blight': 'Northern Leaf Blight',
                'Common_Rust': 'Common Rust',
                'Gray_Leaf_Spot': 'Gray Leaf Spot',
                'Healthy': 'Healthy'
            }
            
        except Exception as e:
            print(f"❌ Failed to load model: {str(e)}")
            traceback.print_exc()
            raise
    
    def predict(self, image_path):
        """Predict disease from image"""
        if self._model is None:
            raise Exception("Model not loaded")
        
        try:
            print(f"🔍 Predicting for image: {image_path}")
            
            # Check if image exists
            if not os.path.exists(image_path):
                raise FileNotFoundError(f"Image not found: {image_path}")
            
            # Load image
            img = image.load_img(image_path, target_size=(224, 224))
            img_array = image.img_to_array(img)
            
            # Use EfficientNet preprocessing
            img_array = tf.keras.applications.efficientnet.preprocess_input(img_array)
            img_array = np.expand_dims(img_array, axis=0)
            
            # Predict
            predictions = self._model.predict(img_array, verbose=0)[0]
            
            # Debug: Print all prediction probabilities
            print(f"Raw prediction probabilities:")
            for idx, prob in enumerate(predictions):
                class_name = self._class_indices.get(idx, f"Class_{idx}")
                print(f"  Index {idx} ({class_name}): {prob*100:.2f}%")
            
            # Get predicted class
            class_idx = np.argmax(predictions)
            confidence = float(predictions[class_idx])
            
            # Get the class name from the mapping
            disease_name = self._class_indices.get(class_idx, f"Class_{class_idx}")
            
            # Map to display name
            display_name = self.display_names.get(disease_name, disease_name)
            
            print(f"✅ Predicted class index: {class_idx}")
            print(f"✅ Class name from mapping: {disease_name}")
            print(f"✅ Display name: {display_name}")
            print(f"✅ Confidence: {confidence:.2%}")
            
            return display_name, confidence
            
        except Exception as e:
            print(f"❌ Prediction error: {str(e)}")
            traceback.print_exc()
            raise