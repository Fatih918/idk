from ursina import (
    Ursina, Entity, Text, camera, color, window, Vec3, time, application
)

app = Ursina()
window.title = "DOMAIN EXPANSION // Hollow Purple"
window.borderless = False
window.fullscreen = False
window.size = (1200, 680)
window.color = color.rgb(8, 10, 24)
window.exit_button.visible = False
window.fps_counter.enabled = True

camera.position = (0, 0, -10)
camera.look_at(Vec3(0, 0, 0))

platform = Entity(
    model="cube",
    position=(0, -2.5, 0),
    scale=(8, 0.2, 4),
    color=color.rgb(25, 28, 48),
)

# Sukuna placeholder remains available on X.
sukuna_core = Entity(
    model="cube",
    position=(0, 0, 0),
    scale=1.5,
    color=color.rgb(190, 25, 45),
)

# Gojo's Hollow Purple: a single procedural energy orb, hidden until G is pressed.
hollow_purple = Entity(
    model="sphere",
    position=(0, 0, 0),
    scale=2.0,
    color=color.rgb(155, 55, 255),
    enabled=False,
)
purple_inner = Entity(
    parent=hollow_purple,
    model="sphere",
    scale=0.62,
    color=color.rgb(220, 185, 255),
)

title = Text(
    text="DOMAIN EXPANSION",
    position=(-0.35, 0.42),
    scale=1.5,
    color=color.white,
)
hint = Text(
    text="X: SUKUNA    G: HOLLOW PURPLE    R: RESET    ESC: EXIT",
    position=(-0.48, 0.34),
    scale=0.8,
    color=color.azure,
)
status = Text(
    text="PRESS G TO SUMMON HOLLOW PURPLE",
    position=(-0.30, -0.42),
    scale=0.9,
    color=color.white,
)

mode = "idle"
elapsed = 0.0


def input(key):
    global mode

    if key == "x":
        mode = "sukuna"
        sukuna_core.enabled = True
        hollow_purple.enabled = False
        status.text = "SUKUNA // MALEVOLENT SHRINE"
    elif key == "g":
        mode = "hollow_purple"
        sukuna_core.enabled = False
        hollow_purple.enabled = True
        status.text = "GOJO // HOLLOW PURPLE"
    elif key == "r":
        mode = "idle"
        sukuna_core.enabled = True
        hollow_purple.enabled = False
        status.text = "PRESS G TO SUMMON HOLLOW PURPLE"
        camera.position = (0, 0, -10)
        camera.look_at(Vec3(0, 0, 0))
    elif key == "escape":
        application.quit()


def update():
    global elapsed
    elapsed += time.dt

    if mode == "hollow_purple":
        pulse = 2.0 + 0.08 * __import__("math").sin(elapsed * 3.0)
        hollow_purple.scale = pulse
        hollow_purple.rotation_y += 35 * time.dt
        hollow_purple.rotation_x += 18 * time.dt


if __name__ == "__main__":
    app.run()
