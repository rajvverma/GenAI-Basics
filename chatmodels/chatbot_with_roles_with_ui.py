"""Streamlit UI for Mode-based chatbot using LangChain + ChatGPT.
Same functionality, only UI added."""

import streamlit as st
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

load_dotenv()

# Initialize model (same as your code)
model = init_chat_model(
    "gpt-4.1-mini-2025-04-14", temperature=0.3, max_tokens=50
)

# ---------------- UI ---------------- #
st.set_page_config(page_title="AI Mode Chatbot", page_icon="🤖", layout="centered")

st.title("🤖 AI Mode Chatbot")
st.markdown("Choose your AI personality and start chatting!")

# Mode selection (same logic, just UI)
mode_option = st.radio(
    "Select AI Mode:",
    ["Angry 😡", "Funny 😂", "Sad 😢"]
)

# Map to your original logic
if mode_option == "Angry 😡":
    mode = "You are an angry AI agent. You respond aggressively and impatiently."
elif mode_option == "Funny 😂":
    mode = "You are a very funny AI agent. You respond with humor and jokes."
else:
    mode = "You are a very sad AI agent. You respond in a depressed and emotional tone."

# Initialize session state (to keep chat history)
if "messages" not in st.session_state:
    st.session_state.messages = [SystemMessage(content=mode)]

# Reset mode if changed
if st.session_state.messages[0].content != mode:
    st.session_state.messages = [SystemMessage(content=mode)]

# Display chat history
for msg in st.session_state.messages[1:]:
    if isinstance(msg, HumanMessage):
        with st.chat_message("user"):
            st.write(msg.content)
    elif isinstance(msg, AIMessage):
        with st.chat_message("assistant"):
            st.write(msg.content)

# Input box (replaces input())
prompt = st.chat_input("Type your message...")

if prompt:
    if prompt.lower() == "exit":
        st.stop()

    # Add user message
    st.session_state.messages.append(HumanMessage(content=prompt))

    with st.chat_message("user"):
        st.write(prompt)

    # Get response (same logic)
    response = model.invoke(st.session_state.messages)

    # Add AI response
    st.session_state.messages.append(AIMessage(content=response.content))

    with st.chat_message("assistant"):
        st.write(response.content)
