"""Build and import-test the standalone ``python/`` distribution without installing it."""

from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
import tempfile
import zipfile
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PACKAGE_ROOT = ROOT / "python"
EVIDENCE = ROOT / "validation" / "package-validation-evidence.json"
EXPECTED_MODULE_FILES = {
    "semtm0009/__init__.py",
    "semtm0009/analysis.py",
    "semtm0009/continuation.py",
    "semtm0009/continuation_api.py",
    "semtm0009/models.py",
    "semtm0009/plotting.py",
    "semtm0009/reduced_neuron.py",
    "semtm0009/types.py",
}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main() -> None:
    with tempfile.TemporaryDirectory(prefix="semtm0009-package-") as temporary:
        output = Path(temporary) / "dist"
        command = [
            "uv", "build", str(PACKAGE_ROOT), "--offline", "--no-sources",
            "--cache-dir", str(ROOT / ".tools" / "uv-cache"),
            "--out-dir", str(output),
        ]
        build = subprocess.run(command, cwd=ROOT, text=True, capture_output=True, check=False)
        if build.returncode != 0:
            raise RuntimeError(f"package build failed:\n{build.stdout}\n{build.stderr}")
        wheels = sorted(output.glob("*.whl"))
        sdists = sorted(output.glob("*.tar.gz"))
        if len(wheels) != 1 or len(sdists) != 1:
            raise RuntimeError("expected exactly one wheel and one source distribution")
        wheel = wheels[0]
        with zipfile.ZipFile(wheel) as archive:
            members = set(archive.namelist())
        missing = EXPECTED_MODULE_FILES - members
        if missing:
            raise RuntimeError(f"wheel is missing package files: {sorted(missing)}")
        license_members = sorted(name for name in members if name.endswith("/LICENSE"))
        if len(license_members) != 1:
            raise RuntimeError("wheel must contain exactly one MIT LICENSE file")
        environment = dict(os.environ)
        environment["PYTHONPATH"] = str(wheel)
        smoke = subprocess.run(
            [
                sys.executable,
                "-c",
                "from semtm0009 import __version__, continue_equilibrium, reduced_neuron; "
                "assert __version__ == '0.1.0'; "
                "assert continue_equilibrium.__module__ == 'semtm0009.continuation_api'; "
                "print(__version__)",
            ],
            cwd=temporary,
            env=environment,
            text=True,
            capture_output=True,
            check=False,
        )
        if smoke.returncode != 0:
            raise RuntimeError(f"wheel import smoke test failed:\n{smoke.stdout}\n{smoke.stderr}")
        evidence = {
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "status": "pass",
            "python": sys.version.split()[0],
            "build_command": " ".join(command),
            "build_network": "offline",
            "environment_install": False,
            "distribution": "pysemtm0009",
            "import_package": "semtm0009",
            "version": smoke.stdout.strip(),
            "wheel": {"name": wheel.name, "sha256": sha256(wheel)},
            "sdist": {"name": sdists[0].name, "sha256": sha256(sdists[0])},
            "wheel_members": sorted(EXPECTED_MODULE_FILES),
            "license_member": license_members[0],
        }
    EVIDENCE.parent.mkdir(parents=True, exist_ok=True)
    EVIDENCE.write_text(json.dumps(evidence, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(evidence, indent=2))


if __name__ == "__main__":
    main()
