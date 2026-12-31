
import os
import streamlit as st
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Read API key from local .env or Streamlit Cloud Secrets
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    try:
        API_KEY = st.secrets.get("GEMINI_API_KEY")
    except (FileNotFoundError, KeyError):
        API_KEY = None

# Page configuration
st.set_page_config(
    page_title="Gemini AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

# Custom styling
st.markdown("""
<style>
.stApp {
    background-color: #f5f7fb;
    color: #202124;
}

h1, h2, h3, p, label {
    color: #202124 !important;
}

.stChatMessage {
    background-color: white;
    border-radius: 12px;
    padding: 12px;
    border: 1px solid #e0e0e0;
}

.stChatMessage p {
    color: #202124 !important;
}

.stTextInput input {
    color: #202124;
}
</style>
""", unsafe_allow_html=True)

# App title
st.title("🤖 Gemini AI Chatbot")
st.caption("Your friendly AI assistant – Ask me anything!")

# Check API key
if not API_KEY:
    st.error(
        "Gemini API key not found. "
        "Please add GEMINI_API_KEY in Streamlit Secrets."
    )
    st.stop()

# Create Gemini client
client = genai.Client(api_key=API_KEY)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar
with st.sidebar:
    st.header("⚙️ Settings")
    st.write("Welcome to Gemini AI Chatbot!")

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.info("Powered by Google Gemini")

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
user_prompt = st.chat_input("Ask me anything...")

if user_prompt:
    # Display user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_prompt
    })

    with st.chat_message("user"):
        st.markdown(user_prompt)

    # Generate AI response
    with st.chat_message("assistant"):
        with st.spinner("Gemini is thinking..."):
            try:
                conversation = []

                for message in st.session_state.messages:
                    role = (
                        "model"
                        if message["role"] == "assistant"
                        else "user"
                    )

                    conversation.append({
                        "role": role,
                        "parts": [{"text": message["content"]}]
                    })

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=conversation
                )

                answer = response.text

                if not answer:
                    answer = "Sorry, I couldn't generate a response."

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:
                st.error(f"Something went wrong: {e}")
