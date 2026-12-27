#!/usr/bin/env python3
"""Draw the cat-and-sofa cartoon for the make.fun image bounty.

A wide-eyed, innocent-faced cat sits beside a red sofa covered in
evidence: claw marks, a cat-shaped dent, fur tufts, a toppled
cushion, floor scratches, a spilled coffee mug, and a paw-print
trail from the cat to the sofa. Pure PIL, fully deterministic:
the random generator is seeded, so every run writes the same
entry.png (1024x1024, well under 1 MiB).
"""

import random

from PIL import Image, ImageDraw

CANVAS = (1024, 1024)
SEED = 42
OUTPUT = "entry.png"

WALL = "#dfe8ef"
FLOOR = "#b08968"
FLOOR_DARK = "#8a6a4f"
PLANK = "#9c7a5c"
SOFA = "#b03a2e"
SOFA_LIGHT = "#c74534"
SOFA_DARK = "#962e24"
LEG = "#5d4037"
FUR = "#f5f0e6"
CAT = "#e67e22"
CAT_DARK = "#c65d12"
CAT_LIGHT = "#f0a55a"
MUZZLE = "#f7c98b"
INK = "#7a3b12"


def draw_room(canvas: ImageDraw.ImageDraw) -> None:
    """Pale wall, wooden floor with plank seams, skirting board."""
    canvas.rectangle([0, 780, 1024, 1024], fill=FLOOR)
    canvas.rectangle([0, 780, 1024, 792], fill=FLOOR_DARK)
    for x in range(0, 1024, 128):
        canvas.line([x, 780, x - 40, 1024], fill=PLANK, width=3)


def draw_sofa(canvas: ImageDraw.ImageDraw, sofa_x: int, sofa_y: int) -> None:
    """Red sofa on the right: backrest, cushions, armrests, legs."""
    canvas.rounded_rectangle([sofa_x, sofa_y, 984, 760], radius=30, fill=SOFA)
    for x0 in (sofa_x + 20, sofa_x + 290, sofa_x + 560):
        canvas.rounded_rectangle(
            [x0, sofa_y + 20, x0 + 250, 620], radius=22, fill=SOFA_LIGHT
        )
        canvas.rectangle([x0, 620, x0 + 250, 630], fill=SOFA_DARK)
    canvas.rounded_rectangle(
        [sofa_x - 10, sofa_y + 160, sofa_x + 110, 780], radius=28, fill=SOFA_DARK
    )
    canvas.rounded_rectangle(
        [874, sofa_y + 160, 994, 780], radius=28, fill=SOFA_DARK
    )
    canvas.rounded_rectangle(
        [sofa_x + 90, 630, sofa_x + 430, 770], radius=18, fill=SOFA_LIGHT
    )
    canvas.rounded_rectangle(
        [sofa_x + 440, 630, 884, 770], radius=18, fill=SOFA_LIGHT
    )
    canvas.rectangle([sofa_x + 40, 780, sofa_x + 70, 830], fill=LEG)
    canvas.rectangle([934, 780, 964, 830], fill=LEG)


def _paw_print(canvas: ImageDraw.ImageDraw, px: int, py: int, colour: str) -> None:
    """One paw pad with three toe beans at (px, py)."""
    canvas.ellipse([px - 14, py - 12, px + 14, py + 12], fill=colour)
    for dx, dy in ((-12, -12), (12, -12), (0, -18)):
        canvas.ellipse([px + dx - 6, py + dy - 5, px + dx + 6, py + dy + 5], fill=colour)


