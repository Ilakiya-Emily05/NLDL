def generate_recommendation(state, confidence, elapsed_seconds):
    minutes = elapsed_seconds // 60

    if "Severe" in state:
        return (
            "Severe cognitive drift detected. Immediate 5-minute recovery break recommended."
        )

    if "Mild" in state:
        if minutes >= 15:
            return (
                "Mild drift rising and Pomodoro cycle completed. Take a short focus reset break."
            )
        return (
            "Mild drift detected. Reduce multitasking and continue with a slower focused pace."
        )

    if minutes >= 15:
        return (
            "Focus remains stable. Pomodoro interval complete. A short break can preserve productivity."
        )

    return "Cognitive state stable. Continue current work rhythm."


def drift_score_from_state(state, confidence):
    if "Stable" in state:
        return round(1 - confidence, 3)

    if "Mild" in state:
        return round(0.45 + (confidence * 0.15), 3)

    return round(0.70 + (confidence * 0.30), 3)