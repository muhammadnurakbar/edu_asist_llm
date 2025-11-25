# app.py
import streamlit as st
from langchain.chat_models import ChatOpenAI
from langchain.schema import HumanMessage, SystemMessage
from agent import get_response_from_agent
from memory_backend import ConversationMemory
import os
from dotenv import load_dotenv

load_dotenv()

# Config
MODEL = os.getenv("DEFAULT_MODEL", "gpt-4o-mini")
DEFAULT_TEMPERATURE = float(os.getenv("DEFAULT_TEMPERATURE", 0.2))

st.set_page_config(page_title="EduAssist LLM", layout="centered")
st.title("EduAssist — Pembelajaran Interaktif")

# Logo (gunakan path lokal yang Anda unggah)
st.image("/mnt/data/logo ibun teks.png", width=160)

# Sidebar: konfigurasi parameter kreatif
st.sidebar.header("Pengaturan Chatbot")
style = st.sidebar.selectbox("Gaya bahasa", ["Formal", "Santai"])
domain = st.sidebar.multiselect("Domain Pengetahuan", ["Matematika", "Sejarah", "Bahasa Inggris"], default=["Matematika"])
temperature = st.sidebar.slider("Temperature (kreativitas)", 0.0, 1.0, DEFAULT_TEMPERATURE, 0.05)
use_memory = st.sidebar.checkbox("Gunakan memory percakapan (session)", value=True)
clear_button = st.sidebar.button("Bersihkan Percakapan")

# Initialize session state for chat history
if "history" not in st.session_state or clear_button:
    st.session_state.history = []

# Memory backend (simple wrapper)
memory = ConversationMemory(use_redis=False)  # default in-memory; bisa diubah ke Redis

# Input
user_input = st.text_input("Tanya sesuatu tentang materi (contoh: 'Jelaskan teorema Pythagoras'):")

# When user sends a message
if st.button("Kirim") and user_input:
    # Save user message
    st.session_state.history.append({"role": "user", "content": user_input})

    # Create system prompt from settings
    system_prompt = f"You are an educational assistant focused on {', '.join(domain)}. Use a {style.lower()} tone."
    response_text = get_response_from_agent(
        user_message=user_input,
        system_prompt=system_prompt,
        temperature=temperature,
        model=MODEL,
        memory=memory,
        session_id=st.session_state.get("session_id", "anon")
    )

    # Save assistant response
    st.session_state.history.append({"role": "assistant", "content": response_text})

# Render chat history
for idx, msg in enumerate(st.session_state.history):
    if msg["role"] == "user":
        st.markdown(f"**You:** {msg['content']}")
    else:
        st.markdown(f"**EduAssist:** {msg['content']}")