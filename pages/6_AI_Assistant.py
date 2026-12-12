
import os
import streamlit as st

from google import genai
from google.genai import types


# ==========================================================
# CONFIGURATION
# ==========================================================

MODEL_NAME = "gemini-3.5-flash-lite"

SYSTEM_INSTRUCTION = """
You are PASSGUARD AI, a cybersecurity learning assistant.

Teach users about:
- Password security
- Password strength and entropy
- Encryption and hashing
- Password managers
- Defensive cybersecurity
- Digital privacy and online safety

Explain concepts in simple language with examples.
Use headings and bullet points where useful.
Never ask users to reveal real passwords, API keys,
master passwords or confidential information.
"""


# ==========================================================
# PAGE STYLE
# ==========================================================

st.markdown("""

<style>

/* =========================================
   PASSGUARD - COURSERA INSPIRED DARK THEME
   ========================================= */

.stApp {
    background: #0b1220;
    color: #e5eaf3;
}

.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

#MainMenu,
footer {
    visibility: hidden;
}

/* HERO */

.ai-panel {
    background: linear-gradient(120deg, #142b4d, #17213d);
    border: 1px solid #29466e;
    border-radius: 16px;
    padding: 34px;
    margin-bottom: 28px;
}

.ai-label {
    color: #60a5fa;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2px;
}

.ai-panel h1 {
    color: #f8fafc;
    font-size: 34px;
    font-weight: 800;
    margin-top: 13px;
}

.ai-panel p {
    color: #a9bad2;
    font-size: 14px;
    line-height: 1.8;
}

/* SECTION HEADINGS */

.section-heading {
    color: #f1f5f9;
    font-size: 22px;
    font-weight: 800;
    margin-top: 26px;
    margin-bottom: 8px;
}

.section-subtitle {
    color: #94a3b8;
    font-size: 13px;
    margin-bottom: 18px;
}

/* LEARNING CARDS */

.topic-card {
    background: #121e30;
    border: 1px solid #273b56;
    border-radius: 13px;
    padding: 21px;
    min-height: 165px;
    margin-bottom: 12px;
    transition: border-color 0.2s ease;
}

.topic-card:hover {
    border-color: #3b82f6;
}

.topic-icon {
    font-size: 26px;
    margin-bottom: 13px;
}

.topic-title {
    color: #eaf1fb;
    font-size: 15px;
    font-weight: 750;
    margin-bottom: 8px;
}

.topic-description {
    color: #9aabc2;
    font-size: 12px;
    line-height: 1.7;
}

/* INFORMATION CARDS */

.ai-info-card {
    background: #121e30;
    border: 1px solid #273b56;
    border-radius: 13px;
    padding: 20px;
    min-height: 130px;
}

.ai-info-title {
    color: #eaf1fb;
    font-size: 15px;
    font-weight: 800;
    margin-bottom: 9px;
}

.ai-info-text {
    color: #9aabc2;
    font-size: 12px;
    line-height: 1.7;
}

/* SIDEBAR */

section[data-testid="stSidebar"] {
    background: #0e1929;
    border-right: 1px solid #24354d;
}

section[data-testid="stSidebar"] * {
    color: #dce6f4;
}

/* CHAT MESSAGES */

div[data-testid="stChatMessage"] {
    background: #121e30;
    border: 1px solid #273b56;
    border-radius: 13px;
    padding: 15px;
    margin-bottom: 12px;
}

div[data-testid="stChatMessage"] p {
    color: #e2e8f0;
    line-height: 1.8;
}

/* CHAT INPUT */

div[data-testid="stChatInput"] {
    background: #121e30;
    border: 1px solid #344b68;
    border-radius: 12px;
}

div[data-testid="stChatInput"] textarea {
    color: #f1f5f9;
}

/* BUTTONS */

div.stButton > button {
    background: #14243a;
    color: #bfdbfe;
    border: 1px solid #345273;
    border-radius: 9px;
    font-weight: 700;
    min-height: 42px;
    transition: all 0.2s ease;
}

div.stButton > button:hover {
    background: #1c3555;
    border-color: #60a5fa;
    color: #ffffff;
}

/* DIVIDERS */

hr {
    border-color: #27364c;
}

/* FOOTER */

.ai-footer {
    text-align: center;
    color: #718096;
    font-size: 10px;
    letter-spacing: 2px;
    padding-top: 32px;
}

</style>
""", unsafe_allow_html=True)



# ==========================================================
# SESSION STATE
# ==========================================================

if "ai_messages" not in st.session_state:
    st.session_state.ai_messages = []

if "ai_pending_question" not in st.session_state:
    st.session_state.ai_pending_question = None


# ==========================================================
# SIDEBAR
# ==========================================================

