#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, offline, deterministic).

Ochre cobblestone walking route, mirroring the dark premium UI.
"""
import math, os, sys
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(ROOT, "src"))
from cidades_historicas.core import analyze, demo_city, demo_stops  # noqa: E402

ACCENT = "#f59e0b"; ACCENT2 = "#d97706"
SUMMARY = analyze(demo_stops(), city=demo_city())


def font(size, bold=False):
    p = ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
         else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
    return ImageFont.truetype(p, size) if os.path.exists(p) \
        else ImageFont.load_default()


def hx(c):
    return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))


ROUTE = [(110, 610), (215, 520), (300, 540), (385, 450),
         (455, 470), (525, 385), (590, 320), (650, 245)]


def frame(t=0.0):
    W, H = 1200, 750
    img = Image.new("RGB", (W, H), (23, 15, 5))
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):
        d.line([(0, y), (W, y)],
               fill=(int(23 + 14 * y / H), int(15 + 9 * y / H),
                     int(5 + 4 * y / H)))
    d.ellipse([-180, -220, 420, 320], fill=hx(ACCENT) + (50,))
    d.ellipse([820, 420, 1360, 900], fill=hx(ACCENT2) + (42,))
    # cobblestone texture
    for row in range(14):
        for col in range(17):
            x = col * 76 + (38 if row % 2 else 0)
            y = row * 56 + 8
            d.ellipse([x, y, x + 58, y + 36], fill=(245, 158, 11, 13))
    d.rounded_rectangle([48, 36, 620, 92], 28, fill=(255, 244, 214, 18),
                        outline=(253, 230, 138, 55))
    d.text((72, 50), "ARA 1386 · Historic City Guide",
           font=font(26, True), fill=(253, 243, 224))
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = 930 + i * 72
        d.rounded_rectangle([x, 36, x + 60, 92], 28,
                            fill=hx(ACCENT) if i == 0 else (255, 244, 214, 20))
        d.text((x + 16, 52), lab, font=font(20, True),
               fill=(41, 21, 3) if i == 0 else (253, 230, 138))
    d.text((52, 118), "Walking route · Vila do Calçamento",
           font=font(30, True), fill=(253, 243, 224))
    d.rounded_rectangle([48, 180, 700, 690], 32, fill=(255, 244, 214, 14),
                        outline=(253, 230, 138, 55), width=2)
    # cobbled street + dashed centre line
    d.line(ROUTE, fill=(124, 74, 18, 220), width=42, joint="curve")
    for i in range(len(ROUTE) - 1):
        x1, y1 = ROUTE[i]; x2, y2 = ROUTE[i + 1]
        for k in range(6):
            x = x1 + (x2 - x1) * k / 6; y = y1 + (y2 - y1) * k / 6
            d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=hx(ACCENT))
    years = [str(int(p["year"])) for p in SUMMARY["route"]]
    for i, (x, y) in enumerate(ROUTE):
        r = 21
        d.ellipse([x - r, y - r, x + r, y + r],
                  fill=hx(ACCENT) if i % 2 == 0 else hx(ACCENT2),
                  outline=(253, 243, 224), width=3)
        d.text((x - 6, y - 12), str(i + 1), font=font(20, True),
               fill=(41, 21, 3))
        d.text((x + 26, y - 11), years[i], font=font(18, True),
               fill=(253, 230, 138))
    # walker dot travelling the route
    pos = t * (len(ROUTE) - 1)
    i = min(int(pos), len(ROUTE) - 2); f = pos - i
    wx = ROUTE[i][0] + (ROUTE[i + 1][0] - ROUTE[i][0]) * f
    wy = ROUTE[i][1] + (ROUTE[i + 1][1] - ROUTE[i][1]) * f
    d.ellipse([wx - 13, wy - 46, wx + 13, wy - 20], fill=(253, 243, 224),
              outline=hx(ACCENT), width=4)
    cards = [("STOPS", str(SUMMARY["count"])),
             ("WALK", f"{SUMMARY['total_walk_m']:.0f} m"),
             ("TOTAL", f"{SUMMARY['total_min']:.0f} min"),
             ("HISTORY", f"{SUMMARY['span_years']} years")]
    for i, (lab, val) in enumerate(cards):
        y = 180 + i * 128
        d.rounded_rectangle([732, y, 1152, y + 110], 28,
                            fill=(255, 244, 214, 16),
                            outline=(253, 230, 138, 50))
        d.text((762, y + 16), lab, font=font(19, True), fill=hx(ACCENT))
        d.text((762, y + 46), val, font=font(38, True), fill=(253, 243, 224))
    return img


def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(0.35).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(i / 11) for i in range(12)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=140, loop=0)
    print("assets ok")


if __name__ == "__main__":
    main()
