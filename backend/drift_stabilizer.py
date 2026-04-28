def stabilize_prediction(raw_state, raw_confidence, history_scores):
    state_map = {
        "Stable Cognitive State": 0.20,
        "Mild Cognitive Drift": 0.45,
        "Moderate Cognitive Drift": 0.68,
        "Severe Cognitive Drift": 0.88
    }

    raw_score = state_map.get(raw_state, 0.50)

    if len(history_scores) == 0:
        smooth_score = raw_score
    else:
        previous = history_scores[-1]
        smooth_score = round((previous * 0.65) + (raw_score * 0.35), 3)

    if smooth_score < 0.30:
        final_state = "Stable Focus Zone"
    elif smooth_score < 0.50:
        final_state = "Mild Attention Drift"
    elif smooth_score < 0.72:
        final_state = "Moderate Cognitive Fatigue"
    else:
        final_state = "High Cognitive Drift"

    smooth_conf = round((raw_confidence * 0.7) + (1 - abs(raw_score - smooth_score)), 3)
    smooth_conf = min(max(smooth_conf, 0.55), 0.98)

    if final_state == "Stable Focus Zone":
        recommendation = "Cognitive rhythm stable. Maintain current work pace."
    elif final_state == "Mild Attention Drift":
        recommendation = "Minor focus fluctuations detected. Reduce unnecessary switching."
    elif final_state == "Moderate Cognitive Fatigue":
        recommendation = "Mental workload rising. Short pause or task narrowing recommended."
    else:
        recommendation = "High drift accumulation detected. Recovery break strongly recommended."

    return final_state, smooth_conf, smooth_score, recommendation