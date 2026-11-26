"""Focused numerical acceptance tests for the P1 reduced-neuron foundation."""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
from scipy.optimize import root
from scipy.signal import find_peaks

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "python"))

from semtm0009 import (  # noqa: E402
    IZHIKEVICH_PRACTICAL_PARAMETERS,
    analytical_jacobian,
    continue_equilibrium,
    find_equilibria,
    fitzhugh_nagumo,
    n_infinity,
    numerical_jacobian,
    reduced_neuron,
    simulate,
    voltage_nullcline,
)


def parameters(current: float = 0.0) -> dict[str, float]:
    return {**IZHIKEVICH_PRACTICAL_PARAMETERS, "I": current}


def test_model_is_finite_and_uses_voltage_gate_state_order() -> None:
    rate = reduced_neuron(0.0, np.array([-65.0, 0.01]), parameters())
    assert rate.shape == (2,)
    assert np.all(np.isfinite(rate))
    moved_voltage = reduced_neuron(0.0, np.array([-64.0, 0.01]), parameters())
    moved_gate = reduced_neuron(0.0, np.array([-65.0, 0.02]), parameters())
    assert not np.isclose(rate[1], moved_voltage[1])
    assert not np.isclose(rate[0], moved_gate[0])


def test_analytical_nullclines_have_machine_precision_residuals() -> None:
    p = parameters(4.0)
    voltages = np.linspace(-85.0, 20.0, 300)
    voltages = voltages[np.abs(voltages - p["E_K"]) > 1e-6]
    dv = np.array([reduced_neuron(0.0, [v, voltage_nullcline(v, p)], p)[0]
                   for v in voltages])
    dn = np.array([reduced_neuron(0.0, [v, n_infinity(v, p)], p)[1]
                   for v in voltages])
    assert np.max(np.abs(dv)) < 1e-10
    assert np.max(np.abs(dn)) < 1e-12


def test_resting_equilibrium_and_analytical_jacobian() -> None:
    p = parameters()
    equilibria = find_equilibria(reduced_neuron, [[-66.0, 0.0]], p)
    assert len(equilibria) == 1
    equilibrium = equilibria[0]
    assert equilibrium.residual_norm < 1e-8
    assert np.allclose(equilibrium.state, [-65.9529513, 2.7717334e-4], atol=5e-7)
    assert equilibrium.stable
    assert np.allclose(
        analytical_jacobian(equilibrium.state, p),
        numerical_jacobian(reduced_neuron, equilibrium.state, p),
        rtol=2e-6,
        atol=2e-7,
    )


def test_saddle_node_location_matches_reference() -> None:
    p = parameters()

    def equations(candidate: np.ndarray) -> np.ndarray:
        voltage, current = candidate
        current_parameters = {**p, "I": float(current)}
        gate = float(n_infinity(voltage, current_parameters))
        field = reduced_neuron(0.0, np.array([voltage, gate]), current_parameters)[0]
        determinant = np.linalg.det(
            analytical_jacobian(np.array([voltage, gate]), current_parameters)
        )
        return np.array([field, determinant])

    result = root(equations, [-61.0, 4.5])
    assert result.success
    assert np.linalg.norm(result.fun, ord=np.inf) < 1e-9
    assert np.allclose(result.x, [-60.9325176, 4.5128676], atol=2e-5)


def test_rest_below_threshold_and_sustained_spiking_at_five() -> None:
    times = np.linspace(0.0, 500.0, 10001)
    rest = simulate(reduced_neuron, [-70.0, 0.0], (0.0, 500.0), parameters(4.0), t_eval=times)
    spike = simulate(reduced_neuron, [-70.0, 0.0], (0.0, 500.0), parameters(5.0), t_eval=times)
    keep = times >= 250.0
    assert np.ptp(rest.y[0, keep]) < 1e-5
    signal = spike.y[0, keep]
    peaks, _ = find_peaks(signal, prominence=20.0, distance=100)
    periods = np.diff(times[keep][peaks])
    assert 60.0 < np.ptp(signal) < 110.0
    assert peaks.size >= 10
    assert 10.0 < np.mean(periods) < 25.0
    assert np.std(periods) < 0.2


