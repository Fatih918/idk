# Domain Expansion Simulator

A keyboard-driven Gojo ASCII presentation built with Panda3D and Pillow.

## Visual pipeline

1. Pillow loads `Assets/Gojo-Attack.jpeg`.
2. The converter applies grayscale, median filtering to suppress manga halftone noise, contrast normalization, and aspect-correct resizing.
3. Pixel intensity is mapped to a fixed-width ASCII density ramp.
4. Panda3D measures actual glyph bounds, centers the generated rows, and animates their assembly.

The reference image is read from the repository at runtime; no manual upload or external API is required.

## Controls

- `1`: assemble Gojo.
- `R`: reset.
- `Space`: pause / resume assembly.
- `Esc`: exit.

## Requirements

Install dependencies from `requirements.txt`:

```powershell
python -m pip install -r requirements.txt
python main.py
```

## Tests

```powershell
python -m unittest discover -s tests -v
```
