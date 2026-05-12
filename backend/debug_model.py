import tensorflow as tf
import numpy as np
from tensorflow.keras.preprocessing import image
import os

print("="*60)
print("MODEL DEBUGGING")
print("="*60)

# Load model
model_path = 'model/maize_disease_model.h5'
print(f"\n1. Loading model from: {model_path}")
print(f"   File size: {os.path.getsize(model_path) / (1024*1024):.2f} MB")

model = tf.keras.models.load_model(model_path)
print("   ✅ Model loaded")

# Load class indices
class_indices = {}
with open('model/class_indices.txt', 'r') as f:
    for line in f:
        parts = line.strip().split(',')
        if len(parts) == 2:
            class_indices[int(parts[1])] = parts[0]

print(f"\n2. Class mapping: {class_indices}")

# Test with a synthetic image (random noise)
print("\n3. Testing with random noise image...")
random_img = np.random.rand(1, 224, 224, 3).astype(np.float32)
random_pred = model.predict(random_img, verbose=0)[0]
print("   Random image predictions:")
for i, prob in enumerate(random_pred):
    class_name = class_indices.get(i, f"Class_{i}")
    print(f"      {class_name}: {prob*100:.2f}%")

# Test with a blank (black) image
print("\n4. Testing with black image...")
black_img = np.zeros((1, 224, 224, 3), dtype=np.float32)
black_pred = model.predict(black_img, verbose=0)[0]
print("   Black image predictions:")
for i, prob in enumerate(black_pred):
    class_name = class_indices.get(i, f"Class_{i}")
    print(f"      {class_name}: {prob*100:.2f}%")

# If you have a test image
import sys
if len(sys.argv) > 1:
    img_path = sys.argv[1]
    if os.path.exists(img_path):
        print(f"\n5. Testing with real image: {img_path}")
        img = image.load_img(img_path, target_size=(224, 224))
        img_array = image.img_to_array(img)
        img_array = tf.keras.applications.efficientnet.preprocess_input(img_array)
        img_array = np.expand_dims(img_array, axis=0)
        
        predictions = model.predict(img_array, verbose=0)[0]
        
        print("\n   Raw predictions:")
        for i, prob in enumerate(predictions):
            class_name = class_indices.get(i, f"Class_{i}")
            bar = '█' * int(prob * 50)
            print(f"      {class_name:20} {prob*100:5.2f}% {bar}")
        
        predicted_idx = np.argmax(predictions)
        confidence = predictions[predicted_idx]
        print(f"\n   ✅ PREDICTED: {class_indices.get(predicted_idx, 'Unknown')}")
        print(f"   ✅ CONFIDENCE: {confidence*100:.2f}%")
    else:
        print(f"\n⚠️ Image not found: {img_path}")
else:
    print("\n💡 Tip: Run with an image path to test real images")
    print("   python debug_model.py uploads/your_image.jpg")

print("\n" + "="*60)
print("DEBUG COMPLETE")
print("="*60)
