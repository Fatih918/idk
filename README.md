# Domain Expansion Simulator

A local keyboard-driven visual experiment built with Panda3D.

## Current status

- M0: technical specification documented.
- M1: Panda3D window and terminal-style bootstrap HUD implemented; manual runtime verification is still required.
- M2+: not implemented yet.

## Requirements

- Python version supported by the installed Panda3D release.
- Panda3D runtime dependency from `requirements.txt`.

## Run

```bash
python -m pip install -r requirements.txt
python main.py
```

Press `ESC` to close the application.

## Specification

See [Domain Expansion Simulator Technical Specification](docs/domain-expansion-specification.md).

## Development principles

- No external asset upload is required.
- Character ASCII art and technique effects will be authored or generated procedurally.
- Sequence transitions are state-validated.
- Visual animations must be time-based and support cleanup, pause, and reset.
