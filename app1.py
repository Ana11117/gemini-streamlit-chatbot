import time

import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import errors

# Load GEMINI_API_KEY (or GOOGLE_API_KEY) from the .env file
load_dotenv()

# Tried in order. Add more model names here if you find others your key can use.
MODELS = ["gemini-3.5-flash"]

st.set_page_config(page_title="Gemi Chatbot", page_icon="💬")
st.title("💬 Gemi Chatbot")


@st.cache_resource
def get_client():
    # Created once and reused across reruns
    return genai.Client()


try:
    client = get_client()
except Exception as e:
    st.error(f"Could not create the Gemini client. Check your API key in .env.\n\n{e}")
    st.stop()

# Streamlit reruns the script on every interaction, so the conversation
# (the chatbot's memory) lives in st.session_state instead of a plain list.
if "conversation" not in st.session_state:
    st.session_state.conversation = []

# Sidebar
with st.sidebar:
    st.header("Settings")
    st.caption("Models (tried in order): " + ", ".join(f"`{m}`" for m in MODELS))
    if st.button("🗑️ Clear conversation"):
        st.session_state.conversation = []
        st.rerun()


def chat(user_message):
    """Same logic as the notebook: send the ENTIRE conversation each time."""
    conversation = st.session_state.conversation

    # 1. add what the user said to memory
    conversation.append({"role": "user", "parts": [{"text": user_message}]})

    # 2. send the whole conversation so far
    # Retry a few times with increasing waits if Google's servers are busy (5xx)
    reply = None
    last_error = None
    for model in MODELS:
        for attempt in range(5):
            try:
                response = client.models.generate_content(
                    model=model,
                    contents=conversation,
                )
                reply = response.text
                break
            except errors.ServerError as e:
                last_error = e
                time.sleep(2 ** attempt)  # wait 1s, 2s, 4s, 8s, 16s
            except Exception as e:
                last_error = e
                break  # not a busy-server error, move on to the next model
        if reply is not None:
            break

    if reply is None:
        # Remove the unanswered user message so history stays consistent
        conversation.pop()
        return (
            "Sorry, the model is busy or something went wrong. "
            f"Please try again in a moment.\n\nDetails: {last_error}"
        )

    # 3. add the AI's reply to memory too
    conversation.append({"role": "model", "parts": [{"text": reply}]})
    return reply


# Re-draw the existing conversation
for message in st.session_state.conversation:
    role = "assistant" if message["role"] == "model" else "user"
    with st.chat_message(role):
        st.markdown(message["parts"][0]["text"])

# Chat input box
if prompt := st.chat_input("Type your message..."):
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            reply = chat(prompt)
        st.markdown(reply)
