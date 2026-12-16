# Domain Expansion Simulator

A fullscreen, keyboard-driven Gojo ASCII presentation built with Panda3D.

## Visual direction

- Fullscreen window with a pure black background.
- Gojo is the only on-screen element; no HUD, title, status panel, or decorative information.
- The bundled attack reference is converted to ASCII while preserving its source aspect ratio and leaving bright background areas transparent.
- The character assembles from scattered glyphs.

## Controls

- `1`: assemble Gojo.
- `R`: reset.
- `Space`: pause / resume assembly.
- `Esc`: exit fullscreen.

## Requirements

Install the dependencies from `requirements.txt`:

```powershell
python -m pip install -r requirements.txt
python main.py
```

## Tests

```powershell
python -m unittest discover -s tests -v
```

## Specification

See [Domain Expansion Simulator Technical Specification](docs/domain-expansion-specification.md).
