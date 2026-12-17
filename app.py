"""Shelfie: Snap. Caption. Sell."""
import streamlit as st

import ai
import designer
import theme

st.set_page_config(page_title="Shelfie", page_icon="🛍️", layout="centered")
theme.apply_theme()

st.markdown(
    '<div class="hero"><p class="hero-title">Shelfie</p>'
    '<p class="hero-tag">Snap. Caption. Sell.</p></div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="steps">'
    '<div class="step"><div class="step-icon"><svg viewBox="0 0 24 24"><path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/></svg></div>'
    '<p class="step-name">Snap</p><p class="step-text">Add a photo of your product.</p></div>'
    '<div class="step"><div class="step-icon"><svg viewBox="0 0 24 24"><path d="M12 3l1.8 4.7L18.5 9.5l-4.7 1.8L12 16l-1.8-4.7L5.5 9.5l4.7-1.8z"/><path d="M18 15l.8 2.2L21 18l-2.2.8L18 21l-.8-2.2L15 18l2.2-.8z"/></svg></div>'
    '<p class="step-name">Caption</p><p class="step-text">AI writes the words for you.</p></div>'
    '<div class="step"><div class="step-icon"><svg viewBox="0 0 24 24"><path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="8.5" r="1.3"/></svg></div>'
    '<p class="step-name">Sell</p><p class="step-text">Post your ready design.</p></div>'
    '</div>',
    unsafe_allow_html=True,
)

with st.container(border=True):
    st.markdown('<p class="form-title">Add your product</p>', unsafe_allow_html=True)
    photo = st.file_uploader("Product photo", type=["jpg", "jpeg", "png"])
    name = st.text_input("Product name")

    col1, col2 = st.columns(2)
    category = col1.selectbox("Category", ["Clothing", "Food", "Handmade", "Digital", "Beauty", "Home", "Other"])
    platform = col2.selectbox("Post for", ["Instagram", "WhatsApp", "Pinterest", "Facebook"])

    col3, col4 = st.columns(2)
    price = col3.text_input("Price")
    currency = col4.selectbox("Currency", ["PKR", "SAR", "AED", "USD", "GBP", "EUR"])

    details = st.text_area("Details (size, color, material, anything useful)")
    language = st.selectbox("Caption language", ["English", "Urdu", "Arabic", "Spanish", "French", "Hindi"])

    make = st.button("Make my post")

if make:
    if not name.strip():
        st.warning("Add a product name first.")
    else:
        raw = photo.getvalue() if photo else None
        try:
            with st.spinner("Writing your post..."):
                small = designer.shrink(raw) if raw else None
                caption, hashtags = ai.make_caption(
                    name, category, price, currency, details,
                    language, platform, small, "image/jpeg")
                post = designer.make_post(name, f"{price} {currency}".strip() if price else "", raw)
        except Exception as e:
            st.error(f"Something went wrong: {e}")
        else:
            st.markdown('<p class="result-title">Your post is ready</p>', unsafe_allow_html=True)
            st.image(post, use_container_width=True)
            st.download_button("Download design", post, file_name="shelfie-post.png", mime="image/png")
            st.markdown('<p class="section-label">Caption</p>', unsafe_allow_html=True)
            st.code(caption, language=None)
            st.markdown('<p class="section-label">Hashtags</p>', unsafe_allow_html=True)
            st.code(" ".join(hashtags), language=None)

st.markdown('<p class="dots">&#9679; &#9679; &#9679;</p>', unsafe_allow_html=True)
