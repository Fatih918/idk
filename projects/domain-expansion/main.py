from ursina import Ursina, Entity, Text, camera, color, window, Vec3

app = Ursina()
window.title = "DOMAIN EXPANSION // Render Recovery"
window.borderless = False
window.fullscreen = False
window.size = (1200, 680)
window.color = color.rgb(8, 10, 24)
window.exit_button.visible = False
window.fps_counter.enabled = True

camera.position = (0, 0, -10)
camera.look_at(Vec3(0, 0, 0))

# Known-good baseline: keep the first frame independent from custom meshes,
# lights, particle pools, and external model names.
platform = Entity(
    model="cube",
    position=(0, -2.5, 0),
    scale=(8, 0.2, 4),
    color=color.rgb(25, 28, 48),
)

core = Entity(
    model="cube",
    position=(0, 0, 0),
    scale=1.5,
    color=color.rgb(190, 25, 45),
)

title = Text(
    text="DOMAIN EXPANSION",
    position=(-0.35, 0.42),
    scale=1.5,
    color=color.white,
)
hint = Text(
    text="X: SUKUNA    G: GOJO    R: RESET    ESC: EXIT",
    position=(-0.42, 0.34),
    scale=0.8,
    color=color.azure,
)
status = Text(
    text="RENDER RECOVERY MODE",
    position=(-0.22, -0.42),
    scale=0.9,
    color=color.white,
)

mode = "idle"
elapsed = 0.0


def input(key):
    global mode
    if key == "x":
        mode = "sukuna"
        core.color = color.rgb(255, 35, 45)
        core.scale = (1.5, 2.2, 1.5)
        status.text = "SUKUNA // MALEVOLENT SHRINE"
    elif key == "g":
        mode = "gojo"
        core.color = color.rgb(70, 170, 255)
        core.scale = 2.0
        status.text = "GOJO // UNLIMITED VOID"
    elif key == "r":
        mode = "idle"
        core.color = color.rgb(190, 25, 45)
        core.scale = 1.5
        status.text = "RENDER RECOVERY MODE"
        camera.position = (0, 0, -10)
        camera.look_at(Vec3(0, 0, 0))
    elif key == "escape":
        app.quit()


def update():
    global elapsed
    elapsed += 1
    core.rotation_y += 25 * (1 / 60)


if __name__ == "__main__":
    app.run()
