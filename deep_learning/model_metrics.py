import pandas as pd
import numpy as np
import os
import joblib
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix, classification_report, ConfusionMatrixDisplay
from sklearn.preprocessing import StandardScaler

from tensorflow.keras.models import load_model

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

data_path = os.path.join(base_dir, "data", "behavioral_dataset.csv")
model_path = os.path.join(base_dir, "deep_learning", "saved_model", "neurodrift_model.h5")
scaler_path = os.path.join(base_dir, "deep_learning", "saved_model", "scaler.pkl")

df = pd.read_csv(data_path)

features = [
    "response_time",
    "error_count",
    "typing_speed",
    "click_variability",
    "idle_duration",
    "correction_count",
    "task_completion_time"
]

scaler = joblib.load(scaler_path)
df[features] = scaler.transform(df[features])

SEQUENCE_LENGTH = 10

X = []
y = []

for session_id in df["session_id"].unique():
    session_df = df[df["session_id"] == session_id].reset_index(drop=True)

    for i in range(len(session_df) - SEQUENCE_LENGTH):
        seq_x = session_df.loc[i:i+SEQUENCE_LENGTH-1, features].values
        seq_y = session_df.loc[i+SEQUENCE_LENGTH, "drift_label"]

        X.append(seq_x)
        y.append(seq_y)

X = np.array(X)
y = np.array(y)

_, X_test, _, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = load_model(model_path)

pred_probs = model.predict(X_test)
pred_classes = np.argmax(pred_probs, axis=1)

print(classification_report(y_test, pred_classes))

cm = confusion_matrix(y_test, pred_classes)
disp = ConfusionMatrixDisplay(confusion_matrix=cm)
disp.plot()

plt.title("NeuroDrift-AI Confusion Matrix")
plt.savefig(os.path.join(base_dir, "assets", "confusion_matrix.png"))
plt.show()