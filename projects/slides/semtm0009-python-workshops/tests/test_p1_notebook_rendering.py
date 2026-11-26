"""Structural regression tests for P1 notebook figure rendering."""

from __future__ import annotations

from pathlib import Path

import nbformat


ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK = ROOT / "notebooks" / "instructor" / "p1-reduced-neuron-foundation.ipynb"

FIGURE_CELLS = {
    "p1-2-simulations": "p1-reduced-neuron-timeseries",
    "p1-3-phase": "p1-reduced-neuron-phase-portraits",
    "p1-4-nullclines": "p1-reduced-neuron-nullclines-equilibria",
    "p1-5-stability": "p1-reduced-neuron-stability",
    "p1-6-natural": "p1-reduced-neuron-natural-continuation-failure",
    "p1-7-pseudo": "p1-reduced-neuron-pseudo-arclength-recovery",
    "p1-7-parameter-sweep": "p1-reduced-neuron-parameter-sweep",
    "p1-8-fhn-timeseries": "p1-fhn-timeseries",
    "p1-8-fhn-phase": "p1-fhn-phase-portraits",
    "p1-8-fhn-sweep": "p1-fhn-transfer-checkpoint",
}


def test_notebook_defaults_to_inline_and_file_rendering() -> None:
    notebook = nbformat.read(NOTEBOOK, as_version=4)
    cells = {cell.get("id"): cell for cell in notebook.cells}
    cell_order = [cell.get("id") for cell in notebook.cells]

    configuration = cells["p1-rendering-config"].source
    assert 'FIGURE_OUTPUT_MODE = "both"' in configuration
    assert "FIGURE_OUTPUT_DIRECTORY" in configuration
    assert "from semtm0009 import configure_figure_output" in configuration
    assert "render_figure = configure_figure_output(" in configuration
    assert "FIGURE_OUTPUT_MODES" not in configuration
    assert "mkdir(" not in configuration

    model = cells["p1-1-model"].source
    assert "d_green, d_orange, d_purple, d_red" in model
    assert "BytesIO" not in model
    assert "IPython.display" not in model
    assert "matplotlib.use" not in model
    assert "def render_figure" not in model

    equations = cells["p1-1-equations"].source
    assert r"C\frac{dV}{dt}" in equations
    assert r"\frac{dn}{dt}" in equations
    assert r"\texttt{state}=[V,n]" in equations
    numerical_example = cells["p1-1-numerical-example"].source
    assert "example_rate = reduced_neuron" in numerical_example
    assert "Output vector [dV/dt, dn/dt]" in numerical_example
    assert cell_order.index("p1-1-equations") < cell_order.index("p1-1-model")
    assert cell_order.index("p1-1-model") < cell_order.index("p1-1-numerical-example")
    assert cell_order.index("p1-1-numerical-example") < cell_order.index("p1-2-simulations")

    for cell_id, stem in FIGURE_CELLS.items():
        assert f'render_figure(fig, "{stem}")' in cells[cell_id].source
        assert "#422680" not in cells[cell_id].source
        assert "#E56B1F" not in cells[cell_id].source
        assert "#18864B" not in cells[cell_id].source
        assert "#C73E1D" not in cells[cell_id].source

    overlay = cells["p1-4-nullclines"].source
    assert "axis.quiver(VV, NN" in overlay
    assert "trajectory = simulations[I]" in overlay
    assert overlay.index("axis.quiver(VV, NN") < overlay.index("axis.plot(Vline")

    parameter_sweep = cells["p1-7-parameter-sweep"].source
    assert "equilibrium_voltage_roots" in parameter_sweep
    assert "g_Na_values" in parameter_sweep
    assert "pcolormesh" in parameter_sweep
    assert "axis_map.contour" in parameter_sweep

    fhn_equations = cells["p1-8-fhn-equations"].source
    assert r"\frac{dv}{dt}" in fhn_equations
    assert r"\frac{dw}{dt}" in fhn_equations
    fhn_phase = cells["p1-8-fhn-phase"].source
    assert "axis.quiver" in fhn_phase
    assert "fhn_v_nullcline" in fhn_phase
    assert "fhn_w_nullcline" in fhn_phase
    assert "find_equilibria_visible" in fhn_phase
    assert "trajectory" in fhn_phase
    fhn_sweep = cells["p1-8-fhn-sweep"].source
    assert "continue_equilibrium" in fhn_sweep
    assert "max_real" in fhn_sweep


def test_all_displayed_notebook_equations_use_aligned_blocks() -> None:
    notebook = nbformat.read(NOTEBOOK, as_version=4)
    for cell in notebook.cells:
        if cell.cell_type != "markdown" or r"\[" not in cell.source:
            continue
        displays = cell.source.split(r"\[")[1:]
        for display in displays:
            equation = display.split(r"\]", maxsplit=1)[0]
            assert r"\begin{aligned}" in equation, cell.id
            assert r"\end{aligned}" in equation, cell.id
