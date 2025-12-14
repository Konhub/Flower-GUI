"""Simple Tkinter GUI that draws a bouquet of flowers on a black canvas."""

from __future__ import annotations

import math
import random
import tkinter as tk


WIDTH = 800
HEIGHT = 600

def _clamp_int(value: float, lo: int, hi: int) -> int:
	return max(lo, min(int(value), hi))


def draw_background(canvas: tk.Canvas) -> None:
	canvas.delete("all")
	canvas.create_rectangle(0, 0, WIDTH, HEIGHT, fill="black", outline="")


def draw_tulip(
	canvas: tk.Canvas,
	x: float,
	base_y: float,
	*,
	scale: float = 1.0,
	petal_main: str = "#ffd43b",
	petal_shade: str = "#f08c00",
	stem_color: str = "#2f9e44",
	leaf_color: str = "#2b8a3e",
	outline: str = "black",
) -> None:
	"""Draw a tulip with bold outlines, similar to the screenshot style."""
	stroke = _clamp_int(3 * scale, 1, 6)
	stem_width = _clamp_int(6 * scale, 2, 10)
	stem_h = 180 * scale
	tip_y = base_y - stem_h

	# Stem
	canvas.create_line(x, base_y, x, tip_y + 20 * scale, fill=stem_color, width=stem_width, smooth=True)

	# Leaves (two long, curved blades)
	leaf_h = 150 * scale
	leaf_w = 44 * scale
	canvas.create_polygon(
		x - 12 * scale,
		base_y,
		x - leaf_w,
		base_y - leaf_h * 0.55,
		x - 18 * scale,
		base_y - leaf_h,
		x + 8 * scale,
		base_y - leaf_h * 0.55,
		fill=leaf_color,
		outline=outline,
		width=stroke,
		smooth=True,
	)
	canvas.create_polygon(
		x + 12 * scale,
		base_y,
		x + leaf_w,
		base_y - leaf_h * 0.5,
		x + 22 * scale,
		base_y - leaf_h,
		x - 2 * scale,
		base_y - leaf_h * 0.45,
		fill=leaf_color,
		outline=outline,
		width=stroke,
		smooth=True,
	)

	# Flower head (3 petals)
	petal_w = 60 * scale
	petal_h = 86 * scale
	# Left petal
	canvas.create_oval(
		x - petal_w * 1.1,
		tip_y - petal_h * 0.25,
		x - petal_w * 0.1,
		tip_y + petal_h * 0.8,
		fill=petal_main,
		outline=outline,
		width=stroke,
	)
	canvas.create_oval(
		x - petal_w * 0.7,
		tip_y + petal_h * 0.05,
		x - petal_w * 0.25,
		tip_y + petal_h * 0.72,
		fill=petal_shade,
		outline="",
	)
	# Center petal
	canvas.create_oval(
		x - petal_w * 0.55,
		tip_y - petal_h * 0.45,
		x + petal_w * 0.55,
		tip_y + petal_h * 0.75,
		fill=petal_main,
		outline=outline,
		width=stroke,
	)
	canvas.create_oval(
		x - petal_w * 0.18,
		tip_y + petal_h * 0.02,
		x + petal_w * 0.18,
		tip_y + petal_h * 0.68,
		fill=petal_shade,
		outline="",
	)
	# Right petal
	canvas.create_oval(
		x + petal_w * 0.1,
		tip_y - petal_h * 0.25,
		x + petal_w * 1.1,
		tip_y + petal_h * 0.8,
		fill=petal_main,
		outline=outline,
		width=stroke,
	)
	canvas.create_oval(
		x + petal_w * 0.25,
		tip_y + petal_h * 0.05,
		x + petal_w * 0.7,
		tip_y + petal_h * 0.72,
		fill=petal_shade,
		outline="",
	)


