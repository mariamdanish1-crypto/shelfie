"""Shelfie look. Decided once, never edited again."""
import streamlit as st

CREAM = "#FBF6F1"      # background
SAND = "#F1E6DA"       # cards and boxes
CARAMEL = "#8B5E3C"    # buttons and accent
ESPRESSO = "#3B2A2A"   # text
LINE = "#E3D3C2"       # soft borders

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Playfair+Display:wght@600;700&display=swap');

#MainMenu, footer, header { visibility: hidden; }
.stApp { background: #FBF6F1; }
.block-container { max-width: 760px; padding-top: 3rem; padding-bottom: 4rem; }
html, body, .stApp, p, label, span, div, input, textarea, button {
    font-family: 'Inter', sans-serif; color: #3B2A2A;
}
h1, h2, h3 { font-family: 'Playfair Display', serif !important; color: #3B2A2A !important; }

/* header card */
.hero { background: #F1E6DA; border-radius: 24px; padding: 2.4rem 2.2rem; margin-bottom: 1.6rem;
        box-shadow: 0 10px 30px rgba(59,42,42,0.08); }
.hero-title { font-family: 'Playfair Display', serif; font-size: 3.4rem; font-weight: 700;
              line-height: 1.05; margin: 0; }
.hero-tag { font-size: 1.15rem; color: #8B5E3C; font-weight: 500; margin: 0.5rem 0 0 0; letter-spacing: 0.02em; }

/* form card */
[data-testid="stVerticalBlockBorderWrapper"] {
    background: #F1E6DA; border: none !important; border-radius: 24px;
    padding: 0.6rem 0.8rem; box-shadow: 0 10px 30px rgba(59,42,42,0.08);
}
label p { font-weight: 500; font-size: 0.95rem; }
div[data-baseweb="input"], div[data-baseweb="textarea"], div[data-baseweb="select"] > div {
    background: #FBF6F1 !important; border-radius: 12px !important; border: 1px solid #E3D3C2 !important;
}
[data-testid="stFileUploaderDropzone"] {
    background: #FBF6F1; border-radius: 14px; border: 1.5px dashed #8B5E3C;
}

/* buttons */
.stButton > button, .stDownloadButton > button {
    background: #8B5E3C; color: #FFFFFF; border: none; border-radius: 12px;
    padding: 0.7rem 1.8rem; font-weight: 600; box-shadow: 0 6px 16px rgba(139,94,60,0.28);
}
.stButton > button:hover, .stDownloadButton > button:hover { background: #3B2A2A; }
.stButton > button p, .stDownloadButton > button p { color: #FFFFFF; }

/* result */
.result-title { font-family: 'Playfair Display', serif; font-size: 1.7rem; font-weight: 700; margin: 2.2rem 0 0.8rem 0; }
.section-label { font-weight: 600; margin: 1.2rem 0 0.4rem 0; }
[data-testid="stImage"] img { border-radius: 20px; box-shadow: 0 14px 36px rgba(59,42,42,0.16); }
[data-testid="stCode"] pre, [data-testid="stCode"] code {
    white-space: pre-wrap !important; word-break: break-word;
    background: #F1E6DA !important; color: #3B2A2A !important;
    font-family: 'Inter', sans-serif !important; font-size: 1rem; line-height: 1.6;
}
[data-testid="stCode"] { border-radius: 14px; overflow: hidden; }
</style>
"""


def apply_theme():
    st.markdown(CSS, unsafe_allow_html=True)
