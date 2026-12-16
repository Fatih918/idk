"""Panda3D application bootstrap for the simulator."""

from direct.showbase.ShowBase import ShowBase
from panda3d.core import TextNode, loadPrcFileData


WINDOW_TITLE = "Domain Expansion Simulator"
WINDOW_WIDTH = 1280
WINDOW_HEIGHT = 720

# Configure the window before ShowBase initializes Panda3D.
loadPrcFileData(
    "",
    "\n".join(
        (
            f"window-title {WINDOW_TITLE}",
            f"win-size {WINDOW_WIDTH} {WINDOW_HEIGHT}",
            "sync-video true",
            "show-frame-rate-meter false",
        )
    ),
)


class SimulatorApp(ShowBase):
    """Minimal dark scene with a visible terminal-style HUD."""

    def __init__(self) -> None:
        super().__init__()
        self.disableMouse()
        self.setBackgroundColor(0.025, 0.03, 0.045, 1.0)
        self._create_bootstrap_hud()
        self.accept("escape", self.userExit)

    def _create_bootstrap_hud(self) -> None:
        title = TextNode("simulator-title")
        title.setText("DOMAIN EXPANSION // SIMULATOR")
        title.setAlign(TextNode.ALeft)
        title.setTextColor(0.55, 0.9, 0.78, 1.0)
        title_path = self.aspect2d.attachNewNode(title)
        title_path.setScale(0.055)
        title_path.setPos(-1.22, 0, 0.82)

        status = TextNode("simulator-status")
        status.setText(
            "ENGINE: PANDA3D\n"
            "SCENE: INITIALIZED\n"
            "SEQUENCE: IDLE\n\n"
            "M1 BOOTSTRAP READY\n"
            "PRESS ESC TO EXIT"
        )
        status.setAlign(TextNode.ALeft)
        status.setTextColor(0.78, 0.82, 0.9, 1.0)
        status.setLineHeight(1.35)
        status_path = self.aspect2d.attachNewNode(status)
        status_path.setScale(0.038)
        status_path.setPos(-1.22, 0, 0.62)


def run() -> None:
    app = SimulatorApp()
    app.run()
