"""Shelfie: Snap. Caption. Sell."""
import html as h
from urllib.parse import quote

import streamlit as st

import ai
import designer
import theme

st.set_page_config(page_title="Shelfie", page_icon="🛍️", layout="centered")
theme.apply_theme()

S = st.session_state
S.setdefault("step", 1)
S.setdefault("p", {})
S.setdefault("options", None)
S.setdefault("chosen", None)
S.setdefault("posts", None)

CATS = ["Clothing", "Food", "Handmade", "Digital", "Beauty", "Home", "Other"]
PLATFORMS = ["Instagram", "WhatsApp", "Pinterest", "Facebook"]
CURRENCIES = ["PKR", "SAR", "AED", "USD", "GBP", "EUR"]
LANGS = ["English", "Urdu", "Arabic", "Spanish", "French", "Hindi"]
TONES = ["Cozy", "Elegant", "Playful", "Minimal", "Luxury"]
EXAMPLES = {
    "Candle": ("Vanilla Soy Candle", "Home", "200g, hand-poured, warm vanilla and amber"),
    "Handmade bag": ("Macrame Tote Bag", "Handmade", "Cotton rope, handwoven, fits a laptop"),
    "Skincare": ("Rose Face Oil", "Beauty", "30ml, cold-pressed, for dry skin"),
}


def go(step):
    S.step = step


def use_example(key):
    n, c, d = EXAMPLES[key]
    S.p = {**S.p, "name": n, "category": c, "details": d}


def new_post():
    S.p, S.options, S.chosen, S.posts = {}, None, None, None
    S.step = 1


def pick(lst, value, default):
    return lst.index(value) if value in lst else lst.index(default)


st.markdown(
    '<div class="hero"><p class="hero-title">Shelfie</p>'
    '<p class="hero-tag">Snap. Caption. Sell.</p>'
    '<div class="hero-sub">Upload once. Create beautiful product content. Sell everywhere.</div></div>',
    unsafe_allow_html=True,
)

cells = ""
for i, label in enumerate(["Snap", "Caption", "Sell"], 1):
    cls = "done" if i < S.step else "on" if i == S.step else ""
    mark = "&#10003;" if i < S.step else i
    cells += f'<div class="pstep {cls}"><span class="pnum">{mark}</span>{label}</div>'
    if i < 3:
        cells += '<div class="pline"></div>'
st.markdown(f'<div class="progress">{cells}</div>', unsafe_allow_html=True)

p = S.p

# ---------- Step 1: Snap ----------
if S.step == 1:
    with st.container(border=True):
        st.markdown('<p class="form-title">Add your product</p>', unsafe_allow_html=True)
        photo = st.file_uploader("Product photo or PDF", type=["jpg", "jpeg", "png", "pdf"])
        is_pdf = bool(photo) and photo.name.lower().endswith(".pdf")
        page = st.number_input("PDF page to use (1 is the cover)", min_value=1, value=1) if is_pdf else 1
        if p.get("photo") and not photo:
            st.caption("Photo added. Upload another one to replace it.")
        name = st.text_input("Product name", value=p.get("name", ""))
        c1, c2 = st.columns(2)
        category = c1.selectbox("Category", CATS, index=pick(CATS, p.get("category"), "Clothing"))
        platform = c2.selectbox("Post for", PLATFORMS, index=pick(PLATFORMS, p.get("platform"), "Instagram"))
        c3, c4 = st.columns(2)
        price = c3.text_input("Price", value=p.get("price", ""))
        currency = c4.selectbox("Currency", CURRENCIES, index=pick(CURRENCIES, p.get("currency"), "PKR"))
        style = st.selectbox("Photo style", designer.STYLES, index=pick(designer.STYLES, p.get("style"), "Keep original"))
        st.caption("Studio styles work best when the photo has a plain white or light background.")
        sale = st.text_input("Sale offer (for the Sale design)", value=p.get("sale", "20% OFF"))
        details = st.text_area("Details (size, color, material, anything useful)", value=p.get("details", ""))
        language = st.selectbox("Caption language", LANGS, index=pick(LANGS, p.get("language"), "English"))
        if st.button("Next: Caption"):
            if not name.strip():
                st.warning("Add a product name first.")
            else:
                raw = (designer.pdf_page(photo.getvalue(), page) if is_pdf else photo.getvalue()) if photo else p.get("original")
                processed, note = raw, ""
                if raw and style != "Keep original":
                    with st.spinner("Setting up your studio photo..."):
                        processed, ok = designer.studio(raw, style)
                    if not ok:
                        note = "The photo background is not plain, so I kept your photo as it is and placed it on the studio background."
                S.p = dict(name=name.strip(), category=category, platform=platform, price=price,
                           currency=currency, details=details, language=language, sale=sale,
                           photo=processed, original=raw, style=style, note=note,
                           tone=p.get("tone", "Cozy"))
                S.options = None
                go(2)
                st.rerun()

    st.markdown('<p class="section-label">Need inspiration?</p>', unsafe_allow_html=True)
    for col, key in zip(st.columns(3), EXAMPLES):
        col.button(key, key=f"ex_{key}", on_click=use_example, args=(key,))

