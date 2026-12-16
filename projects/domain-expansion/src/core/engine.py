"""Panda3D application bootstrap and M2 character presentation."""

from direct.showbase.ShowBase import ShowBase
from panda3d.core import ClockObject, TextNode, loadPrcFileData

from src.character.gojo import GojoAssembly


WINDOW_TITLE = "Domain Expansion Simulator"
WINDOW_WIDTH = 1280
WINDOW_HEIGHT = 720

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
    """Dark terminal-inspired scene with keyboard-driven ASCII assembly."""

    def __init__(self) -> None:
        super().__init__()
        self.disableMouse()
        self.setBackgroundColor(0.025, 0.03, 0.045, 1.0)
        self._paused = False
        self._create_bootstrap_hud()
        self.gojo = GojoAssembly(self.aspect2d)

        self.accept("escape", self.userExit)
        self.accept("1", self._start_gojo)
        self.accept("r", self._reset_sequence)
        self.accept("space", self._toggle_pause)
        self.taskMgr.add(self._update_scene, "simulator-scene-update")

    def _create_bootstrap_hud(self) -> None:
        title = TextNode("simulator-title")
        title.setText("DOMAIN EXPANSION // SIMULATOR")
        title.setAlign(TextNode.ALeft)
        title.setTextColor(0.55, 0.9, 0.78, 1.0)
        title_path = self.aspect2d.attachNewNode(title)
        title_path.setScale(0.045)
        title_path.setPos(-1.22, 0, 0.91)

        self._status = TextNode("simulator-status")
        self._status.setText(
            "ENGINE: PANDA3D\n"
            "SEQUENCE: IDLE\n"
            "INPUT: PRESS 1 TO ASSEMBLE GOJO"
        )
        self._status.setAlign(TextNode.ALeft)
        self._status.setTextColor(0.78, 0.82, 0.9, 1.0)
        status_path = self.aspect2d.attachNewNode(self._status)
        status_path.setScale(0.028)
        status_path.setPos(-1.22, 0, 0.82)

    def _start_gojo(self) -> None:
        if self.gojo.active or self.gojo.is_complete():
            self._set_status("SEQUENCE: GOJO ALREADY ASSEMBLED / IN PROGRESS")
            return
        self._paused = False
        self.gojo.start()
        self._set_status("SEQUENCE: GOJO ASSEMBLING...  |  SPACE: PAUSE  R: RESET")

    def _reset_sequence(self) -> None:
        self.gojo.reset()
        self._paused = False
        self._set_status("SEQUENCE: IDLE  |  PRESS 1 TO ASSEMBLE GOJO")

    def _toggle_pause(self) -> None:
        if not self.gojo.active:
            return
        self._paused = not self._paused
        self._set_status(
            "SEQUENCE: PAUSED  |  SPACE: RESUME  R: RESET"
            if self._paused
            else "SEQUENCE: GOJO ASSEMBLING...  |  SPACE: PAUSE  R: RESET"
        )

    def _update_scene(self, task):
        if self.gojo.active and not self._paused:
            self.gojo.update(ClockObject.getGlobalClock().getDt())
            if self.gojo.is_complete():
                self._set_status("SEQUENCE: GOJO READY  |  M2 COMPLETE")
        return task.cont

    def _set_status(self, message: str) -> None:
        self._status.setText("ENGINE: PANDA3D\n" + message + "\nESC: EXIT")


def run() -> None:
    app = SimulatorApp()
    app.run()
