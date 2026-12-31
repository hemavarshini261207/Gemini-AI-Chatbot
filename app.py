
import streamlit as st
import os
from dotenv import load_dotenv
from google import genai

# ==========================================
# 1. LOAD API KEY
# ==========================================

load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

# ==========================================
# 2. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Gemini AI Chatbot",
    page_icon="🤖",
    layout="centered",
    initial_sidebar_state="expanded"
)

# ==========================================
# 3. CUSTOM LIGHT THEME
# ==========================================

st.markdown("""
<style>

/* Main application background */
.stApp {
    background-color: #F3F6FC;
    color: #222222;
}

/* Main heading */
.main-title {
    text-align: center;
    font-size: 38px;
    font-weight: bold;
    color: #174EA6;
    padding: 15px;
}

/* Subtitle */
.subtitle {
    text-align: center;
    font-size: 16px;
    color: #444444;
    margin-bottom: 20px;
}

/* Chat message boxes */
.stChatMessage {
    background-color: #FFFFFF;
    border: 1px solid #DCE3EF;
    border-radius: 15px;
    padding: 15px;
    color: #222222;
}

/* All Markdown text */
.stMarkdown,
.stMarkdown p,
.stMarkdown li,
.stMarkdown h1,
.stMarkdown h2,
.stMarkdown h3,
.stMarkdown strong {
    color: #222222;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #E8EFFB;
}

/* Input area */
.stChatInput {
    background-color: #FFFFFF;
}

/* Divider */
hr {
    border-color: #DCE3EF;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# 4. HEADER
# ==========================================

st.markdown(
    '<div class="main-title">🤖 Gemini AI Chatbot</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Your intelligent AI assistant – Ask me anything!'
    '</div>',
    unsafe_allow_html=True
)

st.divider()

# ==========================================
# 5. API KEY VALIDATION
# ==========================================

if not API_KEY:
    st.error("Gemini API key not found!")
    st.info("Add GEMINI_API_KEY to your .env file.")
    st.stop()

# ==========================================
# 6. CONNECT TO GEMINI
# ==========================================

try:
    client = genai.Client(api_key=API_KEY)
except Exception as error:
    st.error(f"Connection error: {error}")
    st.stop()

# ==========================================
# 7. INITIALIZE CHAT HISTORY
# ==========================================

if "messages" not in st.session_state:
    st.session_state.messages = []

# ==========================================
# 8. SIDEBAR SETTINGS
# ==========================================

with st.sidebar:

    st.title("⚙️ Settings")

    st.write("Welcome to Gemini AI!")

    st.divider()

    if st.button("🗑️ Clear Chat", use_container_width=True):

        st.session_state.messages = []
        st.rerun()

    st.divider()

    st.subheader("About")

    st.write(
        "This chatbot uses Google Gemini AI "
        "to answer questions and help users."
    )

    st.caption("Developed using Python + Streamlit")

# ==========================================
# 9. DISPLAY CHAT HISTORY
# ==========================================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

# ==========================================
# 10. USER INPUT
# ==========================================

prompt = st.chat_input("💬 Type your question here...")

if prompt:

    # Display user question
    with st.chat_message("user"):
        st.markdown(prompt)

    # Save user message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    # ======================================
    # 11. GENERATE AI RESPONSE
    # ======================================

    try:

        with st.chat_message("assistant"):

            with st.spinner("🤖 Gemini is thinking..."):

                # Prepare conversation history
                conversation = []

                for message in st.session_state.messages:

                    role = (
                        "user"
                        if message["role"] == "user"
                        else "model"
                    )

                    conversation.append({
                        "role": role,
                        "parts": [
                            {"text": message["content"]}
                        ]
                    })

                # Generate response
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=conversation
                )

                answer = response.text

                if not answer:
                    answer = "Sorry, I could not generate an answer."

                # Display response
                st.markdown(answer)

        # Save assistant response
        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

    except Exception as error:

        st.error(f"Something went wrong: {error}")

