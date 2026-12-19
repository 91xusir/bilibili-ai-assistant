# -*- coding: utf-8 -*-
"""Generate Chrome Web Store graphics for Bilibili AI 视频助手.

Outputs (all RGB, no alpha):
  store-assets/icon-128.png             128x128 store icon
  store-assets/screenshot-1-1280x800.png 1280x800 screenshot
  store-assets/promo-small-440x280.png   440x280 optional promo tile
"""
from pathlib import Path
import math
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

PROJECT = Path(r"C:\Users\chiro\Desktop\bilibili-ai-assistant")
_HERE = Path(__file__).resolve().parent
OUT = _HERE if _HERE.name == "store-assets" else _HERE / "store-assets"
OUT.mkdir(parents=True, exist_ok=True)

MSYH = r"C:\Windows\Fonts\msyh.ttc"
MSYHB = r"C:\Windows\Fonts\msyhbd.ttc"
SEG = r"C:\Windows\Fonts\segoeuib.ttf"


def font(path: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, size, index=0)


def rounded_mask(size, radius):
    m = Image.new("L", size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, size[0] - 1, size[1] - 1), radius=radius, fill=255)
    return m


def lerp(a, b, t):
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))


def gradient(size, top, bottom):
    w, h = size
    img = Image.new("RGB", size, top)
    px = img.load()
    for y in range(h):
        c = lerp(top, bottom, y / max(1, h - 1))
        for x in range(w):
            px[x, y] = c
    return img


def radial_glow(canvas: Image.Image, center, radius, color, strength=1.0):
    """Additive soft glow on an RGB canvas."""
    w, h = canvas.size
    glow = Image.new("RGB", canvas.size, (0, 0, 0))
    d = ImageDraw.Draw(glow)
    steps = 36
    for i in range(steps, 0, -1):
        t = i / steps
        r = int(radius * t)
        a = (1 - t) ** 2
        c = tuple(int(v * a * strength) for v in color)
        d.ellipse((center[0] - r, center[1] - r, center[0] + r, center[1] + r), fill=c)
    glow = glow.filter(ImageFilter.GaussianBlur(radius * 0.12))
    return ImageChops.add(canvas, glow)


# ---------------------------------------------------------------- icon
def make_icon():
    S = 512  # supersampled 4x
    # transparent outside rounded square
    base = gradient((S, S), (26, 36, 58), (10, 15, 28)).convert("RGBA")
    base = radial_glow(base.convert("RGB"), (S * 0.72, S * 0.26), S * 0.62, (28, 132, 150), 0.75).convert("RGBA")
    base.putalpha(rounded_mask((S, S), 112))

    d = ImageDraw.Draw(base, "RGBA")
    # play button card (teal rounded square w/ gradient)
    card = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    cd = ImageDraw.Draw(card)
    # vertical-ish teal gradient card
    for y in range(132, 384):
        t = (y - 132) / 252
        c = lerp((34, 211, 199), (14, 150, 170), t)
        cd.line((116, y, 318, y), fill=c + (255,))
    # mask card rounded corners
    cm = Image.new("L", (S, S), 0)
    ImageDraw.Draw(cm).rounded_rectangle((116, 132, 318, 384), radius=62, fill=255)
    base.paste(card, (0, 0), cm)

    # white play triangle inside card
    d = ImageDraw.Draw(base, "RGBA")
    d.polygon([(178, 190), (178, 326), (286, 258)], fill=(250, 252, 255, 255))

    # AI sparkle badge at top right (own mark, no brand logo)
    cx, cy = 398, 132
    spark = []
    for i in range(8):
        ang = math.pi / 4 * i - math.pi / 2
        r = 60 if i % 2 == 0 else 15
        spark.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    # soft shadow
    sh = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(sh).polygon([(x + 2, y + 8) for x, y in spark], fill=(0, 0, 0, 110))
    sh = sh.filter(ImageFilter.GaussianBlur(8))
    base = Image.alpha_composite(base, sh)
    d = ImageDraw.Draw(base, "RGBA")
    d.polygon(spark, fill=(255, 244, 196, 255))
    # little secondary sparkle
    cx2, cy2 = 348, 84
    sp2 = []
    for i in range(8):
        ang = math.pi / 4 * i - math.pi / 2
        r = 26 if i % 2 == 0 else 7
        spark2 = (cx2 + r * math.cos(ang), cy2 + r * math.sin(ang))
        sp2.append(spark2)
    d.polygon(sp2, fill=(255, 226, 146, 235))

    # subtle inner border
    d.rounded_rectangle((6, 6, S - 7, S - 7), radius=108, outline=(255, 255, 255, 26), width=5)

    img = base.resize((128, 128), Image.Resampling.LANCZOS)
    out = Image.new("RGBA", (128, 128), (0, 0, 0, 0))
    out.alpha_composite(img)
    # flatten onto white? Store icon may keep transparency; flattening loses rounded corners.
    # PNG with alpha is fine for the store icon; RGB data is opaque.
    out.save(OUT / "icon-128.png", optimize=True)
    # also a flat RGB copy for preview / manifest use
    flat = Image.new("RGB", (128, 128), (13, 19, 33))
    flat.paste(out, (0, 0), out)
    flat.save(OUT / "icon-128-flat.png", optimize=True)
    print("icon", out.size, out.mode)


