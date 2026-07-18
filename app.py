import streamlit as st
import time
import chatbot
from chatbot import chatbot as ask_ai

st.set_page_config(
    page_title="Gemini AI Chatbot",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Gemini AI Chatbot")

# ---------------- Sidebar ---------------- #

with st.sidebar:
    st.header("⚙️ Settings")

    if st.button("🗑️ New Chat"):
        st.session_state.messages = []
        chatbot.chat_history = []
        st.rerun()

# ---------------- Session ---------------- #

if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------------- Display Messages ---------------- #

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ---------------- Input ---------------- #

prompt = st.chat_input("Ask anything...")

if prompt:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt,
        }
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            result = ask_ai(
                {
                    "question": prompt,
                    "answer": "",
                }
            )

            answer = result["answer"]

        placeholder = st.empty()

        full_text = ""

        for word in answer.split():

            full_text += word + " "

            placeholder.markdown(full_text + "▌")

            time.sleep(0.03)

        placeholder.markdown(full_text)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer,
        }
    )