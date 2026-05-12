import os
import tensorflow as tf

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_PATH = os.path.join(
    BASE_DIR,
    'model',
    'maize_disease_model_final.keras'
)

SAVE_PATH = os.path.join(
    BASE_DIR,
    'model',
    'maize_disease_model.h5'
)

model = tf.keras.models.load_model(MODEL_PATH)

model.save(SAVE_PATH)

print("✅ Conversion complete!")
print(f"Model saved to: {SAVE_PATH}")