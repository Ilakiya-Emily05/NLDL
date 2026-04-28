import pandas as pd
import numpy as np
import os
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

from tensorflow.keras.callbacks import EarlyStopping

from model_architecture import build_neurodrift_model

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data_path = os.path.join(base_dir, "data", "behavioral_dataset.csv")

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

scaler = StandardScaler()
df[features] = scaler.fit_transform(df[features])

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

print("Input shape:", X.shape)
print("Output shape:", y.shape)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = build_neurodrift_model((X.shape[1], X.shape[2]))

early_stop = EarlyStopping(
    monitor='val_loss',
    patience=5,
    restore_best_weights=True
)

history = model.fit(
    X_train,
    y_train,
    validation_data=(X_test, y_test),
    epochs=25,
    batch_size=32,
    callbacks=[early_stop]
)


save_model_dir = os.path.join(base_dir, "deep_learning", "saved_model")
os.makedirs(save_model_dir, exist_ok=True)

model.save(os.path.join(save_model_dir, "neurodrift_model.h5"))
joblib.dump(scaler, os.path.join(save_model_dir, "scaler.pkl"))

print("Model training complete and saved!")