import streamlit as st

def section_card(title, content):
    st.markdown(f"""
    <div class='metric-card'>
        <h3>{title}</h3>
        <p>{content}</p>
    </div>
    """, unsafe_allow_html=True)