#!/usr/bin/env python3
"""Draw one cartoon: an innocent-faced cat beside a sofa it wrecked.
Pure PIL, deterministic. Output: entry.png (<=1024x1024, <=1 MiB).
"""
import math
import random
from PIL import Image, ImageDraw

W = H = 1024
rng = random.Random(42)

img = Image.new("RGB", (W, H), "#dfe8ef")  # pale wall
d = ImageDraw.Draw(img, "RGBA")

# --- room: floor + wall line ---
d.rectangle([0, 780, W, H], fill="#b08968")  # wooden floor
d.rectangle([0, 780, W, 792], fill="#8a6a4f")  # skirting
for x in range(0, W, 128):  # floor plank seams
    d.line([x, 780, x - 40, H], fill="#9c7a5c", width=3)

# --- SOFA (right side) ---
SOFA_X, SOFA_Y = 430, 430
# backrest
d.rounded_rectangle([SOFA_X, SOFA_Y, W - 40, 760], radius=30, fill="#b03a2e")
# backrest cushions
for i, x0 in enumerate([SOFA_X + 20, SOFA_X + 290, SOFA_X + 560]):
    d.rounded_rectangle([x0, SOFA_Y + 20, x0 + 250, 620], radius=22, fill="#c74534")
    d.rectangle([x0, 620, x0 + 250, 630], fill="#962e24")  # seam
# armrests
d.rounded_rectangle([SOFA_X - 10, SOFA_Y + 160, SOFA_X + 110, 780], radius=28, fill="#962e24")
d.rounded_rectangle([W - 150, SOFA_Y + 160, W - 30, 780], radius=28, fill="#962e24")
# seat cushions
d.rounded_rectangle([SOFA_X + 90, 630, SOFA_X + 430, 770], radius=18, fill="#c74534")
d.rounded_rectangle([SOFA_X + 440, 630, W - 140, 770], radius=18, fill="#c74534")
# legs
d.rectangle([SOFA_X + 40, 780, SOFA_X + 70, 830], fill="#5d4037")
d.rectangle([W - 90, 780, W - 60, 830], fill="#5d4037")

# EVIDENCE 1: claw marks on left armrest (5 parallel white slashes)
for i in range(5):
    x = SOFA_X + 18 + i * 16
    d.line([x, 200 + SOFA_Y, x - 22, 340 + SOFA_Y], fill="#f5f0e6", width=9)
# EVIDENCE 2: cat-shaped dent on left seat cushion (dark ellipse + paw prints)
d.ellipse([SOFA_X + 150, 650, SOFA_X + 380, 745], fill="#7e241c")
for px, py in [(SOFA_X + 210, 685), (SOFA_X + 290, 685), (SOFA_X + 250, 720)]:
    d.ellipse([px - 14, py - 12, px + 14, py + 12], fill="#5e1a14")  # paw pad
    for dx, dy in [(-12, -12), (12, -12), (0, -18)]:
        d.ellipse([px + dx - 6, py + dy - 5, px + dx + 6, py + dy + 5], fill="#5e1a14")
# EVIDENCE 3: fur tufts on seat + armrest (white scribbles)
for _ in range(26):
    x = rng.randint(SOFA_X + 100, W - 160); y = rng.randint(640, 760)
    for _ in range(4):
        d.line([x, y, x + rng.randint(-14, 14), y + rng.randint(-14, 14)], fill="#f5f0e6", width=3)
for _ in range(10):
    x = rng.randint(SOFA_X, SOFA_X + 100); y = rng.randint(SOFA_Y + 180, 760)
    d.line([x, y, x + rng.randint(-10, 10), y + rng.randint(-10, 10)], fill="#f5f0e6", width=3)
# EVIDENCE 4: toppled cushion on the floor in front of the sofa
d.polygon([(SOFA_X + 120, 905), (SOFA_X + 380, 905), (SOFA_X + 430, 955), (SOFA_X + 70, 955)],
          fill="#c74534", outline="#962e24")
d.line([SOFA_X + 150, 905, SOFA_X + 180, 955], fill="#962e24", width=4)
d.line([SOFA_X + 280, 905, SOFA_X + 310, 955], fill="#962e24", width=4)
# EVIDENCE 5: scratch marks on the floorboards
for i in range(4):
    d.line([SOFA_X - 60 + i * 12, 900, SOFA_X - 30 + i * 12, 950], fill="#e8e0d0", width=5)

