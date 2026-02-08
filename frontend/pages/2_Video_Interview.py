import streamlit as st

st.title("AI Video Interview")

col1, col2 = st.columns(2)

with col1:
    st.camera_input("Camera")

with col2:
    st.markdown("### AI Question")
    st.write("Explain your experience with Python.")
