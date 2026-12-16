# Domain Expansion Simulator

A local keyboard-driven visual experiment built with Panda3D.

## Current status

- M0: technical specification documented.
- M1: Panda3D window, dark scene, and terminal-style HUD implemented.
- M2: Gojo ASCII is generated from the bundled `Assets/Gojo-Attack.jpeg`; local visual acceptance is pending.
- M3+: not implemented yet.

## Controls

- `1`: assemble Gojo from scattered ASCII glyphs.
- `R`: reset the character sequence.
- `Space`: pause / resume the active assembly.
- `Esc`: exit.

## Requirements

- Python version supported by the installed Panda3D release.
- Panda3D and Pillow runtime dependencies from `requirements.txt` (Pillow converts the bundled reference to ASCII at startup).

## Run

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

## Development principles

- No external asset upload is required.
- Character ASCII art and technique effects are authored or generated procedurally.
- Sequence transitions will be state-validated in M3.
- Visual animations use delta time and support cleanup, pause, and reset.