with st.sidebar:

    st.markdown("""
    <div style="padding:10px 0 24px 0;">
        <div style="
            color:#0056d2;
            font-size:23px;
            font-weight:900;
        ">
            PASSGUARD
        </div>
        <div style="color:#718096;font-size:11px;">
            SECURITY LEARNING CENTER
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Learning topics")

    topics = {
        "🔐 Password Security": "Explain password security and best practices.",
        "📊 Password Entropy": "Explain password entropy with examples.",
        "🛡️ Cybersecurity Basics": "Teach me the basics of defensive cybersecurity.",
        "🔒 Encryption": "Explain AES-GCM encryption in simple language.",
        "🌐 Online Safety": "How can I protect my online accounts?"
    }

    for label, prompt in topics.items():
        if st.button(label, key=f"topic_{label}", use_container_width=True):
            st.session_state.ai_pending_question = prompt

    st.divider()

    st.markdown("### Your workspace")

    st.caption(f"{len(st.session_state.ai_messages)} messages in this session")

    if st.button("＋ New conversation", use_container_width=True):
        st.session_state.ai_messages = []
        st.session_state.ai_pending_question = None
        st.rerun()

    st.caption("PASSGUARD AI is an educational assistant.")


# ==========================================================
# HERO
# ==========================================================

st.html("""
<div class="course-hero">
    <div class="course-eyebrow">
        PASSGUARD • AI LEARNING ASSISTANT
    </div>

    <div class="course-title">
        Learn Cybersecurity with AI
    </div>

    <div class="course-description">
        Explore password security, encryption and digital
        protection through interactive conversations.
        Ask questions and learn at your own pace.
    </div>
</div>
""")


# ==========================================================
# LEARNING CARDS
# ==========================================================

st.markdown(
    '<div class="section-heading">Explore learning topics</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">Choose a topic to start learning.</div>',
    unsafe_allow_html=True
)

topics_data = [
    (
        "🔐",
        "Password Security",
        "Learn how to create and maintain stronger passwords.",
        "What makes a password strong?"
    ),
    (
        "📊",
        "Password Entropy",
        "Understand password randomness and complexity.",
        "Explain password entropy with an example."
    ),
    (
        "🔒",
        "Encryption",
        "Understand encryption and how secure vaults work.",
        "Explain AES-GCM encryption."
    ),
    (
        "🛡️",
        "Cybersecurity Basics",
        "Explore threats and defensive security practices.",
        "Teach me five important cybersecurity basics."
    )
]

columns = st.columns(4)

for column, topic in zip(columns, topics_data):

    icon, title, description, prompt = topic

    with column:

        st.html(f"""
        <div class="topic-card">
            <div class="topic-icon">{icon}</div>
            <div class="topic-title">{title}</div>
            <div class="topic-description">{description}</div>
        </div>
        """)

        if st.button(
            "Start learning",
            key=f"learn_{title}",
            use_container_width=True
        ):
            st.session_state.ai_pending_question = prompt


# ==========================================================
# CHAT WORKSPACE
# ==========================================================

st.markdown("---")

st.markdown(
    '<div class="section-heading">Your AI learning workspace</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">Ask a question or continue your conversation.</div>',
    unsafe_allow_html=True
)


# ==========================================================
# API KEY
# ==========================================================

api_key = None

try:
    api_key = st.secrets.get("GEMINI_API_KEY")
except Exception:
    pass

if not api_key:
    api_key = os.getenv("GEMINI_API_KEY")


# ==========================================================
# CHAT HISTORY
# ==========================================================

for message in st.session_state.ai_messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# ==========================================================
# USER INPUT
# ==========================================================

pending_question = st.session_state.ai_pending_question
st.session_state.ai_pending_question = None

user_prompt = st.chat_input(
    "Ask anything about password security or cybersecurity..."
)

if pending_question:
    user_prompt = pending_question


# ==========================================================
# AI RESPONSE
# ==========================================================

if user_prompt:

    st.session_state.ai_messages.append({
        "role": "user",
        "content": user_prompt
    })

    with st.chat_message("user"):
        st.markdown(user_prompt)

    with st.chat_message("assistant"):

        if not api_key:

            response_text = (
                "Gemini API key is not configured. "
                "Please configure GEMINI_API_KEY in "
                ".streamlit/secrets.toml and restart the application."
            )

            st.warning(response_text)

        else:

            try:

                client = genai.Client(api_key=api_key)

                conversation = []

                for message in st.session_state.ai_messages:

                    conversation.append(
                        types.Content(
                            role=(
                                "model"
                                if message["role"] == "assistant"
                                else "user"
                            ),
                            parts=[
                                types.Part(text=message["content"])
                            ]
                        )
                    )

                response = client.models.generate_content(
                    model=MODEL_NAME,
                    contents=conversation,
                    config=types.GenerateContentConfig(
                        system_instruction=SYSTEM_INSTRUCTION,
                        temperature=0.5,
                        max_output_tokens=1200
                    )
                )

                response_text = (
                    response.text
                    or "I couldn't generate a response. Please try again."
                )

                st.markdown(response_text)

            except Exception as error:

                response_text = (
                    "The AI service could not generate a response. "
                    "Check the API key, model availability and internet connection."
                )

                st.error(response_text)
                print("PASSGUARD Gemini error:", str(error))

    st.session_state.ai_messages.append({
        "role": "assistant",
        "content": response_text
    })


# ==========================================================
# PRIVACY NOTICE
# ==========================================================

st.markdown("---")

st.info(
    "Privacy reminder: Never enter real passwords, master passwords, "
    "API keys or confidential account information into this chat. "
    "Prompts are sent to the configured AI provider."
)


# ==========================================================
# FOOTER
# ==========================================================

st.html("""
<div class="course-footer">
    PASSGUARD • SECURITY LEARNING CENTER
    <br><br>
    LEARN • PRACTICE • PROTECT
</div>
""")
