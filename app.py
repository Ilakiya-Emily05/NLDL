import streamlit as st
import pandas as pd
import plotly.express as px
import time

from backend.session_manager import (
    initialize_session,
    start_focus_session,
    stop_focus_session,
    get_elapsed_seconds
)
from backend.behavior_tracker import compute_behavior_metrics
from backend.work_analyzer import analyze_live_workspace
from backend.report_generator import generate_pdf_report
from backend.drift_stabilizer import stabilize_prediction
from frontend.timer_component import render_timer

st.set_page_config(page_title="NeuroDrift-AI", page_icon="ND", layout="wide")


def load_css():
    try:
        with open("frontend/styles.css") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    except:
        pass


def combined_text():
    return (
        st.session_state.workspace_text + " " +
        st.session_state.notes_text + " " +
        st.session_state.reference_text
    )


load_css()
initialize_session()

st.title("NeuroDrift-AI")
st.subheader("Deep Learning Powered Cognitive Drift Monitoring System")
st.markdown("---")


if not st.session_state.session_active:

    work_type = st.selectbox(
        "Select Workspace",
        ["Essay Writing", "Study Notes", "Coding Scratchpad"]
    )

    st.info(
        "NeuroDrift-AI monitors typing rhythm, inactivity, correction behavior, workspace switching "
        "and interaction fragmentation through a Conv1D + LSTM sequential behavioral inference model."
    )

    if st.button("Start Session"):
        start_focus_session(work_type)
        st.rerun()

