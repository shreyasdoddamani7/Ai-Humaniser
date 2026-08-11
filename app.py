"""
AI Text Humaniser
------------------
A single-file Streamlit app that rewrites AI-sounding text into natural,
human-like text using the Google Gemini API.

SETUP:
1. Install dependencies:
   pip install streamlit google-generativeai python-dotenv

2. Create a .env file in the SAME folder as this script with:
   GEMINI_API_KEY=your_api_key_here

3. Run:
   streamlit run humaniser_app.py
"""

import os
import time
import streamlit as st
from dotenv import load_dotenv

# ---------------------------------------------------------------------------
# Setup
# ---------------------------------------------------------------------------
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

st.set_page_config(
    page_title="Humanise • AI Text Humaniser",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ---------------------------------------------------------------------------
# Custom CSS — dark, modern, gradient-accented UI
# ---------------------------------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"]  {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background: radial-gradient(circle at 15% 10%, #1b1030 0%, #0d0817 45%, #08060f 100%);
        color: #EDEBF7;
    }

    /* Hide default streamlit chrome */
    #MainMenu, footer, header {visibility: hidden;}

    .block-container {
        padding-top: 2.2rem;
        max-width: 1180px;
    }

    /* Header */
    .app-title {
        font-size: 2.6rem;
        font-weight: 800;
        letter-spacing: -0.03em;
        background: linear-gradient(90deg, #B37CFF 0%, #7C9CFF 50%, #6EE7C0 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.1rem;
    }
    .app-subtitle {
        color: #A9A3C2;
        font-size: 1.02rem;
        margin-bottom: 1.6rem;
    }

    /* Cards */
    .glass-card {
        background: rgba(255, 255, 255, 0.035);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 18px;
        padding: 1.3rem 1.4rem;
        backdrop-filter: blur(6px);
        box-shadow: 0 8px 30px rgba(0,0,0,0.25);
    }

    .panel-label {
        font-weight: 600;
        font-size: 0.92rem;
        color: #C9C3E8;
        margin-bottom: 0.5rem;
        display: flex;
        align-items: center;
        gap: 0.4rem;
    }

    /* Text areas */
    .stTextArea textarea {
        background: rgba(255,255,255,0.03) !important;
        border: 1px solid rgba(255,255,255,0.09) !important;
        border-radius: 14px !important;
        color: #F1EFFB !important;
        font-size: 0.98rem !important;
        line-height: 1.55 !important;
    }
    .stTextArea textarea:focus {
        border: 1px solid #9C7BFF !important;
        box-shadow: 0 0 0 3px rgba(156,123,255,0.15) !important;
    }

    /* Buttons */
    .stButton > button {
        background: linear-gradient(90deg, #8B5CF6 0%, #6366F1 100%);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 0.65rem 1.4rem;
        font-weight: 600;
        font-size: 0.98rem;
        transition: all 0.2s ease;
        box-shadow: 0 4px 18px rgba(139, 92, 246, 0.35);
    }
    .stButton > button:hover {
        transform: translateY(-1px);
        box-shadow: 0 6px 22px rgba(139, 92, 246, 0.5);
    }

    /* Select / slider labels */
    .stSelectbox label, .stSlider label {
        color: #C9C3E8 !important;
        font-weight: 500 !important;
    }

    /* Metrics row */
    .metric-pill {
        background: rgba(255,255,255,0.04);
        border: 1px solid rgba(255,255,255,0.08);
        border-radius: 12px;
        padding: 0.55rem 1rem;
        font-size: 0.85rem;
        color: #B7B0DA;
        display: inline-block;
        margin-right: 0.5rem;
    }

    .footer-note {
        text-align: center;
        color: #6F6890;
        font-size: 0.82rem;
        margin-top: 2.5rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# Header
# ---------------------------------------------------------------------------
st.markdown('<div class="app-title">✨ AI Text Humaniser</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="app-subtitle">Paste AI-generated text and turn it into natural, '
    'human-sounding writing — powered by Gemini.</div>',
    unsafe_allow_html=True,
)

if not API_KEY:
    st.error(
        "⚠️ **GEMINI_API_KEY not found.** Make sure a `.env` file with "
        "`GEMINI_API_KEY=your_key_here` is in the same folder as this script."
    )
    st.stop()

try:
    import google.generativeai as genai

    genai.configure(api_key=API_KEY)
except Exception as e:
    st.error(f"Failed to configure Gemini SDK: {e}")
    st.stop()

# ---------------------------------------------------------------------------
# Controls row
# ---------------------------------------------------------------------------
col_a, col_b, col_c = st.columns([1.3, 1, 1])

with col_a:
    tone = st.selectbox(
        "Tone",
        ["Casual", "Professional", "Friendly", "Academic", "Conversational", "Witty"],
        index=0,
    )
with col_b:
    strength = st.slider("Rewrite strength", 1, 5, 3, help="1 = light touch, 5 = heavy rewrite")
with col_c:
    model_choice = st.selectbox("Model", ["gemini-3.5-flash", "gemini-2.5-flash", "gemini-2.5-pro"], index=0)

st.write("")

# ---------------------------------------------------------------------------
# Input / Output panels
# ---------------------------------------------------------------------------
left, right = st.columns(2, gap="large")

with left:
    st.markdown('<div class="panel-label">📝 AI-generated text</div>', unsafe_allow_html=True)
    input_text = st.text_area(
        "input",
        height=340,
        placeholder="Paste your AI-generated text here...",
        label_visibility="collapsed",
    )
    word_count = len(input_text.split()) if input_text else 0
    st.markdown(f'<span class="metric-pill">{word_count} words</span>', unsafe_allow_html=True)

    st.write("")
    humanise_clicked = st.button("✨ Humanise Text", use_container_width=True)

with right:
    st.markdown('<div class="panel-label">🙂 Humanised result</div>', unsafe_allow_html=True)
    output_placeholder = st.empty()
    if "output_text" not in st.session_state:
        st.session_state.output_text = ""

    if "temp_result" in st.session_state:
        st.session_state.output_text = st.session_state.temp_result
        del st.session_state.temp_result

    output_placeholder.text_area(
        "output",
        height=340,
        label_visibility="collapsed",
        key="output_text",
    )

    if st.session_state.output_text:
        out_words = len(st.session_state.output_text.split())
        st.markdown(f'<span class="metric-pill">{out_words} words</span>', unsafe_allow_html=True)
        st.download_button(
            "⬇️ Download as .txt",
            st.session_state.output_text,
            file_name="humanised_text.txt",
            use_container_width=True,
        )

# ---------------------------------------------------------------------------
# Prompt construction
# ---------------------------------------------------------------------------
STRENGTH_DESCRIPTIONS = {
    1: "Make only minor tweaks — fix stiff phrasing but keep sentence structure close to the original.",
    2: "Make light edits — smooth out robotic phrasing and vary sentence length slightly.",
    3: "Moderately rewrite — restructure some sentences, vary rhythm, add natural imperfections.",
    4: "Substantially rewrite — change sentence structure freely, add personality and natural flow.",
    5: "Heavily rewrite — feel free to fully restructure paragraphs, add colloquialisms, contractions, and a distinct human voice.",
}


def build_prompt(text: str, tone: str, strength: int) -> str:
    return f"""You are an expert editor who rewrites AI-generated text so it reads as if written naturally by a human.

Rewrite the text below following these rules:
- Tone: {tone}
- Rewrite intensity: {STRENGTH_DESCRIPTIONS[strength]}
- Remove robotic, repetitive, or overly formal AI patterns (e.g. "Furthermore", "In conclusion", "It is important to note").
- Vary sentence length and rhythm naturally — mix short punchy sentences with longer ones.
- Use contractions where natural (it's, don't, you're) if tone allows.
- Avoid sounding like a template or listicle unless the original was clearly meant to be one.
- Preserve the original meaning, facts, and intent — do not add new claims.
- Do not add commentary, explanations, or headers. Return ONLY the rewritten text.

Text to rewrite:
\"\"\"
{text}
\"\"\"
"""


# ---------------------------------------------------------------------------
# Generation
# ---------------------------------------------------------------------------
if humanise_clicked:
    if not input_text or not input_text.strip():
        st.warning("Please paste some text first.")
    else:
        with st.spinner("Humanising your text..."):
            try:
                model = genai.GenerativeModel(model_choice)
                prompt = build_prompt(input_text.strip(), tone, strength)

                response = model.generate_content(
                    prompt,
                    generation_config=genai.types.GenerationConfig(
                        temperature=0.6 + (strength * 0.06),
                        max_output_tokens=2048,
                    ),
                )

                result = (response.text or "").strip()
                st.session_state.temp_result = result
                st.rerun()

            except Exception as e:
                st.error(f"Something went wrong while calling Gemini: {e}")

st.markdown(
    '<div class="footer-note">Built with Streamlit + Gemini API · Your text is sent to Google\'s Gemini API for processing.</div>',
    unsafe_allow_html=True,
)