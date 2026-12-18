"""Turns one product photo into five Shelfie designs. The whole photo always fits."""
import io
import os

from PIL import Image, ImageDraw, ImageFont, ImageOps

import theme

HERE = os.path.dirname(os.path.abspath(__file__))
CREAM, SAND, CARAMEL, ESPRESSO, WHITE = theme.CREAM, theme.SAND, theme.CARAMEL, theme.ESPRESSO, "#FFFFFF"


def _font(file_name, weight, size):
    try:
        font = ImageFont.truetype(os.path.join(HERE, "fonts", file_name), size)
        font.set_variation_by_name(weight)
        return font
    except Exception:
        return ImageFont.load_default(size)


def _serif(size):
    return _font("PlayfairDisplay.ttf", "Bold", size)


def _sans(size, weight="Regular"):
    return _font("Inter.ttf", weight, size)


def _open(image_bytes):
    """Open a photo, fix phone rotation, and remove transparency."""
    photo = ImageOps.exif_transpose(Image.open(io.BytesIO(image_bytes))).convert("RGBA")
    base = Image.new("RGBA", photo.size, CREAM)
    base.alpha_composite(photo)
    return base.convert("RGB")


def shrink(image_bytes, longest=1024):
    """Smaller copy for the AI, so replies come back faster."""
    photo = _open(image_bytes)
    photo.thumbnail((longest, longest))
    out = io.BytesIO()
    photo.save(out, format="JPEG", quality=88)
    return out.getvalue()


def _fit(draw, text, make_font, start, max_w, low=34):
    size = start
    while size > low:
        font = make_font(size)
        if draw.textlength(text, font=font) <= max_w:
            return font
        size -= 4
    return make_font(low)


def _frame(img, box, fill, photo_bytes):
    draw = ImageDraw.Draw(img)
    draw.rounded_rectangle(box, 30, fill=fill)
    if photo_bytes:
        photo = _open(photo_bytes)
        photo.thumbnail((box[2] - box[0] - 40, box[3] - box[1] - 40))
        mask = Image.new("L", photo.size, 0)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, *photo.size), 20, fill=255)
        x = box[0] + (box[2] - box[0] - photo.width) // 2
        y = box[1] + (box[3] - box[1] - photo.height) // 2
        img.paste(photo, (x, y), mask)


def _pill(draw, x, y, text, font, fill, color, center=None):
    w = draw.textlength(text, font=font)
    if center:
        x = center - (w + 64) / 2
    draw.rounded_rectangle((x, y, x + w + 64, y + 84), 42, fill=fill)
    draw.text((x + 32, y + 12), text, font=font, fill=color)


def _border(draw, w, h, color=CARAMEL):
    draw.rounded_rectangle((36, 36, w - 36, h - 36), 36, outline=color, width=3)


def _wrap(draw, text, font, max_w, lines=3):
    out, line = [], ""
    for word in text.split():
        trial = (line + " " + word).strip()
        if draw.textlength(trial, font=font) <= max_w:
            line = trial
        else:
            out.append(line)
            line = word
    out.append(line)
    return out[:lines]


def _png(img):
    out = io.BytesIO()
    img.save(out, format="PNG")
    return out.getvalue()


def _post(name, price, photo):
    img = Image.new("RGB", (1080, 1080), CREAM)
    d = ImageDraw.Draw(img)
    _border(d, 1080, 1080)
    _frame(img, (90, 90, 990, 690), SAND, photo)
    d.text((90, 725), name, font=_fit(d, name, _serif, 84, 900, 36), fill=ESPRESSO)
    if price:
        _pill(d, 90, 855, price, _sans(46, "SemiBold"), CARAMEL, WHITE)
    d.text((990, 985), "Made with Shelfie", font=_sans(28), fill=CARAMEL, anchor="ra")
    return _png(img)


