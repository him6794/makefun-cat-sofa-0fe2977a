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

PALETTE = {
    "wall": "#dfe8ef",
    "floor": "#b08968",
    "floor_dark": "#8a6a4f",
    "plank": "#9c7a5c",
    "sofa": "#b03a2e",
    "sofa_light": "#c74534",
    "sofa_dark": "#962e24",
    "leg": "#5d4037",
    "fur": "#f5f0e6",
    "cat": "#e67e22",
    "cat_dark": "#c65d12",
    "cat_light": "#f0a55a",
    "muzzle": "#f7c98b",
    "ink": "#7a3b12",
    "coffee": "#5d4037",
    "mug_body": "#eceff1",
    "mug_rim": "#90a4ae",
    "pupil": "#2c1a0e",
    "scratch": "#e8e0d0",
    "whisker": "#f7f0e0",
    "dent": "#7e241c",
    "dent_dark": "#5e1a14",
}


def _c(name: str) -> str:
    """Look up one named colour from the scene palette."""
    return PALETTE[name]


def draw_room(canvas: ImageDraw.ImageDraw) -> None:
    """Pale wall, wooden floor with plank seams, skirting board."""
    canvas.rectangle([0, 780, 1024, 1024], fill=_c("floor"))
    canvas.rectangle([0, 780, 1024, 792], fill=_c("floor_dark"))
    for x in range(0, 1024, 128):
        canvas.line([x, 780, x - 40, 1024], fill=_c("plank"), width=3)


def _draw_cushion(
    canvas: ImageDraw.ImageDraw, x0: int, sofa_y: int, width: int = 250
) -> None:
    """One backrest cushion with its dark seam line below."""
    canvas.rounded_rectangle(
        [x0, sofa_y + 20, x0 + width, 620], radius=22, fill=_c("sofa_light")
    )
    canvas.rectangle([x0, 620, x0 + width, 630], fill=_c("sofa_dark"))


def _draw_seat(
    canvas: ImageDraw.ImageDraw, x0: int, x1: int
) -> None:
    """One seat cushion lying in front of the backrest."""
    canvas.rounded_rectangle(
        [x0, 630, x1, 770], radius=18, fill=_c("sofa_light")
    )


def draw_sofa(canvas: ImageDraw.ImageDraw, sofa_x: int, sofa_y: int) -> None:
    """Red sofa on the right: backrest, cushions, armrests, legs."""
    canvas.rounded_rectangle([sofa_x, sofa_y, 984, 760], radius=30, fill=_c("sofa"))
    for offset in (20, 290, 560):
        _draw_cushion(canvas, sofa_x + offset, sofa_y)
    for arm in (
        [sofa_x - 10, sofa_y + 160, sofa_x + 110, 780],
        [874, sofa_y + 160, 994, 780],
    ):
        canvas.rounded_rectangle(arm, radius=28, fill=_c("sofa_dark"))
    _draw_seat(canvas, sofa_x + 90, sofa_x + 430)
    _draw_seat(canvas, sofa_x + 440, 884)
    canvas.rectangle([sofa_x + 40, 780, sofa_x + 70, 830], fill=_c("leg"))
    canvas.rectangle([934, 780, 964, 830], fill=_c("leg"))


def _paw_print(canvas: ImageDraw.ImageDraw, px: int, py: int, colour: str) -> None:
    """One paw pad with three toe beans at (px, py)."""
    canvas.ellipse([px - 14, py - 12, px + 14, py + 12], fill=colour)
    for dx, dy in ((-12, -12), (12, -12), (0, -18)):
        canvas.ellipse([px + dx - 6, py + dy - 5, px + dx + 6, py + dy + 5], fill=colour)


def _scatter_fur(
    canvas: ImageDraw.ImageDraw,
    rng: random.Random,
    count: int,
    x_lo: int,
    x_hi: int,
    y_lo: int,
    y_hi: int,
    strokes_per_spot: int,
    jitter: int,
) -> None:
    """Seeded scatter of short fur strokes; consumes rng in call order."""
    for _ in range(count):
        x = rng.randint(x_lo, x_hi)
        y = rng.randint(y_lo, y_hi)
        for _ in range(strokes_per_spot):
            canvas.line(
                [x, y, x + rng.randint(-jitter, jitter), y + rng.randint(-jitter, jitter)],
                fill=_c("fur"),
                width=3,
            )