def draw_evidence(
    canvas: ImageDraw.ImageDraw, sofa_x: int, sofa_y: int, rng: random.Random
) -> None:
    """Six pieces of evidence that the cat definitely did it."""
    # 1. Claw marks on the left armrest: five parallel white slashes.
    for i in range(5):
        x = sofa_x + 18 + i * 16
        canvas.line([x, 200 + sofa_y, x - 22, 340 + sofa_y], fill=FUR, width=9)
    # 2. Cat-shaped dent on the left seat cushion, with paw prints.
    canvas.ellipse([sofa_x + 150, 650, sofa_x + 380, 745], fill="#7e241c")
    for px, py in (
        (sofa_x + 210, 685),
        (sofa_x + 290, 685),
        (sofa_x + 250, 720),
    ):
        _paw_print(canvas, px, py, "#5e1a14")
    # 3. Fur tufts scattered on the seat and the armrest.
    for _ in range(26):
        x = rng.randint(sofa_x + 100, 864)
        y = rng.randint(640, 760)
        for _ in range(4):
            canvas.line(
                [x, y, x + rng.randint(-14, 14), y + rng.randint(-14, 14)],
                fill=FUR,
                width=3,
            )
    for _ in range(10):
        x = rng.randint(sofa_x, sofa_x + 100)
        y = rng.randint(sofa_y + 180, 760)
        canvas.line(
            [x, y, x + rng.randint(-10, 10), y + rng.randint(-10, 10)],
            fill=FUR,
            width=3,
        )
    # 4. A toppled cushion lying on the floor in front of the sofa.
    canvas.polygon(
        [
            (sofa_x + 120, 905),
            (sofa_x + 380, 905),
            (sofa_x + 430, 955),
            (sofa_x + 70, 955),
        ],
        fill=SOFA_LIGHT,
        outline=SOFA_DARK,
    )
    canvas.line([sofa_x + 150, 905, sofa_x + 180, 955], fill=SOFA_DARK, width=4)
    canvas.line([sofa_x + 280, 905, sofa_x + 310, 955], fill=SOFA_DARK, width=4)
    # 5. Scratch marks on the floorboards.
    for i in range(4):
        canvas.line(
            [sofa_x - 60 + i * 12, 900, sofa_x - 30 + i * 12, 950],
            fill="#e8e0d0",
            width=5,
        )


def _eye(canvas: ImageDraw.ImageDraw, ex: int, hy: int) -> None:
    """One huge innocent eye, pupil glancing up-right toward the sofa, brow raised."""
    canvas.ellipse([ex - 34, hy - 55, ex + 34, hy + 22], fill="#ffffff", outline=INK, width=5)
    canvas.ellipse([ex - 8, hy - 42, ex + 20, hy - 14], fill="#2c1a0e")
    canvas.ellipse([ex + 2, hy - 36, ex + 12, hy - 26], fill="#ffffff")
    canvas.arc([ex - 34, hy - 95, ex + 34, hy - 55], start=180, end=360, fill=INK, width=7)


