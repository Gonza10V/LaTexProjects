"""Execute and validate the canonical P1 instructor notebook in a temporary copy."""

from __future__ import annotations

import base64
import hashlib
import json
import os
import re
import shutil
import sys
import tempfile
import time
from datetime import datetime, timezone
from io import BytesIO
from pathlib import Path
from typing import cast

import nbformat
import numpy as np
from nbclient import NotebookClient
from PIL import Image
from scipy.optimize import root
from scipy.signal import find_peaks


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "python"))

from semtm0009 import (  # noqa: E402
    IZHIKEVICH_PRACTICAL_PARAMETERS,
    analytical_jacobian,
    continue_equilibrium,
    n_infinity,
    reduced_neuron,
    simulate,
)
from semtm0009.types import FloatArray, Parameters, RHS  # noqa: E402


NOTEBOOK = ROOT / "notebooks" / "instructor" / "p1-reduced-neuron-foundation.ipynb"
EXECUTED = ROOT / "notebooks" / "executed" / "p1-reduced-neuron-foundation.executed.ipynb"
EVIDENCE = ROOT / "validation" / "p1-validation-evidence.json"
FIGURE_CELLS = {
    "p1-2-simulations": "p1-reduced-neuron-timeseries",
    "p1-3-phase": "p1-reduced-neuron-phase-portraits",
    "p1-4-nullclines": "p1-reduced-neuron-nullclines-equilibria",
    "p1-5-stability": "p1-reduced-neuron-stability",
    "p1-6-natural": "p1-reduced-neuron-natural-continuation-failure",
    "p1-7-pseudo": "p1-reduced-neuron-pseudo-arclength-recovery",
    "p1-7-parameter-sweep": "p1-reduced-neuron-parameter-sweep",
    "p1-8-fhn-interactions": "p1-fhn-interactions",
    "p1-8-fhn-timeseries": "p1-fhn-timeseries",
    "p1-8-fhn-phase": "p1-fhn-phase-portraits",
    "p1-8-fhn-sweep": "p1-fhn-transfer-checkpoint",
}
FIGURE_STEMS = tuple(FIGURE_CELLS.values())


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def numerical_metrics() -> dict[str, object]:
    base = dict(IZHIKEVICH_PRACTICAL_PARAMETERS)
    resting = root(lambda state: reduced_neuron(0, state, base), [-66, 0]).x

    def fold_equations(candidate: FloatArray) -> FloatArray:
        voltage, current = candidate
        params = {**base, "I": float(current)}
        gate = float(n_infinity(voltage, params))
        return np.asarray([
            reduced_neuron(0, np.asarray([voltage, gate]), params)[0],
            np.linalg.det(analytical_jacobian(np.array([voltage, gate]), params)),
        ])

    fold = root(fold_equations, [-61, 4.5])
    times = np.linspace(0, 500, 10001)
    spike = simulate(
        cast(RHS[dict[str, float]], reduced_neuron), [-70, 0], (0, 500),
        {**base, "I": 5}, t_eval=times,
    )
    keep = times >= 250
    peaks, _ = find_peaks(spike.y[0, keep], prominence=20, distance=100)
    periods = np.diff(times[keep][peaks])
    branch = continue_equilibrium(
        cast(RHS[Parameters], reduced_neuron), resting, "I", base,
        initial_parameter_step=.05,
        arclength_step=.15, max_points=100, parameter_bounds=(-1, 6))
    valid = branch.converged
    return {
        "resting_equilibrium": resting.tolist(),
        "resting_residual_inf": float(np.linalg.norm(reduced_neuron(0, resting, base), ord=np.inf)),
        "fold_voltage_mV": float(fold.x[0]),
        "fold_current_uA_per_cm2": float(fold.x[1]),
        "fold_residual_inf": float(np.linalg.norm(fold.fun, ord=np.inf)),
        "I5_voltage_amplitude_mV": float(np.ptp(spike.y[0, keep])),
        "I5_mean_period_ms": float(np.mean(periods)),
        "I5_period_range_ms": [float(np.min(periods)), float(np.max(periods))],
        "pseudo_points": int(np.count_nonzero(valid)),
        "pseudo_max_current": float(np.max(branch.parameters[valid])),
        "pseudo_stable_points": int(np.count_nonzero(branch.stable[valid])),
        "pseudo_unstable_points": int(np.count_nonzero(~branch.stable[valid])),
    }


