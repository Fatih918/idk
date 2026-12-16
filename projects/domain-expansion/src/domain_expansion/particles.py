"""Procedural particle fields for the two domain visual styles."""

from __future__ import annotations

import math
import random

from ursina import Entity, Vec3, color

from settings import PARTICLE_COUNT, PARTICLE_SIZE


PALETTES = {
    "sukuna": (
        color.rgb(255, 45, 55),
        color.rgb(170, 12, 28),
        color.rgb(255, 125, 80),
        color.rgb(75, 8, 18),
    ),
    "gojo": (
        color.rgb(75, 190, 255),
        color.rgb(155, 115, 255),
        color.rgb(225, 245, 255),
        color.rgb(65, 85, 255),
    ),
}


class DomainParticles:
    """A reusable pool of particles whose positions are computed each frame."""

    def __init__(self, count: int = PARTICLE_COUNT) -> None:
        rng = random.Random(91)
        self.items = []

        for index in range(count):
            particle = Entity(
                model="sphere",
                scale=PARTICLE_SIZE * rng.uniform(0.45, 1.45),
                color=color.white,
            )
            self.items.append(
                {
                    "entity": particle,
                    "phase": rng.uniform(0.0, math.tau),
                    "speed": rng.uniform(0.35, 1.25),
                    "height": rng.uniform(-1.0, 1.0),
                    "radius": rng.uniform(1.8, 4.7),
                    "seed": rng.uniform(0.0, math.tau),
                    "band": index % 5,
                }
            )

        self.set_palette("sukuna")

    def set_palette(self, mode: str) -> None:
        palette = PALETTES[mode]
        for index, item in enumerate(self.items):
            item["entity"].color = palette[index % len(palette)]

    def update(self, mode: str, elapsed: float, transition: float = 0.0) -> None:
        """Update particle positions; transition adds an outward activation burst."""
        for item in self.items:
            phase = item["phase"] + elapsed * item["speed"]
            seed = item["seed"]
            radius = item["radius"]
            band = item["band"]

            if mode == "sukuna":
                # Layered cylindrical vortex: a shrine-like domain silhouette.
                angle = phase + band * 0.24
                y = item["height"] * 3.15 + math.sin(phase * 1.7 + seed) * 0.22
                r = radius * 0.72 + math.sin(phase * 2.0 + seed) * 0.32
                x = math.cos(angle) * r
                z = math.sin(angle) * r
                # A few tall particle columns suggest the shrine's pillars.
                if band == 0:
                    y = item["height"] * 4.0
                    r *= 0.72
            else:
                # Expanding cosmic shell with a slow spiral around its center.
                angle = phase * 0.55 + seed
                latitude = math.asin(max(-0.98, min(0.98, item["height"])))
                r = radius * 0.78 + math.sin(phase * 1.4 + seed) * 0.38
                x = math.cos(latitude) * math.cos(angle) * r
                y = math.sin(latitude) * r
                z = math.cos(latitude) * math.sin(angle) * r
                # Extra vertical drift makes the field feel weightless.
                y += math.sin(phase + seed) * 0.28

            burst = max(0.0, 1.0 - transition / 0.75)
            if burst:
                direction = Vec3(x, y, z)
                if direction.length() > 0.001:
                    direction = direction.normalized()
                    x += direction.x * burst * 2.5
                    y += direction.y * burst * 2.5
                    z += direction.z * burst * 2.5

            item["entity"].position = Vec3(x, y, z)