# ---------- Step 2: Caption ----------
elif S.step == 2:
    with st.container(border=True):
        st.markdown(f'<p class="form-title">{h.escape(p["name"])}</p>', unsafe_allow_html=True)
        st.caption(f'{p["category"]}, for {p["platform"]}, in {p["language"]}')
        if p.get("photo"):
            st.image(p["photo"], width=220)
        if p.get("note"):
            st.info(p["note"])
        tone = st.pills("Tone", TONES, default=p.get("tone", "Cozy")) or "Cozy"
        if st.button("Regenerate" if S.options else "Write my captions"):
            try:
                with st.spinner("Writing your captions..."):
                    small = designer.shrink(p["photo"]) if p.get("photo") else None
                    S.options = ai.make_captions(p, tone, small)
                    p["tone"] = tone
            except Exception as e:
                st.error(f"Something went wrong: {e}")

    for i, o in enumerate(S.options or []):
        badge = '<span class="badge">Best Match</span>' if i == 0 else ""
        st.markdown(
            f'<div class="opt"><p class="opt-title">{h.escape(o["title"])}{badge}</p>'
            f'<p class="opt-text">{h.escape(o["caption"])}</p>'
            f'<p class="opt-tags">{h.escape(" ".join(o["hashtags"]))}</p></div>',
            unsafe_allow_html=True)
        if st.button("Use this caption", key=f"use_{i}"):
            S.chosen, S.posts = o, None
            go(3)
            st.rerun()
    st.button("Back", key="back2", on_click=go, args=(1,))

# ---------- Step 3: Sell ----------
else:
    o = S.chosen
    if S.posts is None:
        price_text = f"{p['price']} {p['currency']}".strip() if p.get("price") else ""
        S.posts = designer.make_all(p["name"], price_text, p.get("photo"),
                                    p.get("details", ""), p["category"], p.get("sale", ""))
    st.markdown('<div class="ready"><span>&#10003;</span>Your designs are ready!</div>', unsafe_allow_html=True)
    for tab, (label, file_name, data) in zip(st.tabs([x[0] for x in S.posts]), S.posts):
        with tab:
            st.image(data, width="stretch")
            st.download_button(f"Download {label}", data, file_name=file_name, mime="image/png", key=f"dl_{label}")
    st.markdown('<p class="section-label">Caption</p>', unsafe_allow_html=True)
    st.code(o["caption"], language=None)
    st.markdown('<p class="section-label">Hashtags</p>', unsafe_allow_html=True)
    st.code(" ".join(o["hashtags"]), language=None)
    st.link_button("Share on WhatsApp", "https://wa.me/?text=" + quote(o["caption"] + "\n\n" + " ".join(o["hashtags"])))
    c1, c2 = st.columns(2)
    c1.button("Back", key="back3", on_click=go, args=(2,))
    c2.button("Make another post", on_click=new_post)

st.markdown('<p class="dots">&#9679; &#9679; &#9679;</p>', unsafe_allow_html=True)
