"""Puts the product into a Shelfie post design (1080 x 1080)."""
import io
import os

from PIL import Image, ImageDraw, ImageFont, ImageOps

import theme

SIZE = 1080
HERE = os.path.dirname(os.path.abspath(__file__))


def _font(file_name, size):
    """Use our font from fonts/ if it is there, otherwise a safe fallback."""
    for path in (
        os.path.join(HERE, "fonts", file_name),
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ):
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default(size)


def _fit(draw, text, font_file, start, max_width):
    size = start
    while size > 28:
        font = _font(font_file, size)
        if draw.textlength(text, font=font) <= max_width:
            return font
        size -= 4
    return _font(font_file, 28)


def make_post(name, price_text, image_bytes=None):
    img = Image.new("RGB", (SIZE, SIZE), theme.CREAM)
    draw = ImageDraw.Draw(img)

    # photo area
    box = (90, 90, SIZE - 90, 640)
    if image_bytes:
        photo = Image.open(io.BytesIO(image_bytes)).convert("RGB")
        photo = ImageOps.fit(photo, (box[2] - box[0], box[3] - box[1]))
        mask = Image.new("L", photo.size, 0)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, *photo.size), 28, fill=255)
        img.paste(photo, box[:2], mask)
    else:
        draw.rounded_rectangle(box, 28, fill=theme.SAND)

    # name and price
    name_font = _fit(draw, name, "PlayfairDisplay-Bold.ttf", 84, SIZE - 180)
    draw.text((90, 685), name, font=name_font, fill=theme.ESPRESSO)

    price_font = _font("Inter-SemiBold.ttf", 56)
    draw.text((90, 810), price_text, font=price_font, fill=theme.CARAMEL)

    # footer
    small = _font("Inter-Regular.ttf", 32)
    draw.line((90, 945, SIZE - 90, 945), fill=theme.SAND, width=4)
    draw.text((90, 975), "Made with Shelfie", font=small, fill=theme.CARAMEL)

    out = io.BytesIO()
    img.save(out, format="PNG")
    return out.getvalue()
