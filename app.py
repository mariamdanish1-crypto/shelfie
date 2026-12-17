"""Shelfie: Snap. Caption. Sell."""
import streamlit as st

import ai
import designer
import theme

st.set_page_config(page_title="Shelfie", page_icon="🛍️", layout="centered")
theme.apply_theme()

st.markdown('<p class="shelfie-title">Shelfie</p>', unsafe_allow_html=True)
st.markdown('<p class="shelfie-tagline">Snap. Caption. Sell.</p>', unsafe_allow_html=True)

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

if st.button("Make my post"):
    if not name.strip():
        st.warning("Add a product name first.")
    else:
        image_bytes = photo.getvalue() if photo else None
        mime = photo.type if photo else "image/jpeg"
        try:
            with st.spinner("Writing your post..."):
                caption, hashtags = ai.make_caption(
                    name, category, price, currency, details,
                    language, platform, image_bytes, mime)
                post = designer.make_post(name, f"{price} {currency}".strip(), image_bytes)
        except Exception as e:
            st.error(f"Something went wrong: {e}")
        else:
            st.image(post, use_container_width=True)
            st.download_button("Download design", post, file_name="shelfie-post.png", mime="image/png")
            st.markdown('<div class="result-card">', unsafe_allow_html=True)
            st.markdown("**Caption**")
            st.write(caption)
            st.markdown("**Hashtags**")
            st.code(" ".join(hashtags), language=None)
            st.markdown("</div>", unsafe_allow_html=True)
