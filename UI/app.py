import streamlit as st
import requests

st.set_page_config(
    page_title="Scholarship Assistant",
    page_icon="🎓",
    layout="wide")

st.title("🎓 Scholarship Assistant")
st.markdown("Ask questions about NSP, UP, Delhi and Uttarakhand Scholarships")

# Chat History
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display old messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User Input
prompt = st.chat_input("Ask your scholarship question...")

if prompt:

    st.session_state.messages.append(
        {"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        with st.spinner("Searching Scholarship Database..."):

            try:

                response = requests.post(
                    "http://127.0.0.1:8000/ask",
                    json={"question": prompt})

                answer = response.json()["answer"]

            except Exception as e:

                answer = f"Error: {str(e)}"

            st.markdown(answer)

    st.session_state.messages.append(
        {"role": "assistant", "content": answer})