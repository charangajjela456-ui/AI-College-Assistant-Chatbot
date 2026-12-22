
import streamlit as st

st.set_page_config(
    page_title="AI College Assistant",
    page_icon="🎓"
)

st.title("🎓 AI College Assistant Chatbot")

st.write("Welcome! Ask me about college courses and fees.")

courses = {
    "bca": "BCA course details: Contact college for fee details.",
    "mpc": "MPC course fee: Rs. 5000",
    "bipc": "BIPC course fee: Rs. 4500",
    "ece": "ECE course details: Contact college.",
    "admission": "Please contact the college admission office."
}

question = st.text_input("Ask your question:")

if question:
    answer = "Sorry, I don't know that answer yet."

    for key in courses:
        if key in question.lower():
            answer = courses[key]
            break

    st.success(answer)