def draw_daisy(
	canvas: tk.Canvas,
	x: float,
	base_y: float,
	*,
	scale: float = 1.0,
	petal_color: str = "#f8f9fa",
	center_color: str = "#ffd43b",
	stem_color: str = "#2f9e44",
	outline: str = "black",
) -> None:
	stroke = _clamp_int(2 * scale, 1, 5)
	stem_width = _clamp_int(4 * scale, 2, 8)
	stem_h = 160 * scale
	tip_y = base_y - stem_h
	canvas.create_line(x, base_y, x, tip_y + 10 * scale, fill=stem_color, width=stem_width, smooth=True)
	# Petals
	petal_w = 16 * scale
	petal_h = 44 * scale
	for i in range(12):
		angle = (i / 12) * 2 * 3.141592653589793
		dx = (math.cos(angle) * 26) * scale
		dy = (math.sin(angle) * 26) * scale
		canvas.create_oval(
			x + dx - petal_w,
			tip_y + dy - petal_h,
			x + dx + petal_w,
			tip_y + dy + petal_h,
			fill=petal_color,
			outline=outline,
			width=stroke,
		)
	# Center
	center_r = 18 * scale
	canvas.create_oval(
		x - center_r,
		tip_y - center_r,
		x + center_r,
		tip_y + center_r,
		fill=center_color,
		outline=outline,
		width=stroke,
	)


def draw_rose(
	canvas: tk.Canvas,
	x: float,
	base_y: float,
	*,
	scale: float = 1.0,
	petal_color: str = "#ff6b6b",
	petal_shadow: str = "#f03e3e",
	stem_color: str = "#2f9e44",
	outline: str = "black",
) -> None:
	stroke = _clamp_int(2 * scale, 1, 5)
	stem_width = _clamp_int(4 * scale, 2, 8)
	stem_h = 150 * scale
	tip_y = base_y - stem_h
	canvas.create_line(x, base_y, x, tip_y + 10 * scale, fill=stem_color, width=stem_width, smooth=True)
	# Simple layered petals (cartoon-style)
	r = 34 * scale
	canvas.create_oval(x - r, tip_y - r, x + r, tip_y + r, fill=petal_color, outline=outline, width=stroke)
	canvas.create_oval(
		x - r * 0.75,
		tip_y - r * 0.55,
		x + r * 0.25,
		tip_y + r * 0.65,
		fill=petal_shadow,
		outline="",
	)
	canvas.create_oval(
		x - r * 0.25,
		tip_y - r * 0.25,
		x + r * 0.65,
		tip_y + r * 0.45,
		fill=petal_shadow,
		outline="",
	)
	inner = 14 * scale
	canvas.create_oval(
		x - inner,
		tip_y - inner,
		x + inner,
		tip_y + inner,
		fill=petal_color,
		outline=outline,
		width=stroke,
	)


def draw_bouquet(canvas: tk.Canvas) -> None:
	# Deterministic layout so the bouquet looks consistent.
	random.seed(7)
	base_y = HEIGHT - 50

	# Tulips resembling the screenshot.
	draw_tulip(canvas, 160, base_y, scale=1.05)
	draw_tulip(canvas, 250, base_y, scale=0.95, petal_main="#ffe066", petal_shade="#f59f00")
	draw_tulip(canvas, 340, base_y, scale=1.0)

	# Mixed bouquet cluster on the right.
	for _ in range(3):
		x = random.randint(470, 730)
		scale = random.uniform(0.75, 1.05)
		draw_daisy(canvas, x, base_y, scale=scale)

	for _ in range(2):
		x = random.randint(500, 760)
		scale = random.uniform(0.8, 1.1)
		draw_rose(canvas, x, base_y, scale=scale)

	# A couple extra tulips for a fuller bouquet.
	for _ in range(2):
		x = random.randint(430, 760)
		scale = random.uniform(0.7, 0.95)
		draw_tulip(canvas, x, base_y, scale=scale, petal_main="#ffd43b", petal_shade="#e67700")


def main() -> None:
	root = tk.Tk()
	root.title("Flower Bouquet")

	canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="black", highlightthickness=0)
	canvas.pack(fill=tk.BOTH, expand=True)

	draw_background(canvas)
	draw_bouquet(canvas)
	root.mainloop()


if __name__ == "__main__":
	main()
