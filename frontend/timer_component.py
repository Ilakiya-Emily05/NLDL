import streamlit as st

def render_timer(elapsed_seconds, pomodoro_minutes=15):
    elapsed_minutes = elapsed_seconds // 60
    elapsed_secs = elapsed_seconds % 60

    total_pomodoro_seconds = pomodoro_minutes * 60
    remaining = max(total_pomodoro_seconds - elapsed_seconds, 0)

    rem_minutes = remaining // 60
    rem_secs = remaining % 60

    st.metric("Session Timer", f"{elapsed_minutes:02d}:{elapsed_secs:02d}")
    st.metric("Pomodoro Remaining", f"{rem_minutes:02d}:{rem_secs:02d}")

    if remaining == 0:
        st.warning("Pomodoro cycle completed. Break recommended.")