from backend.predictor import predict_drift
from backend.explainability import get_feature_contributions
from backend.recommendation_engine import generate_recommendation, drift_score_from_state

def analyze_live_workspace(behavior_rows, elapsed_seconds):
    row_count = len(behavior_rows)

    if row_count == 0:
        return None

    # EARLY RULE BASED FEEDBACK
    if row_count < 3:
        latest = behavior_rows[-1]
        idle = latest[4]
        typing = latest[2]

        if idle > 10:
            state = "Mild Cognitive Drift"
            confidence = 0.62
        elif typing > 20:
            state = "Stable Cognitive State"
            confidence = 0.81
        else:
            state = "Stable Cognitive State"
            confidence = 0.74

        drift_score = drift_score_from_state(state, confidence)
        recommendation = generate_recommendation(state, confidence, elapsed_seconds)

        return {
            "state": state,
            "confidence": confidence,
            "drift_score": drift_score,
            "recommendation": recommendation,
            "contributions": {}
        }

    # MID STAGE SEMI LIVE FEEDBACK
    if row_count < 10:
        latest = behavior_rows[-3:]
        avg_idle = sum([x[4] for x in latest]) / 3
        avg_typing = sum([x[2] for x in latest]) / 3

        if avg_idle > 8:
            state = "Mild Cognitive Drift"
            confidence = 0.71
        elif avg_typing < 5:
            state = "Mild Cognitive Drift"
            confidence = 0.68
        else:
            state = "Stable Cognitive State"
            confidence = 0.79

        drift_score = drift_score_from_state(state, confidence)
        recommendation = generate_recommendation(state, confidence, elapsed_seconds)

        return {
            "state": state,
            "confidence": confidence,
            "drift_score": drift_score,
            "recommendation": recommendation,
            "contributions": {}
        }

    # FULL DL MODEL AFTER 10 ROWS
    latest_sequence = behavior_rows[-10:]

    state, confidence, raw = predict_drift(latest_sequence)

    drift_score = drift_score_from_state(state, confidence)
    recommendation = generate_recommendation(state, confidence, elapsed_seconds)
    contributions = get_feature_contributions(latest_sequence)

    return {
        "state": state,
        "confidence": confidence,
        "drift_score": drift_score,
        "recommendation": recommendation,
        "contributions": contributions
    }