from ursina import Ursina, Entity, Text, camera, color, window

app = Ursina()

window.title = "Ursina Rendering Test"
window.size = (1000, 650)
window.color = color.rgb(15, 20, 40)

camera.position = (0, 0, -10)
camera.look_at((0, 0, 0))

Entity(
    model="cube",
    position=(0, 0, 0),
    scale=2,
    color=color.red,
)

Text(
    text="RENDERING TEST SUCCESS",
    position=(-0.35, 0.4),
    scale=1.5,
    color=color.white,
)

app.run()
