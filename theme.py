"""Shelfie look. Decided once, never edited again."""
import streamlit as st

CREAM = "#FBF6F1"      # background
SAND = "#F1E6DA"       # cards and boxes
CARAMEL = "#8B5E3C"    # buttons and accent
ESPRESSO = "#3B2A2A"   # text

HEADING_FONT = "Playfair Display"
BODY_FONT = "Inter"

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Playfair+Display:wght@600;700&display=swap');

.stApp { background: #FBF6F1; }
html, body, .stApp, p, label, span, div, input, textarea {
    font-family: 'Inter', sans-serif; color: #3B2A2A;
}
h1, h2, h3 { font-family: 'Playfair Display', serif !important; color: #3B2A2A !important; }

.shelfie-title { font-family: 'Playfair Display', serif; font-size: 3rem; font-weight: 700; margin: 0; }
.shelfie-tagline { font-size: 1.1rem; color: #8B5E3C; margin: 0 0 1.5rem 0; }

div[data-baseweb="input"], div[data-baseweb="textarea"], div[data-baseweb="select"] > div {
    background: #F1E6DA !important; border-radius: 10px !important; border: none !important;
}
[data-testid="stFileUploaderDropzone"] { background: #F1E6DA; border-radius: 12px; border: 1px dashed #8B5E3C; }

.stButton > button, .stDownloadButton > button {
    background: #8B5E3C; color: #FFFFFF; border: none; border-radius: 10px;
    padding: 0.6rem 1.6rem; font-weight: 600;
}
.stButton > button:hover, .stDownloadButton > button:hover { background: #3B2A2A; color: #FFFFFF; }
.stButton > button p, .stDownloadButton > button p { color: #FFFFFF; }

.result-card { background: #F1E6DA; border-radius: 14px; padding: 1.2rem 1.4rem; margin-top: 1rem; }
</style>
"""


def apply_theme():
    st.markdown(CSS, unsafe_allow_html=True)