else:
    elapsed = get_elapsed_seconds()
    now = time.time()

    if st.session_state.last_auto_checkpoint is None:
        st.session_state.last_auto_checkpoint = now

    if st.session_state.last_input_time is None:
        st.session_state.last_input_time = now

    inactive = now - st.session_state.last_input_time

    if inactive > 10:
        st.warning("Inactivity detected. Attention continuity weakening.")

    left, center, right = st.columns([1, 2, 1])

    # LEFT
    with left:
        render_timer(elapsed)

        st.metric("Behavior Checkpoints", len(st.session_state.behavior_rows))
        st.metric("Panel Switches", st.session_state.panel_switches)
        st.metric("Helper Clicks", st.session_state.helper_clicks)

        if st.session_state.drift_scores:
            st.metric("Drift Score", round(st.session_state.drift_scores[-1], 3))

        if st.session_state.confidences:
            st.metric("AI Confidence", round(st.session_state.confidences[-1], 3))

    # CENTER
    with center:
        st.markdown(f"## {st.session_state.work_type}")

        panel = st.radio(
            "Workspace Panel",
            ["Main Workspace", "Quick Notes", "Reference Panel"],
            horizontal=True,
            key="active_panel"
        )

        if st.session_state.active_panel != st.session_state.last_panel:
            st.session_state.panel_switches += 1
            st.session_state.last_panel = st.session_state.active_panel

        if panel == "Main Workspace":
            st.text_area(
                "Primary Work Area",
                height=320,
                key="workspace_text",
                placeholder="Write your primary task content here."
            )

        elif panel == "Quick Notes":
            st.text_area(
                "Quick Notes",
                height=320,
                key="notes_text",
                placeholder="Temporary notes or rough thoughts."
            )

        else:
            st.text_area(
                "Reference Panel",
                height=320,
                key="reference_text",
                placeholder="References, formulas, snippets, citations."
            )

        colx, coly = st.columns(2)

        with colx:
            if st.button("Open Focus Helper"):
                st.session_state.helper_clicks += 1
                st.info(
                    "Focus Helper: Maintain steady work rhythm, avoid rapid workspace switching, and recover after long inactivity."
                )

        with coly:
            if st.button("Analyze Current Focus"):
                st.session_state.last_auto_checkpoint = 0
                st.rerun()

        text_now = combined_text()
        text_changed = text_now != st.session_state.previous_text

        panel_delta = st.session_state.panel_switches - st.session_state.last_panel_snapshot
        helper_delta = st.session_state.helper_clicks - st.session_state.last_helper_snapshot
        window_interaction_load = panel_delta + helper_delta

        checkpoint_due = text_changed or panel_delta > 0 or helper_delta > 0 or inactive > 10

        if checkpoint_due:

            row, t = compute_behavior_metrics(
                text_now,
                st.session_state.previous_text,
                st.session_state.start_time,
                st.session_state.last_input_time,
                window_interaction_load
            )

            st.session_state.behavior_rows.append(row)
            st.session_state.last_auto_checkpoint = now
            st.session_state.last_panel_snapshot = st.session_state.panel_switches
            st.session_state.last_helper_snapshot = st.session_state.helper_clicks

            if text_changed:
                st.session_state.previous_text = text_now
                st.session_state.last_input_time = t

            analysis = analyze_live_workspace(
                st.session_state.behavior_rows,
                elapsed
            )

            if analysis:
                stable_state, stable_conf, stable_score, stable_rec = stabilize_prediction(
                    analysis["state"],
                    analysis["confidence"],
                    st.session_state.drift_scores
                )

                st.session_state.predictions.append(stable_state)
                st.session_state.confidences.append(stable_conf)
                st.session_state.drift_scores.append(stable_score)
                st.session_state.recommendations.append(stable_rec)

    # RIGHT
    with right:
        st.markdown("## AI Inference")
        st.info("Conv1D + LSTM model active")

        st.markdown("### Behavioral Signals")
        st.write(f"Typing length: {len(st.session_state.previous_text)} chars")
        st.write(f"Inactivity: {int(inactive)} sec")
        st.write(f"Recent panel load: {panel_delta}")
        st.write(f"Recent helper load: {helper_delta}")

        if not st.session_state.predictions:
            st.info("Collecting behavioral sequence windows...")
        else:
            state = st.session_state.predictions[-1]
            conf = st.session_state.confidences[-1]
            rec = st.session_state.recommendations[-1]

            if "Stable" in state:
                st.success(f"{state} | {conf:.2f}")
            elif "Mild" in state:
                st.warning(f"{state} | {conf:.2f}")
            elif "Moderate" in state:
                st.warning(f"{state} | {conf:.2f}")
            else:
                st.error(f"{state} | {conf:.2f}")

            st.info(rec)

    st.markdown("---")

    if len(st.session_state.drift_scores) >= 2:
        c1, c2 = st.columns(2)

        with c1:
            df = pd.DataFrame({
                "Step": range(1, len(st.session_state.drift_scores) + 1),
                "Drift": st.session_state.drift_scores
            })

            fig = px.line(df, x="Step", y="Drift", markers=True, title="Live Cognitive Drift Trend")
            fig.update_yaxes(range=[0, 1])
            st.plotly_chart(fig, width="stretch")

        with c2:
            df2 = pd.DataFrame({
                "Step": range(1, len(st.session_state.confidences) + 1),
                "Confidence": st.session_state.confidences
            })

            fig2 = px.line(df2, x="Step", y="Confidence", markers=True, title="Neural Model Confidence Progress")
            fig2.update_yaxes(range=[0, 1])
            st.plotly_chart(fig2, width="stretch")

    elif len(st.session_state.drift_scores) == 1:
        st.info("Need more checkpoints for trend visualization.")

    c1, c2 = st.columns(2)

    with c1:
        if st.button("End Session"):
            if st.session_state.predictions:
                report = generate_pdf_report(
                    st.session_state.predictions,
                    st.session_state.confidences
                )

                with open(report, "rb") as f:
                    st.download_button(
                        "Download Report",
                        f,
                        "NeuroDrift_Report.pdf"
                    )
            else:
                st.warning("No prediction data available yet.")

    with c2:
        if st.button("Reset"):
            stop_focus_session()
            st.rerun()