def test_natural_continuation_stops_after_fold_without_joining_upper_branch() -> None:
    state = np.array([-65.952951263, 2.77173342e-4])
    accepted: list[tuple[float, np.ndarray]] = [(0.0, state.copy())]
    failure = None
    for current in np.arange(0.05, 4.61, 0.05):
        p = parameters(float(current))
        corrected = root(lambda value: reduced_neuron(0.0, value, p), state)
        jump = np.linalg.norm(corrected.x - state)
        if (not corrected.success or np.linalg.norm(corrected.fun, ord=np.inf) > 1e-8
                or jump > 1.0):
            failure = float(current)
            break
        state = np.asarray(corrected.x)
        accepted.append((float(current), state.copy()))
    assert accepted[-1][0] >= 4.50
    assert failure is not None and 4.50 < failure <= 4.60
    assert max(point[1][0] for point in accepted) < -60.0


def test_pseudo_arclength_traverses_fold_with_stable_and_unstable_points() -> None:
    branch = continue_equilibrium(
        reduced_neuron,
        [-65.952951263, 2.77173342e-4],
        "I",
        parameters(),
        initial_parameter_step=0.05,
        arclength_step=0.15,
        max_points=100,
        parameter_bounds=(-1.0, 6.0),
    )
    converged = branch.converged
    assert np.max(branch.parameters[converged]) > 4.50
    assert branch.parameters[converged][-1] < 4.0
    assert np.any(branch.stable[converged])
    assert np.any(~branch.stable[converged])
    assert np.max(branch.states[converged, 0]) > -60.8


def test_reduced_neuron_parameter_sweep_resolves_one_and_three_equilibrium_regimes() -> None:
    guesses = [
        [voltage, gate]
        for voltage in np.linspace(-85.0, 20.0, 12)
        for gate in np.linspace(0.0, 0.8, 6)
    ]
    three = find_equilibria(
        reduced_neuron, guesses, {**parameters(0.0), "g_Na": 20.0}
    )
    one_after_fold = find_equilibria(
        reduced_neuron, guesses, {**parameters(5.0), "g_Na": 20.0}
    )
    one_low_sodium = find_equilibria(
        reduced_neuron, guesses, {**parameters(0.0), "g_Na": 14.0}
    )
    assert len(three) == 3
    assert len(one_after_fold) == 1
    assert len(one_low_sodium) == 1


def test_fhn_transfer_completes_equilibrium_stability_and_continuation() -> None:
    p = {"I": 0.0, "epsilon": 0.08}
    equilibria = find_equilibria(fitzhugh_nagumo, [[-2.0, -1.0]], p)
    assert len(equilibria) == 1
    assert equilibria[0].residual_norm < 1e-8
    branch = continue_equilibrium(
        fitzhugh_nagumo,
        equilibria[0].state,
        "I",
        p,
        initial_parameter_step=0.02,
        arclength_step=0.04,
        max_points=30,
        parameter_bounds=(-0.1, 1.0),
    )
    assert np.count_nonzero(branch.converged) >= 20
    assert np.all(np.isfinite(branch.states[branch.converged]))

    times = np.linspace(0.0, 300.0, 6001)
    amplitudes = []
    for current in (0.0, 0.5, 1.0):
        solution = simulate(
            fitzhugh_nagumo,
            [-1.5, 1.0],
            (0.0, 300.0),
            {"I": current, "epsilon": 0.08},
            t_eval=times,
        )
        amplitudes.append(float(np.ptp(solution.y[0, times >= 200.0])))
    assert amplitudes[0] < 1e-4
    assert 3.0 < amplitudes[1] < 4.5
    assert 3.0 < amplitudes[2] < 4.5

    sweep_stability = []
    state_guess = equilibria[0].state
    for current in np.linspace(-0.1, 1.2, 131):
        params = {"I": float(current), "epsilon": 0.08}
        answer = root(lambda state: fitzhugh_nagumo(0.0, state, params), state_guess)
        assert answer.success
        state_guess = answer.x
        eigenvalues = np.linalg.eigvals(
            numerical_jacobian(fitzhugh_nagumo, state_guess, params)
        )
        sweep_stability.append(np.max(eigenvalues.real) < 0)
    assert any(sweep_stability)
    assert not all(sweep_stability)