# ---------------------------------------------------------------- helpers for cards
def rounded_paste(canvas: Image.Image, src: Image.Image, xy, radius: int, border=None, shadow=True):
    w, h = src.size
    if shadow:
        sh = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle((xy[0] + 4, xy[1] + 18, xy[0] + w + 4, xy[1] + h + 18), radius=radius, fill=(0, 0, 0, 170))
        sh = sh.filter(ImageFilter.GaussianBlur(28))
        canvas.alpha_composite(sh)
    layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    layer.paste(src.convert("RGBA"), xy, rounded_mask((w, h), radius))
    canvas.alpha_composite(layer)
    if border:
        b = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
        ImageDraw.Draw(b).rounded_rectangle((xy[0], xy[1], xy[0] + w - 1, xy[1] + h - 1), radius=radius, outline=border, width=2)
        canvas.alpha_composite(b)


def make_icon_small(size: int) -> Image.Image:
    src = Image.open(OUT / "icon-128.png").convert("RGBA")
    return src.resize((size, size), Image.Resampling.LANCZOS)


def text_size(draw, text, f):
    box = draw.textbbox((0, 0), text, font=f)
    return box[2] - box[0], box[3] - box[1]


# ---------------------------------------------------------------- screenshot 1280x800
def make_screenshot():
    W, H = 1280, 800
    canvas = gradient((W, H), (11, 17, 32), (16, 25, 43)).convert("RGBA")
    canvas = radial_glow(canvas.convert("RGB"), (140, 60), 560, (20, 100, 116), 0.55).convert("RGBA")
    canvas = radial_glow(canvas.convert("RGB"), (1170, 700), 430, (62, 34, 92), 0.60).convert("RGBA")

    d = ImageDraw.Draw(canvas)

    # left column content; measure layout first so text can never run under the screenshot frame
    shot = Image.open(PROJECT / "readme" / "screenshot.png").convert("RGB")
    target_h = 676
    target_w = round(shot.width * target_h / shot.height)
    sx = W - target_w - 56
    sy = (H - target_h) // 2
    max_x = sx - 24

    def put(xy, text, fnt, fill):
        right = d.textbbox((0, 0), text, font=fnt)[2] + xy[0]
        if right > max_x:
            raise RuntimeError(f"text overflows left column ({right} > {max_x}): {text!r}")
        d.text(xy, text, font=fnt, fill=fill)

    LX = 72
    # brand pill with icon
    icon = make_icon_small(42)
    pill_x, pill_y, pill_w, pill_h = LX, 66, 376, 62
    d.rounded_rectangle((pill_x, pill_y, pill_x + pill_w, pill_y + pill_h), radius=31, fill=(31, 45, 71, 255), outline=(74, 113, 146, 160), width=1)
    canvas.alpha_composite(icon, (pill_x + 10, pill_y + 10))
    d = ImageDraw.Draw(canvas)
    f_pill = font(MSYHB, 26)
    put((pill_x + 64, pill_y + 15), "Bilibili AI 视频助手", f_pill, (208, 238, 246, 255))

    # headline
    f_head = font(MSYHB, 64)
    y = 190
    put((LX, y), "AI 看懂视频", f_head, (248, 250, 252, 255))
    put((LX, y + 88), "一键跳到重点", f_head, (57, 214, 205, 255))

    # subline
    f_sub = font(MSYH, 24)
    put((LX, 412), "基于字幕的章节总结、时间轴与口播广告识别", f_sub, (176, 191, 210, 255))

    # feature bullets (short enough for the left column)
    feats = [
        ("章节总结", "点击时间点即可跳转播放"),
        ("字幕时间轴", "当前字幕高亮，广告片段标红"),
        ("广告识别", "识别口播广告，可自动跳过"),
        ("两种 AI 方式", "Kimi 网页版或自填兼容接口"),
    ]
    fy = 478
    f_b = font(MSYHB, 23)
    f_s = font(MSYH, 21)
    for title, desc in feats:
        d.ellipse((LX, fy + 10, LX + 10, fy + 20), fill=(57, 214, 205, 255))
        put((LX + 24, fy), title, f_b, (234, 242, 250, 255))
        wtitle, _ = text_size(d, title, f_b)
        put((LX + 24 + wtitle + 14, fy + 2), desc, f_s, (154, 170, 190, 255))
        fy += 53

    # footer small
    f_foot = font(MSYH, 19)
    put((LX, 752), "独立第三方扩展 · 非哔哩哔哩官方产品", f_foot, (117, 133, 156, 255))

    # right: real UI screenshot in rounded card frame
    shot = shot.resize((target_w, target_h), Image.Resampling.LANCZOS)
    # accent glow strip behind
    rounded_paste(canvas, shot, (sx, sy), radius=22, border=(78, 108, 138, 200), shadow=True)

    # bottom-line caption on right
    f_cap = font(MSYH, 18)
    cap = "真实界面 · 哔哩哔哩视频页右侧面板"
    cw, _ = text_size(d, cap, f_cap)
    d = ImageDraw.Draw(canvas)
    d.text((sx + (target_w - cw) // 2, sy + target_h + 14), cap, font=f_cap, fill=(130, 148, 170, 255))

    rgb = canvas.convert("RGB")
    assert rgb.size == (1280, 800) and rgb.mode == "RGB"
    rgb.save(OUT / "screenshot-1-1280x800.png", optimize=True)
    print("screenshot", rgb.size, rgb.mode)


# ---------------------------------------------------------------- promo tile 440x280
def make_promo():
    W, H = 440, 280
    canvas = gradient((W, H), (12, 19, 34), (18, 28, 48)).convert("RGB")
    canvas = radial_glow(canvas, (50, 30), 260, (22, 112, 128), 0.62).convert("RGBA")
    canvas = radial_glow(canvas.convert("RGB"), (420, 270), 200, (68, 38, 104), 0.55).convert("RGBA")
    d = ImageDraw.Draw(canvas)

    icon = make_icon_small(72)
    canvas.alpha_composite(icon, (32, 30))
    d = ImageDraw.Draw(canvas)
    f_title = font(MSYHB, 27)
    d.text((116, 34), "Bilibili AI", font=f_title, fill=(248, 250, 252, 255))
    d.text((116, 68), "视频助手", font=f_title, fill=(57, 214, 205, 255))

    f2 = font(MSYHB, 23)
    d.text((32, 132), "AI 章节总结 · 字幕时间轴", font=f2, fill=(235, 242, 250, 255))
    d.text((32, 168), "口播广告识别 · 自动跳过", font=f2, fill=(57, 214, 205, 255))

    # bottom chips
    fchip = font(MSYH, 16)
    chips = ["带时间点跳转", "Kimi / OpenAI 兼容接口"]
    x = 32
    for c in chips:
        cw, _ = text_size(d, c, fchip)
        d.rounded_rectangle((x, 220, x + cw + 24, 250), radius=15, fill=(30, 44, 68, 255), outline=(64, 91, 122, 180), width=1)
        d.text((x + 12, 224), c, font=fchip, fill=(180, 199, 219, 255))
        x += cw + 36

    rgb = canvas.convert("RGB")
    assert rgb.size == (440, 280) and rgb.mode == "RGB"
    rgb.save(OUT / "promo-small-440x280.png", optimize=True)
    print("promo", rgb.size, rgb.mode)


if __name__ == "__main__":
    make_icon()
    make_screenshot()
    make_promo()
    print("done ->", OUT)
