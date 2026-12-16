"""Hand-authored ASCII portrait and assembly animation for Satoru Gojo."""

from __future__ import annotations

import random
from dataclasses import dataclass

from panda3d.core import TextNode


# Designed from the supplied Gojo reference: spiky hair, Six Eyes, dark collar,
# and the foreshortened hand reaching toward the viewer. This is intentionally
# authored ASCII art, not a pixel-to-character conversion.
_RAW_GOJO = r"""
                         .       /\\       .
                 .      /  \\   /  \\      .
              __/\\____/    \\_/    \\____/\\__
           .-'     _.-'  .-^^^^-.  '-._     '-.
         .'     .-'    .'  .--.  '.    '-.     '.
        /   _.-'      /  .'    '.  \\      '-._   \\
       / .-'         / .'  /\\   '. \\         '-. \\
      /_/           /_/   /  \\    \\_\\           \\_\\
       \\       _.-'  /  / /\\ \\    \\  '-._       /
        '.__.-'      /__/ /  \\ \\____\\     '-.__.'
              __..---'  .'    '.  '---..__
          _.-'         /  .--.  \\         '-._
        .'            / .'    '. \\            '.
       /             /_/  .--.  \\_\\             \\
      /                  /    \\                  \\
     |       .----.     /  /\\  \\     .----.       |
     |      / .--. \\   |  /  \\  |   / .--. \\      |
     |     | /    \\ |  | | () | |  | /    \\ |     |
     |     | \\____/ |  | |____| |  | \\____/ |     |
      \\     '.___.'    \\  \\__/  /    '.___.'     /
       '.                '.__.'                .'
         '-._       _..---.  .---.._       _.-'
             '----''       \\/       ''----'
                       .-''''-.
                  _.-'  /    \\  '-._
              _.-'     /  /\\  \\     '-._
           .-'        /__/  \\__\\        '-.
          /          /  /____\\  \\          \\
         /__________/__/      \\__\\__________\\
             /  _.-'  /  /\\  \\  '-._  \\
            /.-'     /__/  \\__\\     '-.\\
           /        /  /    \\  \\        \\
          /________/__/      \\__\\________\\

                         __
                   _..-''  ''-.._
              _.-''   _..----.._  ''-._
           .-'     .-'  .----.  '-.    '-.
          /       /    /      \\    \\      \\
         /       |    |  .--.  |    |      \\
        |        |    | /    \\ |    |       |
        |        |    | \\____/ |    |       |
         \\       \\    '.____.'    /       /
          '.       '-._        _.-'       .'
            '-._       ''----''       _.-'
                ''--..________..--''

             .-=========-.       .-=========-.
          .-'  _..---.._  '-. .-'  _..---.._  '-.
        .'   .'  .---.  '.   V   .'  .---.  '.   '.
       /    /   /     \\   \\     /   /     \\   \\    \\
      |    |   |  .-.  |   |   |   |  .-.  |   |    |
      |    |   | (   ) |   |   |   | (   ) |   |    |
       \\    \\   \\ '-' /   /     \\   \\ '-' /   /    /
        '.   '.  '---'  .'  / \\  '.  '---'  .'   .'
          '-._ '------' _.-'   '-._ '------' _.-'
               ''--..__..--'   '--..__..--''

                    /\\                 /\\
                   /  \\____     ____/  \\
              ____/        \\___/        \\____
          _.-'     .----.         .----.      '-._
        .'        /      \\_______/      \\        '.
       /         /   .--.         .--.    \\         \\
      |         |   /    \\       /    \\   |         |
      |         |  |  ()  |     |  ()  |  |         |
       \\        \\  \\____/       \\____/  /        /
        '.       '._                 _.'       .'
          '-._       ''--..___..--''       _.-'
              ''--..________________..--''

                         .-====-.
                      .-'  ____  '-.
                    .'    /    \\    '.
                   /     /  /\\  \\     \\
                  |     |  /  \\  |     |
                  |     | |    | |     |
                   \\     \\ \\__/ /     /
                    '.     '.__.'     .'
                      '-._        _.-'
                          ''----''

               .----.                       .----.
            .-'      '-.                 .-'      '-.
          .'  .------.  '.             .'  .------.  '.
         /   /        \\   \\___________/   /        \\   \\
        |   |          |                 |          |   |
        |   |          |      _____      |          |   |
         \\   \\        /   .-'     '-.   \\        /   /
          '.  '------'  .'             '.  '------'  .'
            '-.______.-'                 '-.______.-'
"""
GOJO_ART = tuple(line.rstrip() for line in _RAW_GOJO.strip("\n").splitlines())
ASCII_COLUMNS = max(len(line) for line in GOJO_ART)
GOJO_ART = tuple(line.ljust(ASCII_COLUMNS) for line in GOJO_ART)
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
    """Low-node-count, deterministic ASCII assembly animation."""

    DURATION = 5.8
    VIEWPORT_HEIGHT = 1.72

    def __init__(self, parent) -> None:
        self.parent = parent
        self.rows: list[_Row] = []
        self.elapsed = 0.0
        self.active = False
        self.complete = False
        self._rng = random.Random(42)
        self._line_height = self.VIEWPORT_HEIGHT / len(GOJO_ART)
        self._text_scale = self._line_height * 1.02

    def start(self) -> None:
        self.cleanup()
        self.elapsed = 0.0
        self.active = True
        self.complete = False
        self._rng.seed(42)

        top_z = self.VIEWPORT_HEIGHT / 2 - self._line_height / 2
        estimated_width = ASCII_COLUMNS * self._text_scale * 0.6
        left_x = -estimated_width / 2

        for index, line in enumerate(GOJO_ART):
            text = TextNode(f"gojo-ascii-row-{index}")
            noise = self._randomized(line)
            text.setText(noise)
            text.setAlign(TextNode.ALeft)
            text.setTextColor(*self._row_color(index))
            node = self.parent.attachNewNode(text)
            node.setScale(self._text_scale)

            target_z = top_z - index * self._line_height
            start_x = self._rng.uniform(-1.8, 1.8)
            start_z = self._rng.uniform(-1.0, 1.0)
            node.setPos(start_x, 0, start_z)
            self.rows.append(_Row(node, line, left_x, target_z, start_x, start_z, noise))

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

            reveal_start = 0.45 + (index / max(1, len(self.rows) - 1)) * 3.2
            reveal = self._smoothstep(reveal_start, reveal_start + 0.55, t)
            visible = int(len(row.target) * reveal)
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
        # The eye band is cyan; the rest of the portrait remains monochrome.
        ratio = index / max(1, ASCII_ROWS - 1)
        if 0.31 <= ratio <= 0.40:
            return (0.42, 0.82, 1.0, 1.0)
        return (0.91, 0.94, 0.98, 1.0)
