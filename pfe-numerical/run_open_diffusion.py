#!/usr/bin/env python3
"""Run and serialize the open-diffusion reference certificate."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import unittest

from open_diffusion import series_resistance, spectral_translation, two_layer_response

ROOT = Path(__file__).resolve().parent


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    test_path = ROOT / "tests" / "test_open_diffusion.py"
    suite = unittest.defaultTestLoader.discover(str(test_path.parent), pattern=test_path.name)
    result = unittest.TextTestRunner(verbosity=1).run(suite)
    if not result.wasSuccessful():
        raise SystemExit(1)
    forward = two_layer_response(1.0, 2.0, 1.0, 1.0, 1.0, 0.0)
    reversed_layers = two_layer_response(2.0, 1.0, 1.0, 1.0, 1.0, 0.0)
    certificate = {
        "schemaVersion": "pfe-open-diffusion/v1",
        "scope": "Explicit mathematical reference models only; not a physical discovery or experimental validation",
        "boundary": {
            "forward": forward,
            "reversedLayers": reversed_layers,
            "subdivisionInvariantResistance": series_resistance([1.0, 1.0, 2.0, 2.0], [0.4, 0.6, 0.25, 0.75]),
            "explicitInterfaceResistance": series_resistance([1.0, 2.0], [1.0, 1.0], interface_resistance=0.2),
        },
        "translation": {
            "coarse": spectral_translation(1.0, 10, 0.5),
            "fine": spectral_translation(1.0, 1000, 0.5),
        },
        "tests": {
            "command": "python pfe-numerical/run_open_diffusion.py",
            "testsRun": result.testsRun,
            "exitCode": 0,
        },
        "sourceHashes": {
            "open_diffusion.py": sha256(ROOT / "open_diffusion.py"),
            "tests/test_open_diffusion.py": sha256(test_path),
        },
        "evidenceUpgrade": False,
        "limitations": [
            "These checks cover explicit toy models, not arbitrary materials or physical theories.",
            "Equal boundary responses do not uniquely identify internal layer order.",
            "No laboratory measurement, external dataset, or independent physical replication is claimed.",
        ],
    }
    output = ROOT / "certificates" / "open-diffusion.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(certificate, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"output": str(output), "testsRun": result.testsRun, "exitCode": 0, "fineAbsoluteError": certificate["translation"]["fine"]["absoluteError"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
