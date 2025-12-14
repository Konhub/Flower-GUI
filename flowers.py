"""Simple Tkinter GUI that sprouts animated flowers on a canvas."""

from __future__ import annotations

import math
import random
import tkinter as tk


WIDTH = 800
HEIGHT = 600
GROUND_HEIGHT = 60
TICK_MS = 50
MAX_FLOWERS = 18


class Flower:
	"""Represents one animated flower sprouting from the ground."""

	def __init__(self, canvas: tk.Canvas, ground_y: int) -> None:
		self.canvas = canvas
		self.base_y = ground_y
		self.x = random.randint(60, WIDTH - 60)
		self.max_height = random.randint(90, 160)
		self.growth_rate = random.randint(3, 6)
		self.current_height = 0
		self.stem_id = canvas.create_line(
			self.x,
			self.base_y,
			self.x,
			self.base_y,
			fill="#2f9e44",
			width=3,
			smooth=True,
		)
		self.petals: list[int] = []
		self.center_id: int | None = None
		self.wiggle_phase = random.random() * math.pi * 2

	def step(self) -> None:
		"""Advance growth; once fully grown, draw petals and sway gently."""
		if self.current_height < self.max_height:
			self.current_height = min(self.current_height + self.growth_rate, self.max_height)
			sway = math.sin(self.wiggle_phase) * 4
			self.canvas.coords(
				self.stem_id,
				self.x,
				self.base_y,
				self.x + sway,
				self.base_y - self.current_height,
			)
			self.wiggle_phase += 0.1
			return

		if not self.petals:
			self._bloom()
			return

		# Gentle idle sway for the bloom.
		self.wiggle_phase += 0.08
		offset = math.sin(self.wiggle_phase) * 2
		self.canvas.move(self.stem_id, offset / 3, 0)
		for petal_id in self.petals:
			self.canvas.move(petal_id, offset, 0)
		if self.center_id is not None:
			self.canvas.move(self.center_id, offset, 0)

	def _bloom(self) -> None:
		stem_coords = self.canvas.coords(self.stem_id)
		if len(stem_coords) < 4:
			return
		_, _, tip_x, tip_y = stem_coords
		petal_colors = ["#ff6b6b", "#f06595", "#845ef7", "#4dabf7"]
		radius = 12
		for i in range(6):
			angle = (math.pi * 2 / 6) * i
			dx = math.cos(angle) * radius * 1.8
			dy = math.sin(angle) * radius * 1.8
			petal = self.canvas.create_oval(
				tip_x + dx - radius,
				tip_y + dy - radius,
				tip_x + dx + radius,
				tip_y + dy + radius,
				fill=random.choice(petal_colors),
				outline="",
			)
			self.petals.append(petal)
		self.center_id = self.canvas.create_oval(
			tip_x - radius,
			tip_y - radius,
			tip_x + radius,
			tip_y + radius,
			fill="#ffd43b",
			outline="",
		)


def draw_ground(canvas: tk.Canvas) -> int:
	ground_y = HEIGHT - GROUND_HEIGHT
	canvas.create_rectangle(
		0,
		ground_y,
		WIDTH,
		HEIGHT,
		fill="#228be6",
		outline="",
	)
	canvas.create_rectangle(
		0,
		ground_y,
		WIDTH,
		HEIGHT,
		fill="#2b8a3e",
		outline="",
		stipple="gray50",
	)
	return ground_y


def main() -> None:
	root = tk.Tk()
	root.title("Flower Sprouts")

	canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="#e7f5ff")
	canvas.pack(fill=tk.BOTH, expand=True)

	ground_y = draw_ground(canvas)
	flowers: list[Flower] = []

	def maybe_spawn() -> None:
		if len(flowers) >= MAX_FLOWERS:
			return
		if random.random() < 0.35:
			flowers.append(Flower(canvas, ground_y))

	def tick() -> None:
		maybe_spawn()
		for flower in flowers:
			flower.step()
		root.after(TICK_MS, tick)

	tick()
	root.mainloop()


if __name__ == "__main__":
	main()
