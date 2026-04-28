import numpy as np
import os
import joblib
from tensorflow.keras.models import load_model

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

model_path = os.path.join(base_dir, "deep_learning", "saved_model", "neurodrift_model.h5")
scaler_path = os.path.join(base_dir, "deep_learning", "saved_model", "scaler.pkl")

model = load_model(model_path)
scaler = joblib.load(scaler_path)

features = [
    "response_time",
    "error_count",
    "typing_speed",
    "click_variability",
    "idle_duration",
    "correction_count",
    "task_completion_time"
]

def predict_drift(sequence_data):
    """
    sequence_data should be list of 10 rows, each row containing 7 feature values
    """

    sequence_array = np.array(sequence_data)

    scaled_sequence = scaler.transform(sequence_array)

    scaled_sequence = np.expand_dims(scaled_sequence, axis=0)

    prediction = model.predict(scaled_sequence, verbose=0)
    predicted_class = np.argmax(prediction)
    confidence = float(np.max(prediction))

    state_map = {
        0: "Stable Cognitive State",
        1: "Mild Cognitive Drift",
        2: "Severe Cognitive Drift"
    }

    return state_map[predicted_class], confidence, prediction[0]