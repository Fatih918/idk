"""Tests for image-derived ASCII character source and timing helpers."""

import unittest

from src.character.gojo import ASCII_COLUMNS, ASCII_ROWS, GOJO_ART, GojoAssembly


class GojoAssemblySourceTests(unittest.TestCase):
    def test_ascii_portrait_uses_the_full_reference_grid(self):
        self.assertEqual(len(GOJO_ART), ASCII_ROWS)
        self.assertTrue(all(len(row) == ASCII_COLUMNS for row in GOJO_ART))
        self.assertGreater(len(set("".join(GOJO_ART))), 5)

    def test_smoothstep_clamps_and_interpolates(self):
        self.assertEqual(GojoAssembly._smoothstep(1.0, 3.0, 0.0), 0.0)
        self.assertEqual(GojoAssembly._smoothstep(1.0, 3.0, 4.0), 1.0)
        self.assertAlmostEqual(GojoAssembly._smoothstep(1.0, 3.0, 2.0), 0.5)

    def test_zero_length_interval_is_deterministic(self):
        self.assertEqual(GojoAssembly._smoothstep(2.0, 2.0, 1.0), 0.0)
        self.assertEqual(GojoAssembly._smoothstep(2.0, 2.0, 2.0), 1.0)


if __name__ == "__main__":
    unittest.main()
