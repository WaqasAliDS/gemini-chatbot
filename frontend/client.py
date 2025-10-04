import streamlit as st
import requests

st.set_page_config(page_title="Gemini Chatbot", page_icon="🤖", layout="wide")

# Title
st.title("🤖 Gemini Chatbot")

# Initialize session state for chat history
if "messages" not in st.session_state:
    st.session_state["messages"] = []

# Chat input box
user_input = st.chat_input("Type your message...")

if user_input:
    # Add user message to history
    st.session_state["messages"].append({"role": "user", "content": user_input})

    # Send request to FastAPI
    try:
        response = requests.post(
            "http://127.0.0.1:8000/chat",
            json={"question": user_input}   # ✅ FIXED
        )
        data = response.json()
        bot_reply = data.get("answer", "⚠️ Error getting response.")   # ✅ FIXED

    except Exception as e:
        bot_reply = f"⚠️ Error: {str(e)}"

    # Add bot reply to history
    st.session_state["messages"].append({"role": "assistant", "content": bot_reply})

# Display messages like ChatGPT
for msg in st.session_state["messages"]:
    if msg["role"] == "user":
        with st.chat_message("user"):
            st.markdown(msg["content"])
    else:
        with st.chat_message("assistant"):
            st.markdown(msg["content"])
