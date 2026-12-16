from __future__ import annotations

import math
import sys
from pathlib import Path

from ursina import (
    AmbientLight,
    DirectionalLight,
    EditorCamera,
    Entity,
    PointLight,
    Sky,
    Text,
    Ursina,
    Vec3,
    camera,
    color,
    time,
    window,
)

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

from domain_expansion.ascii_art import CHARACTER_NAMES, DOMAIN_NAMES, PORTRAITS
from domain_expansion.domains import DomainStructures
from domain_expansion.particles import DomainParticles
from settings import TRANSITION_SECONDS, WINDOW_SIZE


app = Ursina()
window.title = "DOMAIN EXPANSION // Python Particle Lab"
window.borderless = False
window.fullscreen = False
window.size = WINDOW_SIZE
window.color = color.rgb(3, 4, 12)
window.exit_button.visible = False
window.fps_counter.enabled = True

Sky(color=color.rgb(3, 4, 12))
AmbientLight(color=color.rgb(115, 120, 165))
key_light = DirectionalLight()
key_light.look_at(Vec3(1, -2, -1))
domain_light = PointLight(parent=Entity(position=(0, 2, -3)), color=color.rgb(255, 55, 65))

camera.position = (0, 2.0, -15)
camera.look_at(Vec3(0, 0, 0))
EditorCamera()

# A dark circular platform gives the particle field a visual anchor.
Entity(
    model="cylinder",
    position=(0, -3.7, 0),
    scale=(11, 0.18, 11),
    color=color.rgb(9, 10, 22),
)
Entity(
    model="plane",
    position=(0, -3.82, 0),
    scale=45,
    color=color.rgb(5, 6, 14),
)

particles = DomainParticles()
structures = DomainStructures()
structures.set_mode("none")

mode = "sukuna"
domain_active = False
elapsed = 0.0
transition_elapsed = TRANSITION_SECONDS
paused = False

portrait = Text(
    text=PORTRAITS[mode],
    position=(-0.86, 0.30),
    origin=(-0.5, 0.5),
    scale=0.55,
    color=color.rgb(255, 105, 110),
)
character_label = Text(
    text=CHARACTER_NAMES[mode],
    position=(-0.86, -0.13),
    origin=(-0.5, 0),
    scale=0.9,
    color=color.rgb(255, 90, 100),
)
domain_label = Text(
    text="SELECT YOUR DOMAIN",
    position=(0, 0.43),
    origin=(0, 0),
    scale=1.35,
    color=color.rgb(255, 70, 80),
)
subtitle = Text(
    text="X  SUKUNA     /     G  GOJO",
    position=(0, 0.37),
    origin=(0, 0),
    scale=0.72,
    color=color.rgb(180, 190, 220),
)
status = Text(
    text="PRESS X OR G TO OPEN A DOMAIN",
    position=(0, -0.46),
    origin=(0, 0),
    scale=0.68,
    color=color.rgb(145, 155, 185),
)
footer = Text(
    text="PROCEDURAL 3D PARTICLES  //  NO EXTERNAL ASSETS",
    position=(0, -0.485),
    origin=(0, 0),
    scale=0.55,
    color=color.rgb(90, 105, 140),
)


def activate_domain(next_mode: str) -> None:
    global mode, transition_elapsed, domain_active

    if next_mode == mode and domain_active:
        return

    mode = next_mode
    domain_active = True
    transition_elapsed = 0.0
    structures.set_mode(mode)
    particles.set_palette(mode)

    if mode == "sukuna":
        portrait.color = color.rgb(255, 105, 110)
        character_label.color = color.rgb(255, 90, 100)
        domain_label.color = color.rgb(255, 70, 80)
        subtitle.text = "X  SUKUNA     /     G  GOJO"
        domain_light.color = color.rgb(255, 55, 65)
    else:
        portrait.color = color.rgb(145, 190, 255)
        character_label.color = color.rgb(125, 175, 255)
        domain_label.color = color.rgb(130, 170, 255)
        domain_light.color = color.rgb(95, 145, 255)
        subtitle.text = "X  SUKUNA     /     G  GOJO"

    portrait.text = PORTRAITS[mode]
    character_label.text = CHARACTER_NAMES[mode]
    domain_label.text = DOMAIN_NAMES[mode]
    status.text = "DOMAIN EXPANSION ACTIVATED"


def input(key: str) -> None:
    global paused

    if key == "x":
        activate_domain("sukuna")
    elif key == "g":
        activate_domain("gojo")
    elif key == "space":
        paused = not paused
        status.text = "ANIMATION PAUSED" if paused else "DOMAIN ACTIVE"
    elif key == "r":
        camera.position = (0, 2.0, -15)
        camera.look_at(Vec3(0, 0, 0))


def update() -> None:
    global elapsed, transition_elapsed

    if paused:
        return

    dt = time.dt
    elapsed += dt
    transition_elapsed += dt

    if domain_active:
        particles.update(mode, elapsed, transition_elapsed)
        structures.update(dt)

    # Subtle camera-facing energy pulse; particle motion remains the main effect.
    pulse = 1.0 + math.sin(elapsed * 1.8) * 0.025
    for entity in structures.gojo:
        entity.scale = pulse


if __name__ == "__main__":
    app.run()
