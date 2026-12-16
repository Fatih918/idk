"""Tests for the Pillow image-to-ASCII pipeline and animation timing."""

import tempfile
import unittest
from pathlib import Path

from PIL import Image, ImageDraw

from src.character.ascii_converter import image_to_ascii
from src.character.gojo import (
    ASCII_COLUMNS,
    ASCII_ROWS,
    GOJO_ART,
    _REFERENCE_IMAGE,
    GojoAssembly,
)


class GojoAsciiConversionTests(unittest.TestCase):
    def test_reference_image_generates_a_fixed_width_portrait(self):
        self.assertTrue(_REFERENCE_IMAGE.is_file(), _REFERENCE_IMAGE)
        self.assertEqual(len(GOJO_ART), ASCII_ROWS)
        self.assertGreater(ASCII_COLUMNS, 80)
        self.assertTrue(all(len(row) == ASCII_COLUMNS for row in GOJO_ART))
        self.assertGreater(len(set("".join(GOJO_ART))), 8)

    def test_dark_regions_map_to_denser_glyphs(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "contrast.png"
            image = Image.new("L", (80, 40), 255)
            draw = ImageDraw.Draw(image)
            draw.rectangle((0, 0, 39, 39), fill=0)
            image.save(path)

            art = image_to_ascii(path, columns=40, cell_aspect=1.0)
            self.assertEqual(len(art), 20)
            self.assertTrue(all(len(row) == 40 for row in art))
            self.assertGreater(art[10][5], art[10][30])

    def test_converter_rejects_invalid_dimensions(self):
        with self.assertRaises(ValueError):
            image_to_ascii(_REFERENCE_IMAGE, columns=4)


class GojoAssemblyTimingTests(unittest.TestCase):
    def test_smoothstep_clamps_and_interpolates(self):
        self.assertEqual(GojoAssembly._smoothstep(1.0, 3.0, 0.0), 0.0)
        self.assertEqual(GojoAssembly._smoothstep(1.0, 3.0, 4.0), 1.0)
        self.assertAlmostEqual(GojoAssembly._smoothstep(1.0, 3.0, 2.0), 0.5)

    def test_zero_length_interval_is_deterministic(self):
        self.assertEqual(GojoAssembly._smoothstep(2.0, 2.0, 1.0), 0.0)
        self.assertEqual(GojoAssembly._smoothstep(2.0, 2.0, 2.0), 1.0)


if __name__ == "__main__":
    unittest.main()
