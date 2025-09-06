import requests
import streamlit as st

BACKEND_URL = "http://localhost:5000"

st.title("AI Interview Coach ")

tab1, tab2 = st.tabs(["Generate Question", "Evaluate Answer"])

with tab1:
    role = st.text_input("Role")
    difficulty = st.selectbox("Difficulty", ["easy", "medium", "hard"])
    if st.button("Generate Question"):
        res = requests.post(f"{BACKEND_URL}/generate_question", json={"role": role, "difficulty": difficulty})
        if res.status_code == 200:
            st.success(res.json()["result"])
        else:
            st.error(res.json().get("error", "Unknown error"))

with tab2:
    question = st.text_area("Question")
    answer = st.text_area("Your Answer")
    role_eval = st.text_input("Role for Evaluation", "Data Scientist")
    if st.button("Evaluate Answer"):
        res = requests.post(f"{BACKEND_URL}/evaluate_answer", json={
            "question": question,
            "answer": answer,
            "role": role_eval
        })
        if res.status_code == 200:
            st.info(res.json()["result"])
        else:
            st.error(res.json().get("error", "Unknown error"))
