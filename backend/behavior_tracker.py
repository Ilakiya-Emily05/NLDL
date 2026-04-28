import time

def compute_behavior_metrics(
    text,
    previous_text,
    start_time,
    last_input_time,
    window_interaction_load
):
    current_time = time.time()

    elapsed = max(current_time - start_time, 1)
    delta_time = max(current_time - last_input_time, 1)

    current_length = len(text)
    previous_length = len(previous_text)

    chars_changed = abs(current_length - previous_length)
    chars_removed = max(previous_length - current_length, 0)

    typing_speed = round((chars_changed / delta_time) * 10, 3)

    response_time = round(min(delta_time, 5), 3)

    idle_duration = round(min(delta_time, 12), 3) if delta_time > 3 else 0.5

    correction_count = min(chars_removed, 5)

    error_count = 1 if chars_removed > 3 else 0

    click_variability = round(min(window_interaction_load / 5, 1), 3)

    task_completion_time = round(min(elapsed / 60, 10), 3)

    row = [
        response_time,
        error_count,
        typing_speed,
        click_variability,
        idle_duration,
        correction_count,
        task_completion_time
    ]

    return row, current_time