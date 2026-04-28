import numpy as np

feature_names = [
    "Response Time",
    "Error Count",
    "Typing Speed",
    "Click Variability",
    "Idle Duration",
    "Correction Count",
    "Task Completion Time"
]

def get_feature_contributions(sequence):
    arr = np.array(sequence)

    avg_values = np.mean(arr, axis=0)

    normalized = avg_values / np.sum(avg_values)

    contributions = {}

    for i in range(len(feature_names)):
        contributions[feature_names[i]] = round(float(normalized[i] * 100), 2)

    return contributions