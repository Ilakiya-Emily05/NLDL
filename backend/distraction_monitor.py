import streamlit as st

def initialize_distraction_state():
    if "distraction_events" not in st.session_state:
        st.session_state.distraction_events = 0

def record_distraction():
    st.session_state.distraction_events += 1

def get_distraction_count():
    return st.session_state.distraction_events