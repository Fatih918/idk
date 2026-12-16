"""Tests for the procedural ASCII character source and timing helpers."""

import unittest

from src.character.gojo import GOJO_ART, GojoAssembly


class GojoAssemblySourceTests(unittest.TestCase):
    def test_ascii_portrait_has_consistent_non_empty_rows(self):
        self.assertGreaterEqual(len(GOJO_ART), 20)
        self.assertTrue(all(row.strip() for row in GOJO_ART))
        self.assertGreater(max(map(len, GOJO_ART)), 25)

    def test_smoothstep_clamps_and_interpolates(self):
        self.assertEqual(GojoAssembly._smoothstep(1.0, 3.0, 0.0), 0.0)
        self.assertEqual(GojoAssembly._smoothstep(1.0, 3.0, 4.0), 1.0)
        self.assertAlmostEqual(GojoAssembly._smoothstep(1.0, 3.0, 2.0), 0.5)

    def test_zero_length_interval_is_deterministic(self):
        self.assertEqual(GojoAssembly._smoothstep(2.0, 2.0, 1.0), 0.0)
        self.assertEqual(GojoAssembly._smoothstep(2.0, 2.0, 2.0), 1.0)


if __name__ == "__main__":
    unittest.main()
