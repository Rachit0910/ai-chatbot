import streamlit as st
import os
from google import genai
from google.genai import types

api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    st.error("Key not found.")
    st.stop()

st.set_page_config(page_title="Gemini Streamlit Chatbot")
st.title("pikachu chatbot")

MODEL_NAME = "gemini-2.5-flash"

if "client" not in st.session_state:
    st.session_state.client = genai.Client(api_key=api_key)

if "chat_session" not in st.session_state:
    st.session_state.chat_session = st.session_state.client.chats.create(model=MODEL_NAME)

for message in st.session_state.chat_session.get_history():
    role = "user" if message.role == "user" else "assistant"
    
    if message.parts and message.parts[0].text:
        with st.chat_message(role):
            st.markdown(message.parts[0].text)

if prompt := st.chat_input("Type your message here..."):
    with st.chat_message("user"):
        st.markdown(prompt)

    response = st.session_state.chat_session.send_message(prompt)

    with st.chat_message("assistant"):
        if response and response.text:
            st.markdown(response.text)
        else:
            st.error("No reply.")