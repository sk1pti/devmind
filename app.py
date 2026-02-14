# DevMind - Главное меню

import streamlit as st
import subprocess
import sys
import os

st.set_page_config(page_title="DevMind", layout="centered")

st.title("🧠 DevMind")
st.markdown("**Анализатор эволюции и поведения проекта**")

st.markdown("---")

col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("🕵️ Black Box")
    st.write("Анализ проблемных зон проекта")
    if st.button("Открыть", key="blackbox"):
        subprocess.run([sys.executable, "packages/blackbox/app.py"])

with col2:
    st.subheader("🎬 Time-Lapse")
    st.write("Визуализация развития проекта")
    if st.button("Открыть", key="timelapse"):
        subprocess.run([sys.executable, "packages/timelapse/app.py"])

with col3:
    st.subheader("🧠 Personality")
    st.write("Определение типа проекта")
    if st.button("Открыть", key="personality"):
        subprocess.run([sys.executable, "packages/personality/app.py"])

st.markdown("---")

st.info("💡 Или запустите любое приложение напрямую:")
st.code("""
streamlit run packages/blackbox/app.py
streamlit run packages/timelapse/app.py
streamlit run packages/personality/app.py
""", language="bash")
