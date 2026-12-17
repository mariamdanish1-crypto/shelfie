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

with st.container(border=True):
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