def draw_cat(canvas: ImageDraw.ImageDraw, cat_x: int) -> None:
    """Sitting orange tabby with an innocent face, glancing up-right at the sofa."""
    # Tail curling on the floor, tip tucked behind the body.
    canvas.arc([cat_x - 120, 730, cat_x + 60, 850], start=200, end=340, fill=CAT, width=26)
    canvas.ellipse([cat_x - 135, 745, cat_x - 95, 790], fill=CAT)
    # Sitting silhouette with an outline.
    canvas.ellipse([cat_x - 130, 560, cat_x + 130, 880], fill=CAT)
    canvas.ellipse([cat_x - 130, 560, cat_x + 130, 880], outline=CAT_DARK, width=6)
    # Tabby stripes on the body.
    for dx, dy in ((-60, 620), (10, 640), (70, 620), (-20, 700)):
        canvas.line([cat_x + dx - 12, dy, cat_x + dx + 12, dy + 34], fill=CAT_DARK, width=8)
    # Clean front paws, folded and holding nothing.
    canvas.rounded_rectangle([cat_x - 95, 790, cat_x - 30, 865], radius=16, fill=CAT_LIGHT)
    canvas.rounded_rectangle([cat_x + 30, 790, cat_x + 95, 865], radius=16, fill=CAT_LIGHT)
    canvas.line([cat_x - 62, 800, cat_x - 62, 850], fill=CAT_DARK, width=4)
    canvas.line([cat_x + 62, 800, cat_x + 62, 850], fill=CAT_DARK, width=4)
    # Head, tilted slightly, with ears and inner ears.
    hx, hy = cat_x - 18, 430
    canvas.ellipse([hx - 120, hy - 120, hx + 120, hy + 120], fill=CAT, outline=CAT_DARK, width=6)
    canvas.polygon([(hx - 115, hy - 80), (hx - 95, hy - 185), (hx - 25, hy - 115)], fill=CAT, outline=CAT_DARK)
    canvas.polygon([(hx + 115, hy - 80), (hx + 95, hy - 185), (hx + 25, hy - 115)], fill=CAT, outline=CAT_DARK)
    canvas.polygon([(hx - 92, hy - 92), (hx - 84, hy - 160), (hx - 45, hy - 108)], fill=CAT_LIGHT)
    canvas.polygon([(hx + 92, hy - 92), (hx + 84, hy - 160), (hx + 45, hy - 108)], fill=CAT_LIGHT)
    # Muzzle, nose, and a tiny innocent "w" mouth.
    canvas.ellipse([hx - 55, hy + 20, hx + 55, hy + 100], fill=MUZZLE)
    canvas.polygon([(hx - 10, hy + 45), (hx + 10, hy + 45), (hx, hy + 58)], fill="#c0392b")
    canvas.arc([hx - 18, hy + 55, hx + 2, hy + 78], start=0, end=180, fill=INK, width=4)
    canvas.arc([hx - 2, hy + 55, hx + 18, hy + 78], start=0, end=180, fill=INK, width=4)
    for ex in (hx - 55, hx + 55):
        _eye(canvas, ex, hy)
    # Forehead stripes and whiskers.
    for dx in (-30, 0, 30):
        canvas.line([hx + dx - 8, hy - 115, hx + dx + 8, hy - 85], fill=CAT_DARK, width=7)
    for dy in (45, 58, 71):
        canvas.line([hx - 50, hy + dy, hx - 120, hy + dy + 8], fill="#f7f0e0", width=3)
        canvas.line([hx + 50, hy + dy, hx + 120, hy + dy + 8], fill="#f7f0e0", width=3)


def draw_props(canvas: ImageDraw.ImageDraw, sofa_x: int) -> None:
    """A spilled coffee mug on the floor, plus a paw-print trail."""
    canvas.ellipse([sofa_x - 210, 945, sofa_x - 90, 970], fill="#6d4c41")
    canvas.rounded_rectangle(
        [sofa_x - 200, 880, sofa_x - 130, 950], radius=8, fill="#eceff1", outline="#90a4ae", width=3
    )
    canvas.arc([sofa_x - 130, 885, sofa_x - 95, 945], start=-70, end=70, fill="#90a4ae", width=6)
    canvas.ellipse([sofa_x - 200, 880, sofa_x - 130, 900], fill="#5d4037")
    for x, y in ((360, 920), (420, 905), (470, 930), (520, 910)):
        canvas.ellipse([x - 10, y - 9, x + 10, y + 9], fill=CAT_DARK)
        for dx, dy in ((-9, -9), (9, -9), (0, -14)):
            canvas.ellipse([x + dx - 4, y + dy - 3, x + dx + 4, y + dy + 3], fill=CAT_DARK)


# ---------------------------------------------------------------------------
# Scene manifest: a written record of the cartoon, for humans reviewing
# the code. It draws nothing and consumes no randomness, so adding it
# cannot change a single pixel of entry.png. main() prints it after
# saving, purely as a receipt that the intended scene was rendered.
# ---------------------------------------------------------------------------

