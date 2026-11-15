#!/usr/bin/env python3
"""Tests for the open-diffusion boundary and translation reference model."""
from pathlib import Path
import math
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from open_diffusion import series_resistance, spectral_translation, two_layer_response


class OpenDiffusionTests(unittest.TestCase):
    def test_known_series_resistance_and_flux(self):
        result = two_layer_response(1.0, 2.0, 1.0, 1.0, 1.0, 0.0)
        self.assertAlmostEqual(result["resistance"], 1.5)
        self.assertAlmostEqual(result["heat_flux"], 2.0 / 3.0)
        self.assertAlmostEqual(result["interface_temperature"], 1.0 / 3.0)
        self.assertEqual(result["evidenceUpgrade"], False)

    def test_subdivision_of_identical_material_preserves_response(self):
        original = series_resistance([1.0, 2.0], [1.0, 1.0])
        subdivided = series_resistance([1.0, 1.0, 2.0, 2.0], [0.4, 0.6, 0.25, 0.75])
        self.assertAlmostEqual(original, subdivided)

    def test_interface_resistance_is_explicit(self):
        base = series_resistance([1.0, 2.0], [1.0, 1.0])
        with_interface = series_resistance([1.0, 2.0], [1.0, 1.0], interface_resistance=0.2)
        self.assertAlmostEqual(with_interface, base + 0.2)

    def test_invalid_inputs_are_rejected(self):
        for conductivities, lengths in [([], []), ([1.0], []), ([0.0], [1.0]), ([math.inf], [1.0]), ([1.0], [-1.0])]:
            with self.assertRaises(ValueError):
                series_resistance(conductivities, lengths)
        with self.assertRaises(ValueError):
            series_resistance([1.0], [1.0], interface_resistance=-0.1)
        with self.assertRaises(ValueError):
            spectral_translation(1.0, 0, 0.5)
        with self.assertRaises(ValueError):
            spectral_translation(1.0, 10, 1.5)

    def test_spectral_translation_approaches_known_position_solution(self):
        coarse = spectral_translation(1.0, 10, 0.5)
        fine = spectral_translation(1.0, 1000, 0.5)
        self.assertAlmostEqual(coarse["exact"], 0.125)
        self.assertAlmostEqual(fine["exact"], 0.125)
        self.assertLess(fine["absoluteError"], 1e-5)
        self.assertLess(fine["absoluteError"], coarse["absoluteError"])
        self.assertEqual(fine["evidenceUpgrade"], False)

    def test_same_boundary_response_does_not_identify_internal_order(self):
        forward = two_layer_response(1.0, 2.0, 1.0, 1.0, 1.0, 0.0)
        reversed_layers = two_layer_response(2.0, 1.0, 1.0, 1.0, 1.0, 0.0)
        self.assertAlmostEqual(forward["heat_flux"], reversed_layers["heat_flux"])
        self.assertAlmostEqual(forward["resistance"], reversed_layers["resistance"])
        self.assertNotAlmostEqual(forward["interface_temperature"], reversed_layers["interface_temperature"])
        self.assertEqual(reversed_layers["identifiability"], "boundary_response_not_unique")


def run_all_tests() -> bool:
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(OpenDiffusionTests)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    return result.wasSuccessful()


if __name__ == "__main__":
    raise SystemExit(0 if run_all_tests() else 1)