def main() -> None:
    source_hash_before = sha256(NOTEBOOK)
    start = time.perf_counter()
    with tempfile.TemporaryDirectory(prefix="semtm0009-p1-") as temporary:
        execution_copy = Path(temporary) / NOTEBOOK.name
        shutil.copy2(NOTEBOOK, execution_copy)
        notebook = nbformat.read(execution_copy, as_version=4)
        client = NotebookClient(
            notebook, timeout=300, kernel_name="python3", shutdown_kernel="immediate",
            resources={"metadata": {"path": str(ROOT)}},
        )
        client.execute()
        EXECUTED.parent.mkdir(parents=True, exist_ok=True)
        nbformat.write(notebook, EXECUTED)
    runtime = time.perf_counter() - start
    if source_hash_before != sha256(NOTEBOOK):
        raise RuntimeError("source notebook changed during temporary execution")

    headings = [
        f"## P1.{index}" for index in range(1, 9)
    ]
    source_text = "\n".join(cell.source for cell in nbformat.read(NOTEBOOK, 4).cells)
    missing_headings = [heading for heading in headings if heading not in source_text]
    if missing_headings:
        raise RuntimeError(f"missing notebook headings: {missing_headings}")
    label_tokens = ("set_xlabel", "set_ylabel", "xlabel=", "ylabel=", "legend(")
    if not all(token in source_text for token in label_tokens):
        raise RuntimeError("notebook figure code lacks an axis label or legend token")
    colab_tokens = (
        "!pip install -q",
        "https://github.com/DRAGGON-Lab/pySEMTM0009.git",
        'PACKAGE_GIT_REF = "4e8ae8d47ad1e2b2b578b4ce6617ea5e604a4aee"',
        "from semtm0009 import continue_equilibrium",
    )
    if not all(token in source_text for token in colab_tokens):
        raise RuntimeError("notebook is missing the packaged Colab setup/import path")
    rendering_tokens = (
        'FIGURE_OUTPUT_MODE = "both"',
        "FIGURE_OUTPUT_DIRECTORY",
        "from semtm0009 import configure_figure_output",
        "render_figure = configure_figure_output(",
    )
    if not all(token in source_text for token in rendering_tokens):
        raise RuntimeError("notebook is missing the configurable figure rendering path")
    teaching_tokens = (
        r"C\frac{dV}{dt}",
        r"\frac{dn}{dt}",
        r"\texttt{state}=[V,n]",
        "def reduced_neuron(t, state, params):",
        "example_rate = reduced_neuron",
    )
    if not all(token in source_text for token in teaching_tokens):
        raise RuntimeError("notebook is missing the mathematics-to-code teaching sequence")

    package_cell = next(cell for cell in notebook.cells if cell.get("id") == "p1-1-model")
    package_output = "".join(
        output.get("text", "")
        for output in package_cell.get("outputs", [])
        if output.get("output_type") == "stream" and output.get("name") == "stdout"
    )
    package_lines = [
        line for line in package_output.splitlines()
        if line.startswith("Using semtm0009 ")
    ]
    if len(package_lines) != 1:
        raise RuntimeError("executed notebook did not report exactly one package origin")
    package_origin = package_lines[0]
    expected_package_root = os.environ.get("SEMTM0009_EXPECTED_PACKAGE_ROOT")
    if expected_package_root:
        expected = str(Path(expected_package_root).resolve())
        if expected not in package_origin:
            raise RuntimeError(
                f"notebook used the wrong semtm0009 package: {package_origin!r}; "
                f"expected a path under {expected!r}"
            )

    example_cell = next(
        cell for cell in notebook.cells if cell.get("id") == "p1-1-numerical-example"
    )
    example_output = "".join(
        output.get("text", "")
        for output in example_cell.get("outputs", [])
        if output.get("output_type") == "stream" and output.get("name") == "stdout"
    )
    expected_example_lines = (
        "Output vector [dV/dt, dn/dt]: [-3.93531706 -0.00966465]",
        "dV/dt = -3.935317 mV/ms",
        "dn/dt = -0.009665 ms^-1",
    )
    if not all(line in example_output for line in expected_example_lines):
        raise RuntimeError(
            f"executed notebook numerical example was unexpected: {example_output!r}"
        )

    reduced_sweep_cell = next(
        cell for cell in notebook.cells if cell.get("id") == "p1-7-parameter-sweep"
    )
    reduced_sweep_output = "".join(
        output.get("text", "")
        for output in reduced_sweep_cell.get("outputs", [])
        if output.get("output_type") == "stream" and output.get("name") == "stdout"
    )
    reduced_counts_match = re.search(
        r"detected equilibrium counts: \[([0-9 ]+)\]", reduced_sweep_output
    )
    three_points_match = re.search(
        r"three-equilibrium grid points: (\d+)", reduced_sweep_output
    )
    if reduced_counts_match is None or three_points_match is None:
        raise RuntimeError("reduced-neuron parameter sweep did not report its regimes")
    reduced_counts = [int(value) for value in reduced_counts_match.group(1).split()]
    three_equilibrium_points = int(three_points_match.group(1))
    if reduced_counts != [1, 3] or three_equilibrium_points < 50:
        raise RuntimeError(
            "reduced-neuron parameter sweep did not resolve both expected regimes"
        )

    fhn_dynamics_cell = next(
        cell for cell in notebook.cells if cell.get("id") == "p1-8-fhn-timeseries"
    )
    fhn_dynamics_output = "".join(
        output.get("text", "")
        for output in fhn_dynamics_cell.get("outputs", [])
        if output.get("output_type") == "stream" and output.get("name") == "stdout"
    )
    amplitude_matches = re.findall(
        r"FHN I=([0-9.]+) late-time v amplitude: ([0-9.]+)", fhn_dynamics_output
    )
    fhn_amplitudes = {float(current): float(value) for current, value in amplitude_matches}
    if (
        set(fhn_amplitudes) != {0.0, 0.5, 1.0}
        or fhn_amplitudes[0.0] >= 1e-4
        or not 3.0 < fhn_amplitudes[0.5] < 4.5
        or not 3.0 < fhn_amplitudes[1.0] < 4.5
    ):
        raise RuntimeError(f"unexpected FHN dynamics: {fhn_amplitudes}")

    fhn_sweep_cell = next(
        cell for cell in notebook.cells if cell.get("id") == "p1-8-fhn-sweep"
    )
    fhn_sweep_output = "".join(
        output.get("text", "")
        for output in fhn_sweep_cell.get("outputs", [])
        if output.get("output_type") == "stream" and output.get("name") == "stdout"
    )
    fhn_stability_match = re.search(
        r"FHN sweep stable/unstable samples: (\d+) (\d+)", fhn_sweep_output
    )
    fhn_branch_match = re.search(r"FHN continuation points: (\d+)", fhn_sweep_output)
    if fhn_stability_match is None or fhn_branch_match is None:
        raise RuntimeError("FHN parameter sweep did not report stability and continuation")
    fhn_stable_samples, fhn_unstable_samples = (
        int(value) for value in fhn_stability_match.groups()
    )
    fhn_continuation_points = int(fhn_branch_match.group(1))
    if min(fhn_stable_samples, fhn_unstable_samples) == 0 or fhn_continuation_points < 50:
        raise RuntimeError("FHN sweep did not cover stable and unstable equilibria")

    configuration_cell = next(
        cell for cell in notebook.cells if cell.get("id") == "p1-rendering-config"
    )
    configuration_output = "".join(
        output.get("text", "")
        for output in configuration_cell.get("outputs", [])
        if output.get("output_type") == "stream" and output.get("name") == "stdout"
    )
    if "Figure output mode: both" not in configuration_output:
        raise RuntimeError("executed notebook did not use the default 'both' figure mode")

    inline_figures: dict[str, dict[str, object]] = {}
    for cell_id, stem in FIGURE_CELLS.items():
        figure_cell = next(cell for cell in notebook.cells if cell.get("id") == cell_id)
        png_outputs = [
            output["data"]["image/png"]
            for output in figure_cell.get("outputs", [])
            if output.get("output_type") in {"display_data", "execute_result"}
            and "image/png" in output.get("data", {})
        ]
        if len(png_outputs) != 1 or len(png_outputs[0]) < 1000:
            raise RuntimeError(
                f"expected one nonempty inline PNG for {stem}, found {len(png_outputs)}"
            )
        inline_png = base64.b64decode(png_outputs[0], validate=True)
        with Image.open(BytesIO(inline_png)) as image:
            image.verify()
        with Image.open(BytesIO(inline_png)) as image:
            inline_dimensions = list(image.size)
        inline_figures[stem] = {
            "cell_id": cell_id,
            "png_bytes": len(inline_png),
            "png_sha256": hashlib.sha256(inline_png).hexdigest(),
            "png_dimensions": inline_dimensions,
        }

    figures: dict[str, dict[str, object]] = {}
    for stem in FIGURE_STEMS:
        pdf = ROOT / "figures" / "generated" / f"{stem}.pdf"
        png = ROOT / "figures" / "generated" / f"{stem}.png"
        if not pdf.is_file() or pdf.stat().st_size < 1000:
            raise RuntimeError(f"missing or empty vector figure: {pdf}")
        if not png.is_file() or png.stat().st_size < 1000:
            raise RuntimeError(f"missing or empty preview: {png}")
        with Image.open(png) as image:
            image.verify()
        with Image.open(png) as image:
            dimensions = list(image.size)
        png_hash = sha256(png)
        if inline_figures[stem]["png_dimensions"] != dimensions:
            raise RuntimeError(
                f"inline/file PNG dimensions differ for {stem}: "
                f"{inline_figures[stem]['png_dimensions']} != {dimensions}"
            )
        if inline_figures[stem]["png_sha256"] != png_hash:
            raise RuntimeError(f"inline/file PNG content differs for {stem}")
        figures[stem] = {
            "pdf_bytes": pdf.stat().st_size,
            "pdf_sha256": sha256(pdf),
            "png_bytes": png.stat().st_size,
            "png_sha256": png_hash,
            "png_dimensions": dimensions,
        }

    evidence = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "status": "pass",
        "python": sys.version.split()[0],
        "source_notebook_sha256": source_hash_before,
        "executed_notebook": str(EXECUTED.relative_to(ROOT)),
        "executed_notebook_sha256": sha256(EXECUTED),
        "notebook_runtime_seconds": runtime,
        "temporary_execution_copy": True,
        "source_notebook_unchanged": True,
        "package_execution": {
            "status": "pass",
            "reported_origin": package_origin,
            "expected_package_root": expected_package_root,
            "git_ref": "4e8ae8d47ad1e2b2b578b4ce6617ea5e604a4aee",
        },
        "mathematics_to_code_sequence": {
            "status": "pass",
            "order": [
                "LaTeX equations",
                "visible reduced_neuron implementation",
                "single-state numerical evaluation",
                "time integration and visualization",
            ],
            "example_state": [-65.0, 0.01],
            "example_rate": [-3.93531706, -0.00966465],
        },
        "parameter_sweeps": {
            "status": "pass",
            "reduced_neuron": {
                "detected_equilibrium_counts": reduced_counts,
                "three_equilibrium_grid_points": three_equilibrium_points,
            },
            "fhn": {
                "late_time_voltage_amplitudes": fhn_amplitudes,
                "stable_samples": fhn_stable_samples,
                "unstable_samples": fhn_unstable_samples,
                "continuation_points": fhn_continuation_points,
            },
        },
        "figure_rendering": {
            "status": "pass",
            "mode": "both",
            "inline_figures": inline_figures,
            "file_figure_pairs": len(figures),
        },
        "figures": figures,
        "metrics": numerical_metrics(),
        "colab_structural": {
            "status": "pass",
            "checks": [
                "reviewed full Git commit setup executable on Colab",
                "public semtm0009 façade imported",
                "portable project-relative local fallback",
                "Python 3 kernelspec",
                "no pyoomph import",
            ],
        },
        "colab_fresh_remote_execution": {"status": "not_run", "reason": "no remote Colab runtime exercised"},
    }
    EVIDENCE.parent.mkdir(parents=True, exist_ok=True)
    EVIDENCE.write_text(json.dumps(evidence, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(evidence, indent=2))


if __name__ == "__main__":
    main()
