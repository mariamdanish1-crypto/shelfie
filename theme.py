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
.stApp {
    background:
        radial-gradient(circle at 6% 3%, rgba(139,94,60,0.13), transparent 30%),
        radial-gradient(circle at 98% 22%, rgba(241,230,218,1), transparent 34%),
        radial-gradient(circle at 4% 78%, rgba(241,230,218,0.9), transparent 30%),
        #FBF6F1;
}
.block-container { max-width: 760px; padding-top: 3rem; padding-bottom: 4rem; }
html, body, .stApp, p, label, span, div, input, textarea, button {
    font-family: 'Inter', sans-serif; color: #3B2A2A;
}
h1, h2, h3 { font-family: 'Playfair Display', serif !important; color: #3B2A2A !important; }

/* header card */
.hero { position: relative; overflow: hidden; background: #F1E6DA; border-radius: 24px;
        padding: 2.6rem 2.2rem; margin-bottom: 1.4rem; box-shadow: 0 10px 30px rgba(59,42,42,0.08); }
.hero::before { content: ""; position: absolute; width: 230px; height: 230px; border-radius: 50%;
        background: rgba(139,94,60,0.14); top: -80px; right: -60px; }
.hero::after { content: ""; position: absolute; width: 130px; height: 130px; border-radius: 50%;
        border: 2px solid rgba(139,94,60,0.30); bottom: -45px; right: 80px; }
.hero-title, .hero-tag { position: relative; z-index: 1; }
.hero-title { font-family: 'Playfair Display', serif; font-size: 3.4rem !important; font-weight: 700;
              line-height: 1.05; margin: 0 !important; }
.hero-tag { font-size: 1.15rem !important; color: #8B5E3C; font-weight: 500; margin: 0.5rem 0 0 0 !important; letter-spacing: 0.02em; }

/* 3-step strip */
.steps { display: grid; grid-template-columns: repeat(auto-fit, minmax(160px, 1fr)); gap: 0.9rem; margin-bottom: 1.6rem; }
.step { background: #FBF6F1; border: 1px solid #E3D3C2; border-radius: 20px; padding: 1.2rem 1.1rem;
        box-shadow: 0 6px 18px rgba(59,42,42,0.06); }
.step-icon { width: 46px; height: 46px; border-radius: 50%; background: #F1E6DA; display: flex;
        align-items: center; justify-content: center; margin-bottom: 0.7rem; }
.step-icon svg { width: 24px; height: 24px; stroke: #8B5E3C; fill: none; stroke-width: 1.8;
        stroke-linecap: round; stroke-linejoin: round; }
.step-name { font-family: 'Playfair Display', serif; font-size: 1.3rem !important; font-weight: 700; margin: 0 !important; }
.step-text { font-size: 0.9rem !important; margin: 0.2rem 0 0 0 !important; opacity: 0.8; }
.form-title { font-family: 'Playfair Display', serif; font-size: 1.5rem !important; font-weight: 700; margin: 0.4rem 0 0.2rem 0 !important; }
.dots { text-align: center; color: #8B5E3C; letter-spacing: 0.6em; margin: 2.5rem 0 0.5rem 0; opacity: 0.6; }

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
.result-title { font-family: 'Playfair Display', serif; font-size: 1.7rem !important; font-weight: 700; margin: 2.2rem 0 0.8rem 0 !important; }
.section-label { font-weight: 600; margin: 1.2rem 0 0.4rem 0 !important; }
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
