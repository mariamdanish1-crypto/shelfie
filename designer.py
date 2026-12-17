"""Puts the product into a Shelfie post design (1080 x 1080). The whole photo always fits."""
import io
import os

from PIL import Image, ImageDraw, ImageFont, ImageOps

import theme

SIZE = 1080
HERE = os.path.dirname(os.path.abspath(__file__))


def _font(file_name, weight, size):
    path = os.path.join(HERE, "fonts", file_name)
    try:
        font = ImageFont.truetype(path, size)
        font.set_variation_by_name(weight)
        return font
    except Exception:
        return ImageFont.load_default(size)


def _open(image_bytes):
    """Open a photo, fix phone rotation, and remove transparency."""
    photo = ImageOps.exif_transpose(Image.open(io.BytesIO(image_bytes))).convert("RGBA")
    base = Image.new("RGBA", photo.size, theme.CREAM)
    base.alpha_composite(photo)
    return base.convert("RGB")


def shrink(image_bytes, longest=1024):
    """Smaller copy for the AI, so replies come back faster."""
    photo = _open(image_bytes)
    photo.thumbnail((longest, longest))
    out = io.BytesIO()
    photo.save(out, format="JPEG", quality=88)
    return out.getvalue()


def make_post(name, price_text, image_bytes=None):
    img = Image.new("RGB", (SIZE, SIZE), theme.CREAM)
    draw = ImageDraw.Draw(img)

    # thin brand border
    draw.rounded_rectangle((36, 36, SIZE - 36, SIZE - 36), 36, outline=theme.CARAMEL, width=3)

    # photo frame: the whole photo fits inside, nothing is cut
    frame = (90, 90, SIZE - 90, 690)
    draw.rounded_rectangle(frame, 30, fill=theme.SAND)
    if image_bytes:
        photo = _open(image_bytes)
        max_w, max_h = frame[2] - frame[0] - 40, frame[3] - frame[1] - 40
        photo.thumbnail((max_w, max_h))
        mask = Image.new("L", photo.size, 0)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, *photo.size), 20, fill=255)
        x = frame[0] + (frame[2] - frame[0] - photo.width) // 2
        y = frame[1] + (frame[3] - frame[1] - photo.height) // 2
        img.paste(photo, (x, y), mask)

    # name
    size = 84
    while size > 36:
        name_font = _font("PlayfairDisplay.ttf", "Bold", size)
        if draw.textlength(name, font=name_font) <= SIZE - 180:
            break
        size -= 4
    draw.text((90, 725), name, font=name_font, fill=theme.ESPRESSO)

    # price badge
    if price_text:
        price_font = _font("Inter.ttf", "SemiBold", 46)
        w = draw.textlength(price_text, font=price_font)
        draw.rounded_rectangle((90, 855, 90 + w + 64, 855 + 84), 42, fill=theme.CARAMEL)
        draw.text((122, 868), price_text, font=price_font, fill="#FFFFFF")

    # footer
    small = _font("Inter.ttf", "Regular", 28)
    draw.text((SIZE - 90, 985), "Made with Shelfie", font=small, fill=theme.CARAMEL, anchor="ra")

    out = io.BytesIO()
    img.save(out, format="PNG")
    return out.getvalue()
