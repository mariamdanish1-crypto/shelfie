"""Talks to Gemini and gets three caption choices."""
import base64
import json
import os

import requests
import streamlit as st

MODEL = "gemini-3.5-flash-lite"  # if Google changes the name, change it here only


def make_captions(p, tone, image_bytes=None):
    key = os.environ.get("GEMINI_API_KEY") or st.secrets["GEMINI_API_KEY"]
    url = ("https://generativelanguage.googleapis.com/v1beta/models/"
           f"{MODEL}:generateContent")

    prompt = f"""You write posts for a small seller.
Product: {p['name']}
Category: {p['category']}
Price: {p['price']} {p['currency']}
Details: {p['details']}
Tone: {tone}

Write 3 different {p['platform']} captions in {p['language']}, each with a different angle.
Each one has a short catchy title (max 6 words), a caption of 2 to 4 short sentences
with a light call to action, and 5 relevant hashtags starting with #.
Do not invent facts that are not in the details or photo. The first one is the best match.
Reply only as JSON: {{"options": [{{"title": "...", "caption": "...", "hashtags": ["#..."]}}]}}"""

    parts = [{"text": prompt}]
    if image_bytes:
        parts.append({"inline_data": {
            "mime_type": "image/jpeg",
            "data": base64.b64encode(image_bytes).decode(),
        }})

    body = {
        "contents": [{"parts": parts}],
        "generationConfig": {"responseMimeType": "application/json"},
    }
    r = requests.post(url, json=body, timeout=60, headers={"x-goog-api-key": key})
    if r.status_code != 200:
        # never show the full web address, it can contain secrets
        raise RuntimeError(f"Gemini said {r.status_code}: {r.text[:200]}")
    text = r.json()["candidates"][0]["content"]["parts"][0]["text"]
    return json.loads(text)["options"][:3]
