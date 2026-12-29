import os
import streamlit as st
from dotenv import load_dotenv
from google import genai

load_dotenv(override=True)

def get_api_key():
    key = os.getenv("GEMINI_API_KEY")
    if not key:
        try:
            key = st.secrets["GEMINI_API_KEY"]
        except Exception:
            pass
    return key

st.title("Hackathon Boilerplate")

api_key = get_api_key()
if not api_key:
    st.error("API key missing.")
    st.stop()

# Initialize chat session and message history once
# Initialize client, chat session, and message history once
if "client" not in st.session_state:
    st.session_state.client = genai.Client(api_key=api_key)
if "chat" not in st.session_state:
    st.session_state.chat = st.session_state.client.chats.create(model="gemini-3.5-flash-lite")
if "messages" not in st.session_state:
    st.session_state.messages = []
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display all previous messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Handle new input
if prompt := st.chat_input("Ask the AI something..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Generating..."):
            response = st.session_state.chat.send_message(prompt)
            st.markdown(response.text)
    st.session_state.messages.append({"role": "assistant", "content": response.text})