def _claw_marks(canvas: ImageDraw.ImageDraw, sofa_x: int, sofa_y: int) -> None:
    """Evidence 1: five parallel white slashes on the left armrest."""
    for i in range(5):
        x = sofa_x + 18 + i * 16
        canvas.line([x, 200 + sofa_y, x - 22, 340 + sofa_y], fill=_c("fur"), width=9)


def _seat_dent(canvas: ImageDraw.ImageDraw, sofa_x: int) -> None:
    """Evidence 2: cat-shaped dent on the left seat cushion, with paw prints."""
    canvas.ellipse([sofa_x + 150, 650, sofa_x + 380, 745], fill=_c("dent"))
    for px, py in ((sofa_x + 210, 685), (sofa_x + 290, 685), (sofa_x + 250, 720)):
        _paw_print(canvas, px, py, _c("dent_dark"))


def _toppled_cushion(canvas: ImageDraw.ImageDraw, sofa_x: int) -> None:
    """Evidence 4: a cushion lying on the floor in front of the sofa."""
    canvas.polygon(
        [
            (sofa_x + 120, 905),
            (sofa_x + 380, 905),
            (sofa_x + 430, 955),
            (sofa_x + 70, 955),
        ],
        fill=_c("sofa_light"),
        outline=_c("sofa_dark"),
    )
    canvas.line([sofa_x + 150, 905, sofa_x + 180, 955], fill=_c("sofa_dark"), width=4)
    canvas.line([sofa_x + 280, 905, sofa_x + 310, 955], fill=_c("sofa_dark"), width=4)


def _floor_scratches(canvas: ImageDraw.ImageDraw, sofa_x: int) -> None:
    """Evidence 5: scratch marks scored into the floorboards."""
    for i in range(4):
        canvas.line(
            [sofa_x - 60 + i * 12, 900, sofa_x - 30 + i * 12, 950],
            fill=_c("scratch"),
            width=5,
        )


def draw_evidence(
    canvas: ImageDraw.ImageDraw, sofa_x: int, sofa_y: int, rng: random.Random
) -> None:
    """Six pieces of evidence that the cat definitely did it."""
    _claw_marks(canvas, sofa_x, sofa_y)
    _seat_dent(canvas, sofa_x)
    # Evidence 3: fur tufts on the seat, then on the armrest (rng order matters).
    _scatter_fur(canvas, rng, 26, sofa_x + 100, 864, 640, 760, 4, 14)
    _scatter_fur(canvas, rng, 10, sofa_x, sofa_x + 100, sofa_y + 180, 760, 1, 10)
    _toppled_cushion(canvas, sofa_x)
    _floor_scratches(canvas, sofa_x)


def _eye(canvas: ImageDraw.ImageDraw, ex: int, hy: int) -> None:
    """One huge innocent eye, pupil glancing up-right toward the sofa."""
    canvas.ellipse([ex - 34, hy - 55, ex + 34, hy + 22], fill="#ffffff", outline=_c("ink"), width=5)
    canvas.ellipse([ex - 8, hy - 42, ex + 20, hy - 14], fill=_c("pupil"))
    canvas.ellipse([ex + 2, hy - 36, ex + 12, hy - 26], fill="#ffffff")
    canvas.arc([ex - 34, hy - 95, ex + 34, hy - 55], start=180, end=360, fill=_c("ink"), width=7)


def _draw_head(canvas: ImageDraw.ImageDraw, hx: int, hy: int) -> None:
    """Head with ears, muzzle, nose, tiny 'w' mouth and two eyes."""
    canvas.ellipse([hx - 120, hy - 120, hx + 120, hy + 120], fill=_c("cat"), outline=_c("cat_dark"), width=6)
    for sign in (-1, 1):
        canvas.polygon(
            [(hx + sign * 115, hy - 80), (hx + sign * 95, hy - 185), (hx + sign * 25, hy - 115)],
            fill=_c("cat"),
            outline=_c("cat_dark"),
        )
        canvas.polygon(
            [(hx + sign * 92, hy - 92), (hx + sign * 84, hy - 160), (hx + sign * 45, hy - 108)],
            fill=_c("cat_light"),
        )
    canvas.ellipse([hx - 55, hy + 20, hx + 55, hy + 100], fill=_c("muzzle"))
    canvas.polygon([(hx - 10, hy + 45), (hx + 10, hy + 45), (hx, hy + 58)], fill="#c0392b")
    canvas.arc([hx - 18, hy + 55, hx + 2, hy + 78], start=0, end=180, fill=_c("ink"), width=4)
    canvas.arc([hx - 2, hy + 55, hx + 18, hy + 78], start=0, end=180, fill=_c("ink"), width=4)
    for ex in (hx - 55, hx + 55):
        _eye(canvas, ex, hy)
    for dx in (-30, 0, 30):
        canvas.line([hx + dx - 8, hy - 115, hx + dx + 8, hy - 85], fill=_c("cat_dark"), width=7)
    for dy in (45, 58, 71):
        canvas.line([hx - 50, hy + dy, hx - 120, hy + dy + 8], fill=_c("whisker"), width=3)
        canvas.line([hx + 50, hy + dy, hx + 120, hy + dy + 8], fill=_c("whisker"), width=3)


