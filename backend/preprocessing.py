def create_prediction_windows(session_data, window_size=10):
    sequences = []

    for i in range(len(session_data) - window_size + 1):
        seq = session_data[i:i+window_size]
        sequences.append(seq)

    return sequences