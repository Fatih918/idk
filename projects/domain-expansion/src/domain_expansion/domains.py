"""Simple geometric accents that complement the procedural particle domains."""

from __future__ import annotations

import math

from ursina import Entity, Mesh, color


def make_torus(major_radius: float, minor_radius: float,
               major_segments: int = 72, minor_segments: int = 8) -> Mesh:
    vertices = []
    triangles = []

    for i in range(major_segments):
        u = math.tau * i / major_segments
        for j in range(minor_segments):
            v = math.tau * j / minor_segments
            ring_radius = major_radius + minor_radius * math.cos(v)
            vertices.append((
                ring_radius * math.cos(u),
                minor_radius * math.sin(v),
                ring_radius * math.sin(u),
            ))

    for i in range(major_segments):
        for j in range(minor_segments):
            a = i * minor_segments + j
            b = ((i + 1) % major_segments) * minor_segments + j
            c = ((i + 1) % major_segments) * minor_segments + (j + 1) % minor_segments
            d = i * minor_segments + (j + 1) % minor_segments
            triangles.extend(((a, b, c), (a, c, d)))

    return Mesh(vertices=vertices, triangles=triangles, mode="triangle")


class DomainStructures:
    def __init__(self) -> None:
        self.sukuna = []
        self.gojo = []

        # Shrine-like silhouette assembled from primitives, not a downloaded model.
        red = color.rgb(145, 18, 32)
        dark_red = color.rgb(65, 8, 18)
        for x in (-1.35, 1.35):
            for z in (-0.85, 0.85):
                self.sukuna.append(
                    Entity(model="cube", position=(x, 0.55, z),
                           scale=(0.16, 2.5, 0.16), color=red)
                )
        self.sukuna.extend([
            Entity(model="cube", position=(0, 1.82, 0),
                   scale=(3.2, 0.18, 2.35), color=dark_red),
            Entity(model="cube", position=(0, 2.12, 0),
                   scale=(2.7, 0.14, 1.9), color=red),
            Entity(model="cube", position=(0, 2.38, 0),
                   scale=(2.0, 0.12, 1.45), color=dark_red),
            Entity(model=make_torus(2.0, 0.025), position=(0, -1.8, 0),
                   rotation_x=90, color=color.rgb(255, 55, 65)),
        ])

        # Gojo's domain is represented by layered orbital shells.
        for radius, thickness, tint, rotation in (
            (2.6, 0.025, color.rgb(75, 180, 255), (20, 0, 25)),
            (3.25, 0.018, color.rgb(155, 120, 255), (65, 15, 0)),
            (3.8, 0.014, color.rgb(210, 240, 255), (0, 55, 35)),
        ):
            self.gojo.append(
                Entity(model=make_torus(radius, thickness), rotation=rotation, color=tint)
            )

        self.set_mode("sukuna")

    def set_mode(self, mode: str) -> None:
        for entity in self.sukuna:
            entity.enabled = mode == "sukuna"
        for entity in self.gojo:
            entity.enabled = mode == "gojo"

    def update(self, dt: float) -> None:
        for index, entity in enumerate(self.gojo):
            entity.rotation_y += (8 + index * 4) * dt
            entity.rotation_x += (3 + index * 2) * dt
        for index, entity in enumerate(self.sukuna):
            if entity.model == "torus":
                entity.rotation_y += (8 + index * 3) * dt
