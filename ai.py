"""Talks to Gemini and gets a caption and hashtags."""
import base64
import json
import os

import requests
import streamlit as st

MODEL = "gemini-3.5-flash-lite"  # if Google changes the name, change it here only


def make_caption(name, category, price, currency, details,
                 language, platform, image_bytes=None, mime="image/jpeg"):
    key = os.environ.get("GEMINI_API_KEY") or st.secrets["GEMINI_API_KEY"]
    url = ("https://generativelanguage.googleapis.com/v1beta/models/"
           f"{MODEL}:generateContent")

    prompt = f"""You write posts for a small seller.
Product: {name}
Category: {category}
Price: {price} {currency}
Details: {details}

Write a {platform} caption in {language}. Warm, clear, 2 to 4 short sentences,
a light call to action. Do not invent facts that are not in the details or photo.
Also give 8 relevant hashtags (each starting with #).
Reply only as JSON: {{"caption": "...", "hashtags": ["#...", "#..."]}}"""

    parts = [{"text": prompt}]
    if image_bytes:
        parts.append({"inline_data": {
            "mime_type": mime,
            "data": base64.b64encode(image_bytes).decode(),
        }})

    body = {
        "contents": [{"parts": parts}],
        "generationConfig": {"responseMimeType": "application/json"},
    }
    r = requests.post(url, json=body, timeout=60,
                      headers={"x-goog-api-key": key})
    if r.status_code != 200:
        # never show the full web address, it can contain secrets
        raise RuntimeError(f"Gemini said {r.status_code}: {r.text[:200]}")
    text = r.json()["candidates"][0]["content"]["parts"][0]["text"]
    data = json.loads(text)
    return data["caption"], data["hashtags"]
