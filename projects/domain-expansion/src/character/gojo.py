"""Pillow-derived ASCII portrait and assembly animation for Satoru Gojo."""

from __future__ import annotations

import random
from dataclasses import dataclass
from pathlib import Path

from panda3d.core import TextNode

from src.character.ascii_converter import image_to_ascii


_PROJECT_ROOT = Path(__file__).resolve().parents[2]
_REFERENCE_IMAGE = _PROJECT_ROOT / "Assets" / "Gojo-Attack.jpeg"
GOJO_ART = image_to_ascii(_REFERENCE_IMAGE)
ASCII_COLUMNS = len(GOJO_ART[0])
ASCII_ROWS = len(GOJO_ART)
_GLYPHS = ".,:;+=*#%@"


@dataclass
class _Row:
    node: object
    target: str
    target_x: float
    target_z: float
    start_x: float
    start_z: float
    noise: str


class GojoAssembly:
    """Animate the Pillow-generated ASCII portrait assembling in the viewport."""

    DURATION = 5.8
    VIEWPORT_HEIGHT = 1.72
    VIEWPORT_WIDTH = 2.65

    def __init__(self, parent) -> None:
        self.parent = parent
        self.rows: list[_Row] = []
        self.elapsed = 0.0
        self.active = False
        self.complete = False
        self._rng = random.Random(42)
        self._line_height = self.VIEWPORT_HEIGHT / ASCII_ROWS
        self._text_scale = 1.0

    def start(self) -> None:
        self.cleanup()
        self.elapsed = 0.0
        self.active = True
        self.complete = False
        self._rng.seed(42)

        prepared: list[tuple[TextNode, str, float]] = []
        max_width = 0.0
        for index, line in enumerate(GOJO_ART):
            text = TextNode(f"gojo-ascii-row-{index}")
            text.setText(line)
            text.setAlign(TextNode.ALeft)
            bounds = text.getTightBounds()
            width = (bounds[1].x - bounds[0].x) if bounds else 0.0
            max_width = max(max_width, width)
            prepared.append((text, line, width))

        if max_width <= 0:
            self.active = False
            return

        # Measure actual Panda3D glyph bounds instead of guessing a 0.6 width
        # multiplier. This keeps the portrait centered and prevents clipping.
        self._text_scale = min(
            self._line_height / 1.25,
            self.VIEWPORT_WIDTH / max_width,
        )
        top_z = self.VIEWPORT_HEIGHT / 2 - self._line_height / 2

        for index, (text, line, _width) in enumerate(prepared):
            bounds = text.getTightBounds()
            center_x = (bounds[0].x + bounds[1].x) / 2 if bounds else 0.0
            target_x = -center_x * self._text_scale
            noise = self._randomized(line)
            text.setText(noise)
            text.setTextColor(*self._row_color(index))
            node = self.parent.attachNewNode(text)
            node.setScale(self._text_scale)

            target_z = top_z - index * self._line_height
            start_x = self._rng.uniform(-1.8, 1.8)
            start_z = self._rng.uniform(-1.0, 1.0)
            node.setPos(start_x, 0, start_z)
            self.rows.append(
                _Row(node, line, target_x, target_z, start_x, start_z, noise)
            )

    def update(self, dt: float) -> None:
        if not self.active:
            return
        self.elapsed = min(self.elapsed + max(0.0, dt), self.DURATION)
        t = self.elapsed

        for index, row in enumerate(self.rows):
            gather = self._smoothstep(0.0, 2.0, t)
            x = row.start_x + (row.target_x - row.start_x) * gather
            z = row.start_z + (row.target_z - row.start_z) * gather
            row.node.setPos(x, 0, z)

            reveal_start = 0.35 + (index / max(1, len(self.rows) - 1)) * 3.3
            reveal = self._smoothstep(reveal_start, reveal_start + 0.6, t)
            visible = round(len(row.target) * reveal)
            row.node.node().setText(row.target[:visible] + row.noise[visible:])

            settle = self._smoothstep(4.2, self.DURATION, t)
            row.node.setX(x + (1.0 - settle) * 0.004 * (1 if index % 2 else -1))

        if self.elapsed >= self.DURATION:
            self.active = False
            self.complete = True
            for row in self.rows:
                row.node.setPos(row.target_x, 0, row.target_z)
                row.node.node().setText(row.target)

    def reset(self) -> None:
        self.cleanup()
        self.elapsed = 0.0
        self.active = False
        self.complete = False

    def cancel(self) -> None:
        self.reset()

    def cleanup(self) -> None:
        for row in self.rows:
            if not row.node.isEmpty():
                row.node.removeNode()
        self.rows.clear()

    def is_complete(self) -> bool:
        return self.complete

    @staticmethod
    def _smoothstep(start: float, end: float, value: float) -> float:
        if end <= start:
            return 1.0 if value >= end else 0.0
        t = max(0.0, min(1.0, (value - start) / (end - start)))
        return t * t * (3.0 - 2.0 * t)

    def _randomized(self, source: str) -> str:
        return "".join(
            char if char == " " or self._rng.random() > 0.48
            else self._rng.choice(_GLYPHS)
            for char in source
        )

    @staticmethod
    def _row_color(index: int) -> tuple[float, float, float, float]:
        # A restrained cyan accent around the eye region.
        ratio = index / max(1, ASCII_ROWS - 1)
        if 0.31 <= ratio <= 0.43:
            return (0.42, 0.82, 1.0, 1.0)
        return (0.91, 0.94, 0.98, 1.0)