def _story(name, price, photo):
    img = Image.new("RGB", (1080, 1920), CREAM)
    d = ImageDraw.Draw(img)
    _border(d, 1080, 1920)
    _frame(img, (90, 130, 990, 1330), SAND, photo)
    d.text((540, 1400), name, font=_fit(d, name, _serif, 96, 900, 40), fill=ESPRESSO, anchor="ma")
    if price:
        _pill(d, 0, 1560, price, _sans(52, "SemiBold"), CARAMEL, WHITE, center=540)
    d.text((540, 1800), "Made with Shelfie", font=_sans(30), fill=CARAMEL, anchor="ma")
    return _png(img)


def _whatsapp(name, price, photo):
    img = Image.new("RGB", (1080, 1350), CREAM)
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, 1080, 170), fill=CARAMEL)
    d.text((540, 40), "Now available", font=_serif(74), fill=CREAM, anchor="ma")
    _frame(img, (90, 220, 990, 880), SAND, photo)
    d.text((90, 915), name, font=_fit(d, name, _serif, 84, 900, 36), fill=ESPRESSO)
    if price:
        _pill(d, 90, 1035, price, _sans(46, "SemiBold"), CARAMEL, WHITE)
    d.rectangle((0, 1190, 1080, 1350), fill=CARAMEL)
    d.text((540, 1245), "Message us to order", font=_sans(46, "SemiBold"), fill=CREAM, anchor="ma")
    return _png(img)


def _catalogue(name, price, photo, details, category):
    img = Image.new("RGB", (1080, 1080), CREAM)
    d = ImageDraw.Draw(img)
    _border(d, 1080, 1080)
    d.text((90, 78), category.upper(), font=_sans(28, "SemiBold"), fill=CARAMEL)
    _frame(img, (90, 130, 990, 650), SAND, photo)
    d.text((90, 680), name, font=_fit(d, name, _serif, 70, 900, 36), fill=ESPRESSO)
    body = _sans(34)
    for i, line in enumerate(_wrap(d, details or "", body, 900, 3) if details else []):
        d.text((90, 780 + i * 48), line, font=body, fill=ESPRESSO)
    d.line((90, 940, 990, 940), fill=SAND, width=4)
    if price:
        d.text((90, 965), price, font=_sans(52, "SemiBold"), fill=CARAMEL)
    d.text((990, 985), "Made with Shelfie", font=_sans(26), fill=CARAMEL, anchor="ra")
    return _png(img)


def _sale(name, price, photo, sale_text):
    img = Image.new("RGB", (1080, 1080), CARAMEL)
    d = ImageDraw.Draw(img)
    d.text((90, 50), "SALE", font=_serif(140), fill=CREAM)
    if sale_text:
        font = _sans(54, "SemiBold")
        w = d.textlength(sale_text, font=font)
        d.rounded_rectangle((990 - w - 64, 100, 990, 188), 44, fill=CREAM)
        d.text((990 - w - 32, 114), sale_text, font=font, fill=ESPRESSO)
    _frame(img, (90, 250, 990, 760), CREAM, photo)
    d.text((90, 790), name, font=_fit(d, name, _serif, 76, 900, 36), fill=CREAM)
    if price:
        _pill(d, 90, 905, price, _sans(46, "SemiBold"), CREAM, CARAMEL)
    d.text((990, 1010), "Made with Shelfie", font=_sans(26), fill=CREAM, anchor="ra")
    return _png(img)


def make_all(name, price, photo, details="", category="", sale_text=""):
    """Returns a list of (label, file name, PNG bytes)."""
    return [
        ("Post", "shelfie-post.png", _post(name, price, photo)),
        ("Story", "shelfie-story.png", _story(name, price, photo)),
        ("WhatsApp", "shelfie-whatsapp.png", _whatsapp(name, price, photo)),
        ("Catalogue", "shelfie-catalogue.png", _catalogue(name, price, photo, details, category)),
        ("Sale", "shelfie-sale.png", _sale(name, price, photo, sale_text)),
    ]
