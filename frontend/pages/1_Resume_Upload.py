import streamlit as st
import requests

st.title("AI Resume Screening")

file = st.file_uploader("Upload Resume")

if file:
    res = requests.post(
        "http://localhost:8000/upload-resume",
        files={"file": file}
    ).json()

    st.success("Keywords Extracted")
    st.write(res["keywords"])

    if res["proceed_to_interview"]:
        st.switch_page("pages/2_Video_Interview.py")