# --- CAT (left, sitting, innocent face) ---
CX, CY = 250, 0  # cat anchor (body centre x)
# tail curling on floor
d.arc([CX - 120, 730, CX + 60, 850], start=200, end=340, fill="#e67e22", width=26)
d.ellipse([CX - 135, 745, CX - 95, 790], fill="#e67e22")  # tail tip
# body (sitting silhouette)
d.ellipse([CX - 130, 560, CX + 130, 880], fill="#e67e22")
d.ellipse([CX - 130, 560, CX + 130, 880], outline="#c65d12", width=6)
# tabby stripes on body
for dx, dy in [(-60, 620), (10, 640), (70, 620), (-20, 700)]:
    d.line([CX + dx - 12, dy, CX + dx + 12, dy + 34], fill="#c65d12", width=8)
# front paws (clean, folded, holding nothing)
d.rounded_rectangle([CX - 95, 790, CX - 30, 865], radius=16, fill="#f0a55a")
d.rounded_rectangle([CX + 30, 790, CX + 95, 865], radius=16, fill="#f0a55a")
d.line([CX - 62, 800, CX - 62, 850], fill="#c65d12", width=4)
d.line([CX + 62, 800, CX + 62, 850], fill="#c65d12", width=4)
# head (tilted slightly, wide innocent eyes looking up-left)
hx, hy = CX - 18, 430
d.ellipse([hx - 120, hy - 120, hx + 120, hy + 120], fill="#e67e22", outline="#c65d12", width=6)
# ears
d.polygon([(hx - 115, hy - 80), (hx - 95, hy - 185), (hx - 25, hy - 115)], fill="#e67e22", outline="#c65d12")
d.polygon([(hx + 115, hy - 80), (hx + 95, hy - 185), (hx + 25, hy - 115)], fill="#e67e22", outline="#c65d12")
d.polygon([(hx - 92, hy - 92), (hx - 84, hy - 160), (hx - 45, hy - 108)], fill="#f0a55a")
d.polygon([(hx + 92, hy - 92), (hx + 84, hy - 160), (hx + 45, hy - 108)], fill="#f0a55a")
# muzzle
d.ellipse([hx - 55, hy + 20, hx + 55, hy + 100], fill="#f7c98b")
# nose + mouth (tiny "w" innocent mouth)
d.polygon([(hx - 10, hy + 45), (hx + 10, hy + 45), (hx, hy + 58)], fill="#c0392b")
d.arc([hx - 18, hy + 55, hx + 2, hy + 78], start=0, end=180, fill="#7a3b12", width=4)
d.arc([hx - 2, hy + 55, hx + 18, hy + 78], start=0, end=180, fill="#7a3b12", width=4)
# EYES: huge, round, looking up-left (innocence); raised eyebrows
for ex in (hx - 55, hx + 55):
    d.ellipse([ex - 34, hy - 55, ex + 34, hy + 22], fill="#ffffff", outline="#7a3b12", width=5)
    d.ellipse([ex - 20, hy - 42, ex + 8, hy - 14], fill="#2c1a0e")  # pupil up-left
    d.ellipse([ex - 12, hy - 36, ex - 2, hy - 26], fill="#ffffff")  # highlight
    d.arc([ex - 34, hy - 95, ex + 34, hy - 55], start=180, end=360, fill="#7a3b12", width=7)  # raised brow
# forehead stripes
for dx in (-30, 0, 30):
    d.line([hx + dx - 8, hy - 115, hx + dx + 8, hy - 85], fill="#c65d12", width=7)
# whiskers
for dy in (45, 58, 71):
    d.line([hx - 50, hy + dy, hx - 120, hy + dy + 8], fill="#f7f0e0", width=3)
    d.line([hx + 50, hy + dy, hx + 120, hy + dy + 8], fill="#f7f0e0", width=3)

# EVIDENCE 6: a spilled coffee mug on the floor (everyday detail)
d.ellipse([SOFA_X - 210, 945, SOFA_X - 90, 970], fill="#6d4c41")  # spill stain
d.rounded_rectangle([SOFA_X - 200, 880, SOFA_X - 130, 950], radius=8, fill="#eceff1", outline="#90a4ae", width=3)
d.arc([SOFA_X - 130, 885, SOFA_X - 95, 945], start=-70, end=70, fill="#90a4ae", width=6)
d.ellipse([SOFA_X - 200, 880, SOFA_X - 130, 900], fill="#5d4037")  # dark coffee top

# --- "!" speech bubble? no text allowed. Add a subtle paw-print trail from cat to sofa ---
for i, (x, y) in enumerate([(360, 920), (420, 905), (470, 930), (520, 910)]):
    d.ellipse([x - 10, y - 9, x + 10, y + 9], fill="#c65d12")
    for dx, dy in [(-9, -9), (9, -9), (0, -14)]:
        d.ellipse([x + dx - 4, y + dy - 3, x + dx + 4, y + dy + 3], fill="#c65d12")

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
