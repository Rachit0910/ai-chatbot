import streamlit as st
import os
from google import genai
from google.genai import types

try:
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        st.error("Error: GEMINI_API_KEY environment variable not set.")
        st.stop()
    
except Exception as e:
    st.error(f"An unexpected error occurred during client initialization. Please check dependencies. Error: {e}")
    st.stop()

st.set_page_config(page_title="Gemini Streamlit Chatbot", page_icon="🤖")
st.title("pikachu chatbot")
st.markdown("Ask me anything! pikapi")

MODEL_NAME = "gemini-2.5-flash"

if "client" not in st.session_state:
    try:
        st.session_state.client = genai.Client(api_key=api_key)
    except Exception as e:
        st.error(f"Could not initialize Gemini Client. Error: {e}")
        st.stop()

if "chat_session" not in st.session_state:
    try:
        st.session_state.chat_session = st.session_state.client.chats.create(model=MODEL_NAME)
    except Exception as e:
        st.error(f"Could not start chat session. Check your API key and network connection. Error: {e}")
        st.stop()

for message in st.session_state.chat_session.get_history():
    role = "user" if message.role == "user" else "assistant"
    
    if message.parts and message.parts[0].text:
        with st.chat_message(role):
            st.markdown(message.parts[0].text)

if prompt := st.chat_input("Type your message here..."):
    with st.chat_message("user"):
        st.markdown(prompt)

    try:
        response = st.session_state.chat_session.send_message(prompt)

        with st.chat_message("assistant"):
            st.markdown(response.text)

    except Exception as e:
        error_message = f"An error occurred while communicating with the Gemini API. Please retry or check the console. Error: {e}"
        st.error(error_message)