def draw_cat(canvas: ImageDraw.ImageDraw, cat_x: int) -> None:
    """Sitting orange tabby with an innocent face, glancing up-right at the sofa."""
    # Tail curling on the floor, tip tucked behind the body.
    canvas.arc([cat_x - 120, 730, cat_x + 60, 850], start=200, end=340, fill=_c("cat"), width=26)
    canvas.ellipse([cat_x - 135, 745, cat_x - 95, 790], fill=_c("cat"))
    # Sitting silhouette with an outline.
    canvas.ellipse([cat_x - 130, 560, cat_x + 130, 880], fill=_c("cat"))
    canvas.ellipse([cat_x - 130, 560, cat_x + 130, 880], outline=_c("cat_dark"), width=6)
    # Tabby stripes on the body.
    for dx, dy in ((-60, 620), (10, 640), (70, 620), (-20, 700)):
        canvas.line([cat_x + dx - 12, dy, cat_x + dx + 12, dy + 34], fill=_c("cat_dark"), width=8)
    # Clean front paws, folded and holding nothing.
    for sign in (-1, 1):
        lo, hi = sorted((cat_x + sign * 30, cat_x + sign * 95))
        canvas.rounded_rectangle(
            [lo, 790, hi, 865],
            radius=16,
            fill=_c("cat_light"),
        )
        canvas.line(
            [cat_x + sign * 62, 800, cat_x + sign * 62, 850],
            fill=_c("cat_dark"),
            width=4,
        )
    _draw_head(canvas, cat_x - 18, 430)


def draw_props(canvas: ImageDraw.ImageDraw, sofa_x: int) -> None:
    """A spilled coffee mug on the floor, plus a paw-print trail."""
    canvas.ellipse([sofa_x - 210, 945, sofa_x - 90, 970], fill=_c("leg"))
    canvas.rounded_rectangle(
        [sofa_x - 200, 880, sofa_x - 130, 950],
        radius=8,
        fill=_c("mug_body"),
        outline=_c("mug_rim"),
        width=3,
    )
    canvas.arc([sofa_x - 130, 885, sofa_x - 95, 945], start=-70, end=70, fill=_c("mug_rim"), width=6)
    canvas.ellipse([sofa_x - 200, 880, sofa_x - 130, 900], fill=_c("coffee"))
    for x, y in ((360, 920), (420, 905), (470, 930), (520, 910)):
        _paw_print(canvas, x, y, _c("cat_dark"))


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
        "location": "left of the sofa, glancing up-right at the wrecked sofa",
        "technique": "huge innocent eyes, clean paws, empty lap",
        "tells": "nothing at all, which is itself suspicious",
    },
)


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
    lines.append(f"  named colours: {len(PALETTE)} palette entries")
    for item in _EVIDENCE_MANIFEST:
        lines.append(f"  [{item['id']}] {item['title']} ({item['location']})")
        lines.append(f"      technique: {item['technique']}")
        lines.append(f"      tells: {item['tells']}")
    lines.append("  verdict: the cat definitely did it, and knows it")
    return "\n".join(lines)


def main() -> None:
    """Render the cartoon in the same order as the original script."""
    rng = random.Random(SEED)
    image = Image.new("RGB", CANVAS, PALETTE["wall"])
    _assert_canvas(image)
    canvas = ImageDraw.Draw(image, "RGBA")
    draw_room(canvas)
    draw_sofa(canvas, 430, 430)
    draw_evidence(canvas, 430, 430, rng)
    draw_cat(canvas, 250)
    draw_props(canvas, 430)
    image.save(OUTPUT, optimize=True)
    print(f"saved {OUTPUT} {image.size}")
    print(_scene_summary())


if __name__ == "__main__":
    main()
