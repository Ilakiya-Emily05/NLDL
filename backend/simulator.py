import numpy as np
import random

np.random.seed(42)
random.seed(42)

def generate_live_session(total_windows=30):
    session_data = []

    drift_start = random.randint(10, 18)

    for window in range(total_windows):

        if window < drift_start:
            response_time = np.random.normal(1.2, 0.15)
            error_count = np.random.randint(0, 2)
            typing_speed = np.random.normal(68, 5)
            click_variability = np.random.normal(0.20, 0.04)
            idle_duration = np.random.normal(0.8, 0.2)
            correction_count = np.random.randint(0, 2)
            task_completion_time = np.random.normal(5.5, 0.5)

        elif drift_start <= window < drift_start + 8:
            response_time = np.random.normal(1.8, 0.2)
            error_count = np.random.randint(1, 4)
            typing_speed = np.random.normal(56, 6)
            click_variability = np.random.normal(0.35, 0.05)
            idle_duration = np.random.normal(1.5, 0.3)
            correction_count = np.random.randint(1, 4)
            task_completion_time = np.random.normal(7.0, 0.7)

        else:
            response_time = np.random.normal(2.5, 0.25)
            error_count = np.random.randint(3, 7)
            typing_speed = np.random.normal(42, 7)
            click_variability = np.random.normal(0.55, 0.08)
            idle_duration = np.random.normal(2.4, 0.4)
            correction_count = np.random.randint(3, 6)
            task_completion_time = np.random.normal(9.0, 1.0)

        row = [
            round(response_time, 3),
            error_count,
            round(typing_speed, 3),
            round(click_variability, 3),
            round(idle_duration, 3),
            correction_count,
            round(task_completion_time, 3)
        ]

        session_data.append(row)

    return session_data