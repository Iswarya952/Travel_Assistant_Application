
import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

# API Configuration
try:
    API_KEY = st.secrets.get("GROQ_API_KEY", os.getenv("GROQ_API_KEY"))
except Exception:
    API_KEY = os.getenv("GROQ_API_KEY")

# Page Configuration
st.set_page_config(
    page_title="Travel Assistant AI",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp,
[data-testid="stAppViewContainer"] {
    background: #F4F8FC !important;
    color: #172B4D !important;
}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Main text visibility */
.stApp p,
.stApp label,
.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4,
.stMarkdown,
[data-testid="stMarkdownContainer"] p {
    color: #172B4D;
}

/* Hero section */
.hero {
    background: linear-gradient(120deg, #102A43, #1565A8, #20A4C9);
    padding: 48px 38px;
    border-radius: 22px;
    margin-bottom: 30px;
}

.hero h1 {
    font-size: 38px;
    font-weight: 800;
    color: #FFFFFF !important;
    margin-bottom: 12px;
}

.hero p {
    font-size: 16px;
    color: #E1F3FF !important;
}

/* Section headings */
.section-title {
    color: #102A43 !important;
    font-size: 25px;
    font-weight: 800;
    margin-top: 28px;
    margin-bottom: 18px;
}

/* Destination cards */
.destination {
    background: #FFFFFF;
    border-radius: 16px;
    padding: 20px;
    border: 1px solid #DCE7F0;
    box-shadow: 0 4px 14px rgba(20, 50, 80, 0.06);
    min-height: 145px;
}

.destination h3 {
    color: #102A43 !important;
    margin-bottom: 7px;
}

.destination p {
    color: #52677D !important;
    font-size: 14px;
}

/* Feature cards */
.feature {
    background: #FFFFFF;
    padding: 22px;
    border-radius: 15px;
    border: 1px solid #DCE7F0;
    box-shadow: 0 4px 14px rgba(20, 50, 80, 0.05);
    min-height: 125px;
}

.feature h4 {
    color: #102A43 !important;
}

.feature p {
    color: #52677D !important;
    font-size: 14px;
}

/* Buttons */
div.stButton > button {
    border-radius: 11px;
    border: 1px solid #B8CADB;
    background: #FFFFFF;
    color: #087EA4 !important;
    font-weight: 600;
    min-height: 43px;
}

div.stButton > button p {
    color: #087EA4 !important;
}

div.stButton > button:hover {
    background: #E5F4FC;
    border-color: #087EA4;
}

/* Chat messages */
[data-testid="stChatMessage"] {
    background: #FFFFFF !important;
    border-radius: 15px;
    border: 1px solid #DCE7F0;
    padding: 16px;
    margin-bottom: 14px;
}

[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li,
[data-testid="stChatMessage"] h1,
[data-testid="stChatMessage"] h2,
[data-testid="stChatMessage"] h3,
[data-testid="stChatMessage"] strong {
    color: #172B4D !important;
}

[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] {
    color: #172B4D !important;
}

/* Chat input */
[data-testid="stChatInput"] {
    background: #FFFFFF !important;
    border: 1px solid #B8CADB !important;
    border-radius: 14px !important;
}

[data-testid="stChatInput"] textarea {
    color: #172B4D !important;
    -webkit-text-fill-color: #172B4D !important;
    caret-color: #087EA4 !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #64748B !important;
    -webkit-text-fill-color: #64748B !important;
    opacity: 1 !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #102A43 !important;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] label {
    color: #FFFFFF !important;
}

[data-testid="stSidebar"] .stButton > button {
    background: #FFFFFF !important;
    color: #087EA4 !important;
}

/* Footer */
footer {
    visibility: hidden;
}
/* Fix typing visibility */
[data-testid="stChatInput"] textarea {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    background-color: #FFFFFF !important;
    caret-color: #000000 !important;
    opacity: 1 !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #666666 !important;
    -webkit-text-fill-color: #666666 !important;
    opacity: 1 !important;
}

[data-testid="stChatInput"] textarea:focus {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
}


</style>
""", unsafe_allow_html=True)


# API Client
if not API_KEY:
    st.error(
        "Groq API key not configured. "
        "Please add GROQ_API_KEY in Streamlit Cloud Secrets."
    )
    st.stop()

client = Groq(api_key=API_KEY)


# System Prompt
SYSTEM_PROMPT = """
You are a professional AI Travel Assistant.

Your responsibilities:
1. Suggest travel destinations.
2. Recommend tourist attractions.
3. Create personalized travel itineraries.
4. Provide travel tips and packing suggestions.
5. Suggest transportation and accommodation options.
6. Help users plan trips according to their budget.

IMPORTANT:
- Answer only travel-related questions.
- Politely reject unrelated questions.
- Use clear, simple and friendly language.
- Never invent current prices, availability or opening hours.
- Do not claim to book hotels, tickets or transportation.
- Ask for destination, duration and budget when necessary.
"""


# Session State
if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_prompt" not in st.session_state:
    st.session_state.pending_prompt = None


# Sidebar
with st.sidebar:
    st.markdown("## ✈️ Travel Assistant")
    st.caption("Your AI-powered travel companion")

    st.divider()

    st.markdown("### 🧭 Explore")
    st.write("Discover destinations and plan your next adventure.")

    st.divider()

    st.markdown("### 💡 Travel Planning")
    st.write("Get personalized travel suggestions and itineraries.")

    st.divider()

    if st.button("🗑️ Clear Conversation", use_container_width=True):
        st.session_state.messages = []
        st.session_state.pending_prompt = None
        st.rerun()

    st.divider()
    st.caption("Powered by Python, Streamlit & Groq AI")


# Hero Section
st.markdown("""
<div class="hero">
    <h1>Explore the World 🌍</h1>
    <p>
        Your personal AI travel companion.
        Discover amazing places, plan unforgettable trips
        and explore the world with confidence.
    </p>
</div>
""", unsafe_allow_html=True)


# Popular Destinations
st.markdown(
    '<div class="section-title">🌟 Popular Destinations</div>',
    unsafe_allow_html=True
)

col1, col2, col3, col4 = st.columns(4)

destinations = [
    ("🏝️", "Bali", "Tropical beaches and island adventures"),
    ("🏔️", "Switzerland", "Beautiful mountains and scenic views"),
    ("🕌", "Dubai", "Luxury experiences and modern attractions"),
    ("🌸", "Japan", "Culture, technology and cherry blossoms")
]

for col, destination in zip(
    [col1, col2, col3, col4], destinations
):
    emoji, name, description = destination

    with col:
        st.markdown(f"""
        <div class="destination">
            <div style="font-size:30px">{emoji}</div>
            <h3>{name}</h3>
            <p>{description}</p>
        </div>
        """, unsafe_allow_html=True)


# Features
st.markdown(
    '<div class="section-title">✨ What Can I Help You With?</div>',
    unsafe_allow_html=True
)

f1, f2, f3 = st.columns(3)

features = [
    ("🗺️", "Discover Places",
     "Find amazing destinations and attractions."),
    ("📅", "Plan Your Trip",
     "Generate personalized travel itineraries."),
    ("💰", "Travel Tips",
     "Get budget ideas and useful travel advice.")
]

for col, feature in zip([f1, f2, f3], features):
    emoji, title, description = feature

    with col:
        st.markdown(f"""
        <div class="feature">
            <h4>{emoji} {title}</h4>
            <p>{description}</p>
        </div>
        """, unsafe_allow_html=True)


# Chat Section
st.markdown(
    '<div class="section-title">💬 Chat with Your Travel Assistant</div>',
    unsafe_allow_html=True
)

st.write("Ask anything about your next trip!")

st.markdown("**Try asking:**")

q1, q2, q3 = st.columns(3)

if q1.button("🏖️ Best places in India", use_container_width=True):
    st.session_state.pending_prompt = (
        "Suggest the best tourist destinations in India."
    )
    st.rerun()

if q2.button("📅 Plan a 3-day trip", use_container_width=True):
    st.session_state.pending_prompt = (
        "Create a detailed 3-day travel itinerary."
    )
    st.rerun()

if q3.button("💰 Budget travel tips", use_container_width=True):
    st.session_state.pending_prompt = (
        "Give me useful budget travel tips."
    )
    st.rerun()

st.divider()


# Display Conversation
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# User Input
user_prompt = st.chat_input("Where would you like to travel? 🌍")

if st.session_state.pending_prompt:
    user_prompt = st.session_state.pending_prompt
    st.session_state.pending_prompt = None


# Generate AI Response
if user_prompt:

    st.session_state.messages.append({
        "role": "user",
        "content": user_prompt
    })

    with st.chat_message("user"):
        st.markdown(user_prompt)

    with st.chat_message("assistant"):

        try:
            with st.spinner("Planning your adventure... ✈️"):

                response = client.chat.completions.create(
                    model="openai/gpt-oss-120b",
                    messages=[
                        {
                            "role": "system",
                            "content": SYSTEM_PROMPT
                        },
                        *st.session_state.messages
                    ],
                    temperature=0.3,
                    max_tokens=1024
                )

                answer = response.choices[0].message.content

                st.markdown(answer)

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer
            })

        except Exception as e:
            st.error(f"Something went wrong: {e}")


# Footer
st.divider()

st.markdown("""
<div style="
    text-align:center;
    padding:25px;
    color:#52677D;
">
    <h4 style="color:#1565A8 !important;">
        ✈️ Travel Assistant AI
    </h4>
    Making every journey smarter and easier. 🌍
    <br><br>
    Built with Python | Streamlit | Groq API
</div>
""", unsafe_allow_html=True)
