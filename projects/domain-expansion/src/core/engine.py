"""Windowed black-canvas Panda3D presentation for the Gojo ASCII sequence."""

from direct.showbase.ShowBase import ShowBase
from panda3d.core import ClockObject, WindowProperties, loadPrcFileData

from src.character.gojo import GojoAssembly


WINDOW_TITLE = "Gojo — Domain Expansion"
loadPrcFileData(
    "",
    "\n".join(
        (
            f"window-title {WINDOW_TITLE}",
            "fullscreen false",
            "win-size 1280 720",
            "win-fixed-size false",
            "sync-video true",
            "show-frame-rate-meter false",
            "cursor-hidden true",
            "background-color 0 0 0 1",
        )
    ),
)


class SimulatorApp(ShowBase):
    """Minimal resizable window: black background and Gojo only."""

    def __init__(self) -> None:
        super().__init__()
        self.disableMouse()
        self.setBackgroundColor(0, 0, 0, 1)
        self._paused = False
        self.gojo = GojoAssembly(self.aspect2d)

        props = WindowProperties()
        props.setCursorHidden(True)
        self.win.requestProperties(props)

        self.accept("escape", self.userExit)
        self.accept("1", self._start_gojo)
        self.accept("r", self._reset_sequence)
        self.accept("space", self._toggle_pause)
        self.taskMgr.add(self._update_scene, "simulator-scene-update")

    def _start_gojo(self) -> None:
        if self.gojo.active or self.gojo.is_complete():
            return
        self._paused = False
        self.gojo.start()

    def _reset_sequence(self) -> None:
        self.gojo.reset()
        self._paused = False

    def _toggle_pause(self) -> None:
        if self.gojo.active:
            self._paused = not self._paused

    def _update_scene(self, task):
        if self.gojo.active and not self._paused:
            self.gojo.update(ClockObject.getGlobalClock().getDt())
        return task.cont


def run() -> None:
    app = SimulatorApp()
    app.run()
