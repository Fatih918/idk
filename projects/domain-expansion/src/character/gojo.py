"""Procedural ASCII portrait and assembly animation for Satoru Gojo."""

from __future__ import annotations

import random
from dataclasses import dataclass

from panda3d.core import TextNode


# Front-facing fan-made portrait: spiked hair, blindfold, lower face, collar.
GOJO_ART = (
    "                 /\\       /\\                 ",
    "           _____/  \\_____/  \\_____           ",
    "        .-'   _   _   _   _   _   '-.        ",
    "      .'   .-' \\_/ \\_/ \\_/ \\ '-.   '.      ",
    "     /  .-'                         '-.  \\     ",
    "    / .'      .-----------------.      '. \\    ",
    "   / /       /  /\\  /\\  /\\  /\\  \\       \\ \\   ",
    "  / /       /__/  \\/  \\/  \\/  \\__\\       \\ \\  ",
    " | |       /                         \\       | | ",
    " | |      |   .-------------------.   |      | | ",
    " | |      |  /=====================\\  |      | | ",
    " | |      | |=======================| |      | | ",
    " | |      |  \\=====================/  |      | | ",
    " | |      |   '-------------------'   |      | | ",
    " | |       \\       .-------.         /       | | ",
    " | |        '.     /  ___  \\      .'        | | ",
    " | |          '-._|  /   \\  |_.-'          | | ",
    "  \\ \\              \\  ___  /              / /  ",
    "   \\ '.             '.___.'             .' /   ",
    "    '. '-.          .-.___.-.          .-' .'    ",
    "      '-._'-.____.-'  /   \\  '-.____.-'_.-'      ",
    "           /  /\\     /_____\\     /\\  \\           ",
    "      ____/  /  \\___/|     |\\___/  \\  \\____      ",
    "     /      /        |  ___  |        \\      \\     ",
    "    /______/         | |   | |         \\______\\    ",
    "       / /           | |   | |           \\ \\       ",
    "      /_/            |_|   |_|            \\_\\      ",
)

_GLYPHS = " .,:;+=*#%@"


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
    """Low-node-count, deterministic ASCII assembly animation."""

    DURATION = 6.4

    def __init__(self, parent) -> None:
        self.parent = parent
        self.rows: list[_Row] = []
        self.elapsed = 0.0
        self.active = False
        self.complete = False
        self._rng = random.Random(42)

    def start(self) -> None:
        self.cleanup()
        self.elapsed = 0.0
        self.active = True
        self.complete = False
        self._rng.seed(42)

        line_height = 0.052
        scale = 0.032
        total_height = (len(GOJO_ART) - 1) * line_height
        top_z = total_height / 2 + 0.04
        left_x = -0.48

        for index, line in enumerate(GOJO_ART):
            text = TextNode(f"gojo-ascii-row-{index}")
            noise = self._randomized(line)
            text.setText(noise)
            text.setAlign(TextNode.ALeft)
            text.setTextColor(*self._row_color(index))
            path = self.parent.attachNewNode(text)
            path.setScale(scale)

            target_z = top_z - index * line_height
            start_x = self._rng.uniform(-1.25, 1.0)
            start_z = self._rng.uniform(-0.85, 0.85)
            path.setPos(start_x, 0, start_z)
            self.rows.append(
                _Row(path, line, left_x, target_z, start_x, start_z, noise)
            )

    def update(self, dt: float) -> None:
        if not self.active:
            return

        self.elapsed = min(self.elapsed + max(0.0, dt), self.DURATION)
        t = self.elapsed

        for index, row in enumerate(self.rows):
            gather = self._smoothstep(0.0, 2.15, t)
            x = row.start_x + (row.target_x - row.start_x) * gather
            z = row.start_z + (row.target_z - row.start_z) * gather
            row.node.setPos(x, 0, z)

            reveal_start = 1.45 + (index / max(1, len(self.rows) - 1)) * 3.0
            reveal = self._smoothstep(reveal_start, reveal_start + 0.68, t)
            visible = int(len(row.target) * reveal)
            row.node.node().setText(row.target[:visible] + row.noise[visible:])

            settle = self._smoothstep(4.5, self.DURATION, t)
            row.node.setX(x + (1.0 - settle) * 0.005 * (1 if index % 2 else -1))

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
        if index <= 8:
            return (0.9, 0.95, 1.0, 1.0)  # white hair
        if 9 <= index <= 13:
            return (0.48, 0.62, 0.78, 1.0)  # blindfold
        if 14 <= index <= 20:
            return (0.92, 0.94, 1.0, 1.0)  # face and neck
        return (0.48, 0.66, 0.9, 1.0)  # uniform
