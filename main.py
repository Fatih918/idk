from __future__ import annotations

import math
import random

from ursina import (
    AmbientLight,
    DirectionalLight,
    EditorCamera,
    Entity,
    Mesh,
    PointLight,
    Sky,
    Text,
    Ursina,
    Vec3,
    color,
    held_keys,
    time,
    window,
)


# ---------------------------------------------------------------------------
# Application and scene setup
# ---------------------------------------------------------------------------
app = Ursina()
window.title = "NEON CORE // Procedural 3D"
window.borderless = False
window.fullscreen = False
window.size = (1280, 800)
window.color = color.rgb(5, 7, 18)
window.exit_button.visible = False
window.fps_counter.enabled = True

Sky(color=color.rgb(5, 7, 18))
AmbientLight(color=color.rgba(100, 115, 170, 0.35))
sun = DirectionalLight()
sun.look_at(Vec3(1, -2, -1))
PointLight(parent=Entity(position=(0, 2, -2)), color=color.rgba(60, 170, 255, 2))

camera.position = (0, 2.2, -14)
camera.look_at(Vec3(0, 0, 0))
EditorCamera()


# ---------------------------------------------------------------------------
# Procedural torus mesh — no external 3D model required
# ---------------------------------------------------------------------------
def make_torus(major_radius: float, minor_radius: float,
               major_segments: int = 96, minor_segments: int = 12) -> Mesh:
    vertices = []
    triangles = []

    for i in range(major_segments):
        u = 2 * math.pi * i / major_segments
        for j in range(minor_segments):
            v = 2 * math.pi * j / minor_segments
            radius = major_radius + minor_radius * math.cos(v)
            vertices.append((
                radius * math.cos(u),
                minor_radius * math.sin(v),
                radius * math.sin(u),
            ))

    for i in range(major_segments):
        for j in range(minor_segments):
            a = i * minor_segments + j
            b = ((i + 1) % major_segments) * minor_segments + j
            c = ((i + 1) % major_segments) * minor_segments + (j + 1) % minor_segments
            d = i * minor_segments + (j + 1) % minor_segments
            triangles.extend(((a, b, c), (a, c, d)))

    return Mesh(vertices=vertices, triangles=triangles, mode="triangle")


# ---------------------------------------------------------------------------
# Energy core
# ---------------------------------------------------------------------------
core_rig = Entity()
core = Entity(
    parent=core_rig,
    model="sphere",
    scale=1.45,
    color=color.rgb(35, 150, 255),
)
core_glow = Entity(
    parent=core_rig,
    model="sphere",
    scale=1.72,
    color=color.rgba(25, 110, 255, 35),
)
inner_core = Entity(
    parent=core_rig,
    model="sphere",
    scale=0.72,
    color=color.rgb(115, 225, 255),
)
core_light = PointLight(parent=core_rig, color=color.rgba(50, 155, 255, 2.5))
core_light.position = (0, 0, 0)

# Fine latitude/longitude lines give the core a technical, sci-fi surface.
for index in range(5):
    latitude = -0.8 + index * 0.4
    ring = Entity(
        parent=core_rig,
        model=make_torus(1.44 * math.sqrt(1 - latitude ** 2), 0.009),
        position=(0, latitude * 1.45, 0),
        rotation_x=90,
        color=color.rgba(150, 230, 255, 150),
    )


# ---------------------------------------------------------------------------
# Three orbital rings
# ---------------------------------------------------------------------------
ring_specs = [
    (2.35, 0.035, (68, 205, 255), (18, 0, 24)),
    (2.85, 0.025, (180, 90, 255), (68, 25, -12)),
    (3.35, 0.018, (55, 255, 205), (-35, 55, 32)),
]
orbit_rings = []
for radius, thickness, rgb, rotation in ring_specs:
    orbit = Entity(
        model=make_torus(radius, thickness),
        rotation=rotation,
        color=color.rgb(*rgb),
    )
    orbit_rings.append(orbit)


# ---------------------------------------------------------------------------
# Floating particles in a spherical volume
# ---------------------------------------------------------------------------
random.seed(23)
particles = []
for _ in range(115):
    direction = Vec3(
        random.uniform(-1, 1),
        random.uniform(-1, 1),
        random.uniform(-1, 1),
    )
    if direction.length() < 0.01:
        direction = Vec3(0, 1, 0)
    direction = direction.normalized()
    radius = random.uniform(3.6, 7.5)
    particle = Entity(
        model="sphere",
        position=direction * radius,
        scale=random.uniform(0.018, 0.055),
        color=random.choice((
            color.rgb(70, 190, 255),
            color.rgb(175, 100, 255),
            color.rgb(80, 255, 215),
        )),
    )
    particles.append({
        "entity": particle,
        "origin": Vec3(particle.position),
        "phase": random.uniform(0, math.tau),
        "speed": random.uniform(0.35, 1.2),
        "amplitude": random.uniform(0.08, 0.35),
    })


# Decorative floor grid
grid = Entity(
    model="plane",
    scale=32,
    position=(0, -4.2, 0),
    rotation_x=0,
    color=color.rgb(8, 13, 29),
)
grid_grid = Entity(
    model="grid",
    scale=32,
    position=(0, -4.18, 0),
    color=color.rgba(35, 95, 145, 90),
)


# HUD
title = Text(
    text="N E O N   C O R E",
    origin=(0, 0),
    position=(0, 0.45),
    scale=1.35,
    color=color.rgb(125, 220, 255),
)
subtitle = Text(
    text="PROCEDURAL 3D  /  PYTHON + URSINA",
    origin=(0, 0),
    position=(0, 0.405),
    scale=0.72,
    color=color.rgb(115, 145, 190),
)
hint = Text(
    text="SPACE  pause animation     |     RIGHT MOUSE  orbit     |     SCROLL  zoom",
    origin=(0, 0),
    position=(0, -0.46),
    scale=0.68,
    color=color.rgb(120, 145, 180),
)

paused = False
elapsed = 0.0


def input(key):
    global paused
    if key == "space":
        paused = not paused
        hint.text = (
            "ANIMATION PAUSED  |  SPACE to resume"
            if paused else
            "SPACE  pause animation     |     RIGHT MOUSE  orbit     |     SCROLL  zoom"
        )
    elif key == "r":
        camera.position = (0, 2.2, -14)
        camera.look_at(Vec3(0, 0, 0))


def update():
    global elapsed
    if paused:
        return

    dt = time.dt
    elapsed += dt

    core_rig.rotation_y += 22 * dt
    core_rig.rotation_x = math.sin(elapsed * 0.45) * 8
    pulse = 1.0 + math.sin(elapsed * 2.4) * 0.035
    core.scale = 1.45 * pulse
    core_glow.scale = 1.72 * (1.0 + math.sin(elapsed * 2.4) * 0.06)
    inner_core.rotation_y -= 35 * dt

    orbit_rings[0].rotation_y += 24 * dt
    orbit_rings[1].rotation_z -= 18 * dt
    orbit_rings[2].rotation_x += 14 * dt
    orbit_rings[2].rotation_y += 10 * dt

    for item in particles:
        entity = item["entity"]
        phase = item["phase"] + elapsed * item["speed"]
        offset = math.sin(phase) * item["amplitude"]
        entity.position = item["origin"] + Vec3(
            math.cos(phase * 0.7) * offset,
            math.sin(phase) * item["amplitude"],
            math.cos(phase * 0.5) * offset,
        )


app.run()
