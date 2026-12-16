# Neon Particle Core — Python 3D Animation

A procedural real-time 3D scene built with Python and Ursina Engine.

## Features
- Glowing-style energy core with layered spheres
- Three animated orbital rings
- Procedurally placed floating particles
- Camera orbit controls and cinematic movement
- No external 3D assets required

## Requirements
- Python 3.10–3.12 recommended
- A desktop environment with OpenGL support

## Run

Run these commands from the repository root:

```powershell
cd projects/neon-particle-core
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python main.py
```

## Controls
- Mouse: orbit camera (hold right mouse button)
- WASD: move camera
- Scroll: zoom
- Space: pause/resume animation
- R: reset camera
- Esc: quit

The scene is generated entirely in code; no model downloads are needed.
