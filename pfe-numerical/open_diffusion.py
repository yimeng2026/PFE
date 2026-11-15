#!/usr/bin/env python3
"""Open diffusion reference calculations for boundary and translation certificates.

These are bounded numerical results for explicit mathematical models, not new
physical theories, experimental findings, or evidence upgrades.
"""
from __future__ import annotations
import math
from typing import Iterable


def series_resistance(conductivities: Iterable[float], lengths: Iterable[float], area: float = 1.0, interface_resistance: float = 0.0) -> float:
    """Return the thermal resistance of serial layers with an explicit interface term."""
    conductivities = tuple(conductivities)
    lengths = tuple(lengths)
    if not conductivities or len(conductivities) != len(lengths):
        raise ValueError("Nonempty, equally sized conductivity and length sequences are required")
    area = float(area)
    interface_resistance = float(interface_resistance)
    if not math.isfinite(area) or area <= 0:
        raise ValueError("area must be finite and positive")
    if not math.isfinite(interface_resistance) or interface_resistance < 0:
        raise ValueError("interface_resistance must be finite and nonnegative")
    total = 0.0
    for conductivity, length in zip(conductivities, lengths):
        conductivity = float(conductivity)
        length = float(length)
        if not math.isfinite(conductivity) or conductivity <= 0:
            raise ValueError("conductivities must be finite and positive")
        if not math.isfinite(length) or length <= 0:
            raise ValueError("lengths must be finite and positive")
        total += length / (conductivity * area)
    return total + interface_resistance


def two_layer_response(k1: float, k2: float, length1: float, length2: float, left_temperature: float, right_temperature: float, area: float = 1.0, interface_resistance: float = 0.0) -> dict:
    """Compute the steady boundary response of two layers without identifying their internal order."""
    for name, value in {"left_temperature": left_temperature, "right_temperature": right_temperature}.items():
        if not math.isfinite(float(value)):
            raise ValueError(f"{name} must be finite")
    resistance = series_resistance([k1, k2], [length1, length2], area=area, interface_resistance=interface_resistance)
    heat_flux = (float(left_temperature) - float(right_temperature)) / resistance
    interface_temperature = float(left_temperature) - heat_flux * float(length1) / (float(k1) * float(area))
    return {
        "model": "two_layer_steady_diffusion",
        "resistance": resistance,
        "heat_flux": heat_flux,
        "interface_temperature": interface_temperature,
        "interface_temperature_jump": heat_flux * interface_resistance,
        "identifiability": "boundary_response_not_unique",
        "evidenceUpgrade": False,
    }


def spectral_translation(source: float, terms: int, position: float) -> dict:
    """Compare -u''=source with zero endpoint temperatures to its sine-series response."""
    source = float(source)
    position = float(position)
    if not math.isfinite(source):
        raise ValueError("source must be finite")
    if isinstance(terms, bool) or not isinstance(terms, int) or terms <= 0:
        raise ValueError("terms must be a positive integer")
    if not math.isfinite(position) or position < 0 or position > 1:
        raise ValueError("position must lie in the closed unit interval")
    exact = source * position * (1.0 - position) / 2.0
    approximate = 0.0
    for n in range(1, terms + 1):
        wave_number = n * math.pi
        source_coefficient = math.sqrt(2.0) * source * (1.0 - (-1.0) ** n) / wave_number
        approximate += math.sqrt(2.0) * source_coefficient * math.sin(wave_number * position) / wave_number**2
    return {
        "model": "minus_laplacian_zero_boundary_unit_interval",
        "method": "sine_series_translation",
        "source": source,
        "terms": terms,
        "position": position,
        "exact": exact,
        "approximate": approximate,
        "absoluteError": abs(exact - approximate),
        "evidenceUpgrade": False,
    }