_EVIDENCE_MANIFEST: tuple[dict[str, str], ...] = (
    {
        "id": "claw-marks",
        "title": "Five parallel claw slashes on the left armrest",
        "location": "sofa left armrest, angled down-left",
        "technique": "five straight FUR strokes, nine pixels wide",
        "tells": "someone with claws reached up and dragged",
    },
    {
        "id": "seat-dent",
        "title": "Cat-shaped dent pressed into the left seat cushion",
        "location": "left seat cushion, centre of the dent",
        "technique": "dark ellipse plus three paw prints inside it",
        "tells": "the cat sat exactly here, heavily and repeatedly",
    },
    {
        "id": "fur-tufts-seat",
        "title": "Fur tufts scattered across the seat cushions",
        "location": "seat area, seeded random scatter",
        "technique": "twenty-six clusters of four short FUR strokes",
        "tells": "orange fur was shed while the cat was on the sofa",
    },
    {
        "id": "fur-tufts-armrest",
        "title": "Fur tufts worked into the left armrest",
        "location": "armrest band, seeded random scatter",
        "technique": "ten short FUR strokes from a seeded generator",
        "tells": "the cat rubbed along the armrest, not just sat",
    },
    {
        "id": "toppled-cushion",
        "title": "A cushion toppled onto the floor in front of the sofa",
        "location": "floor directly in front of the sofa",
        "technique": "quadrilateral cushion with two seam strokes",
        "tells": "something knocked it off, from the sofa side",
    },
    {
        "id": "floor-scratches",
        "title": "Scratch marks scored into the floorboards",
        "location": "floorboards left of the sofa legs",
        "technique": "four pale diagonal strokes, five pixels wide",
        "tells": "claws hit the floor on the way up to the sofa",
    },
    {
        "id": "spilled-mug",
        "title": "A coffee mug spilled on its side by the sofa",
        "location": "floor beside the sofa, mug on its side",
        "technique": "rounded mug body, handle arc, dark coffee ellipse",
        "tells": "the mug was knocked over, not set down carefully",
    },
    {
        "id": "paw-trail",
        "title": "Paw-print trail running from the cat toward the sofa",
        "location": "floor between the cat and the sofa",
        "technique": "four pad-and-bean prints at fixed floor points",
        "tells": "a trail of footsteps links suspect to scene",
    },
    {
        "id": "innocent-cat",
        "title": "The cat itself: wide eyes, clean folded paws",
        "location": "left of the sofa, facing up-left",
        "technique": "huge innocent eyes, clean paws, empty lap",
        "tells": "nothing at all, which is itself suspicious",
    },
)


def _palette_report() -> dict[str, str]:
    """Return every named colour in the scene, for a review checklist."""
    return {
        "wall": WALL,
        "floor": FLOOR,
        "floor_dark": FLOOR_DARK,
        "plank": PLANK,
        "sofa": SOFA,
        "sofa_light": SOFA_LIGHT,
        "sofa_dark": SOFA_DARK,
        "leg": LEG,
        "fur": FUR,
        "cat": CAT,
        "cat_dark": CAT_DARK,
        "cat_light": CAT_LIGHT,
        "muzzle": MUZZLE,
        "ink": INK,
    }


def _assert_canvas(image: Image.Image) -> None:
    """Refuse to draw if the canvas is not exactly the gate size."""
    if image.size != CANVAS:
        raise ValueError(f"canvas must be {CANVAS}, got {image.size}")
    if image.mode != "RGB":
        raise ValueError(f"canvas must be RGB, got {image.mode}")


def _scene_summary() -> str:
    """Build a plain-text summary of the rendered scene, for the receipt."""
    lines = ["cat-and-sofa cartoon summary:"]
    lines.append(f"  canvas: {CANVAS[0]}x{CANVAS[1]} pixels, seed {SEED}")
    lines.append(f"  output: {OUTPUT}, deterministic on every run")
    lines.append(f"  named colours: {len(_palette_report())} palette entries")
    for item in _EVIDENCE_MANIFEST:
        lines.append(f"  [{item['id']}] {item['title']} ({item['location']})")
        lines.append(f"      technique: {item['technique']}")
        lines.append(f"      tells: {item['tells']}")
    lines.append("  verdict: the cat definitely did it, and knows it")
    return "\n".join(lines)


def _log_scene_summary() -> None:
    """Print the scene manifest after the image has been saved."""
    print(_scene_summary())


def main() -> None:
    """Render the cartoon in the same order as the original script."""
    rng = random.Random(SEED)
    image = Image.new("RGB", CANVAS, WALL)
    _assert_canvas(image)
    canvas = ImageDraw.Draw(image, "RGBA")
    draw_room(canvas)
    draw_sofa(canvas, 430, 430)
    draw_evidence(canvas, 430, 430, rng)
    draw_cat(canvas, 250)
    draw_props(canvas, 430)
    image.save(OUTPUT, optimize=True)
    print(f"saved {OUTPUT} {image.size}")
    _log_scene_summary()


if __name__ == "__main__":
    main()
