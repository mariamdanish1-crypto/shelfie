# Shelfie

**Snap. Caption. Sell.**

Shelfie helps small sellers turn a product photo into a ready-to-post caption and design in seconds. It works for any seller, in any language.

## How it works
1. Add a product photo and a few details.
2. Gemini writes the caption and hashtags.
3. Pillow puts the product into a Shelfie design.
4. Download the design and copy the caption.

## Files
- `app.py` is the main page
- `theme.py` holds the colors and fonts
- `ai.py` talks to Gemini
- `designer.py` makes the post design
- `fonts/` holds the font files (optional)

## Run it
Add `GEMINI_API_KEY` in Streamlit Secrets, then deploy `app.py`.
https://shelfie-4t1f.onrender.com
