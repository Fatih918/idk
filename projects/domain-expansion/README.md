# Domain Expansion Simulator

Interactive, code-generated 3D anime-inspired domain visualizer built with Python and Ursina.

This is a standalone experiment inside the `idk` playground repository. It does not need uploaded images, downloaded character models, textures, or other external assets.

## Run

Python 3.10–3.12 is recommended.

```powershell
cd projects/domain-expansion
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python main.py
```

On Linux/macOS, activate the virtual environment with:

```bash
source .venv/bin/activate
```

## Controls

| Key | Action |
| --- | --- |
| `X` | Activate Sukuna — Malevolent Shrine |
| `G` | Activate Gojo — Unlimited Void |
| `R` | Reset camera |
| `Space` | Pause / resume animation |
| `Esc` | Exit |

You can also orbit the camera with the right mouse button, move with WASD, and zoom with the scroll wheel.

## What is generated in code

- Character portraits rendered as text/ASCII-style glyph art.
- Domain particle fields generated procedurally at runtime.
- A particle-based shrine-like structure for Sukuna.
- A cosmic shell and orbital structures for Gojo.
- Animated transitions, particle motion, and lighting.

## Performance

The initial particle count is intentionally conservative for integrated graphics. If the scene runs slowly, lower `PARTICLE_COUNT` in `settings.py`.

## Project structure

```text
domain-expansion/
├── main.py
├── settings.py
├── requirements.txt
└── src/
    └── domain_expansion/
        ├── __init__.py
        ├── ascii_art.py
        ├── domains.py
        └── particles.py
```

This is a visual experiment, not a combat game or an exact recreation of the anime assets.
