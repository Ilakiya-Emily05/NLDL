import pandas as pd
import numpy as np
import os
import random

np.random.seed(42)
random.seed(42)

NUM_SESSIONS = 200
WINDOWS_PER_SESSION = 60

data = []

for session in range(NUM_SESSIONS):

    drift_start = random.randint(20, 35)

    for window in range(WINDOWS_PER_SESSION):

        if window < drift_start:
            drift_label = 0
            response_time = np.random.normal(1.2, 0.15)
            error_count = np.random.randint(0, 2)
            typing_speed = np.random.normal(68, 5)
            click_variability = np.random.normal(0.20, 0.04)
            idle_duration = np.random.normal(0.8, 0.2)
            correction_count = np.random.randint(0, 2)
            task_completion_time = np.random.normal(5.5, 0.5)

        elif drift_start <= window < drift_start + 15:
            drift_label = 1
            response_time = np.random.normal(1.8, 0.2)
            error_count = np.random.randint(1, 4)
            typing_speed = np.random.normal(56, 6)
            click_variability = np.random.normal(0.35, 0.05)
            idle_duration = np.random.normal(1.5, 0.3)
            correction_count = np.random.randint(1, 4)
            task_completion_time = np.random.normal(7.0, 0.7)

        else:
            drift_label = 2
            response_time = np.random.normal(2.5, 0.25)
            error_count = np.random.randint(3, 7)
            typing_speed = np.random.normal(42, 7)
            click_variability = np.random.normal(0.55, 0.08)
            idle_duration = np.random.normal(2.4, 0.4)
            correction_count = np.random.randint(3, 6)
            task_completion_time = np.random.normal(9.0, 1.0)

        data.append([
            session,
            window,
            round(response_time, 3),
            error_count,
            round(typing_speed, 3),
            round(click_variability, 3),
            round(idle_duration, 3),
            correction_count,
            round(task_completion_time, 3),
            drift_label
        ])

columns = [
    "session_id",
    "window_no",
    "response_time",
    "error_count",
    "typing_speed",
    "click_variability",
    "idle_duration",
    "correction_count",
    "task_completion_time",
    "drift_label"
]

df = pd.DataFrame(data, columns=columns)

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
save_path = os.path.join(base_dir, "data", "behavioral_dataset.csv")

df.to_csv(save_path, index=False)

print("Dataset generated successfully!")
print(df.head())
print(f"Total rows: {len(df)}")
print(f"Saved at: {save_path}")