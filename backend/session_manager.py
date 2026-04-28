import time
import streamlit as st

def initialize_session():
    defaults = {
        "session_active": False,
        "work_type": "Essay Writing",
        "start_time": None,
        "last_input_time": None,
        "last_auto_checkpoint": None,

        "previous_text": "",
        "workspace_text": "",
        "notes_text": "",
        "reference_text": "",

        "active_panel": "Main Workspace",
        "last_panel": "Main Workspace",

        "panel_switches": 0,
        "helper_clicks": 0,
        "last_panel_snapshot": 0,
        "last_helper_snapshot": 0,

        "behavior_rows": [],
        "predictions": [],
        "confidences": [],
        "drift_scores": [],
        "recommendations": []
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def start_focus_session(work_type):
    now = time.time()

    st.session_state.session_active = True
    st.session_state.work_type = work_type
    st.session_state.start_time = now
    st.session_state.last_input_time = now
    st.session_state.last_auto_checkpoint = now

    st.session_state.previous_text = ""
    st.session_state.workspace_text = ""
    st.session_state.notes_text = ""
    st.session_state.reference_text = ""

    st.session_state.active_panel = "Main Workspace"
    st.session_state.last_panel = "Main Workspace"

    st.session_state.panel_switches = 0
    st.session_state.helper_clicks = 0
    st.session_state.last_panel_snapshot = 0
    st.session_state.last_helper_snapshot = 0

    st.session_state.behavior_rows = []
    st.session_state.predictions = []
    st.session_state.confidences = []
    st.session_state.drift_scores = []
    st.session_state.recommendations = []


def stop_focus_session():
    st.session_state.session_active = False


def get_elapsed_seconds():
    if st.session_state.start_time is None:
        return 0
    return int(time.time() - st.session_state.start_time)