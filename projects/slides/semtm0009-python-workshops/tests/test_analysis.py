"""Numerical acceptance tests for the teaching API."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

import numpy as np
from scipy.signal import find_peaks

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "python"))

from semtm0009 import (
    brusselator,
    continue_equilibria,
    continue_periodic_orbits,
    evaluate_vector_field,
    find_equilibria,
    lorenz,
    morris_lecar_bursting,
    repressilator,
    seir,
    simulate,
    sir,
    state_grid,
    toggle_switch,
)


class AnalysisTests(unittest.TestCase):
    def test_brusselator_equilibrium_and_jacobian_transition_are_matched(self) -> None:
        equilibrium = brusselator(0.0, np.array([1.0, 2.5]), {"a": 1.0, "b": 2.5})
        self.assertLess(np.linalg.norm(equilibrium, ord=np.inf), 1e-12)
        stable = find_equilibria(brusselator, [[1.0, 1.5]], {"a": 1.0, "b": 1.5})
        unstable = find_equilibria(brusselator, [[1.0, 2.5]], {"a": 1.0, "b": 2.5})
        self.assertTrue(stable[0].stable)
        self.assertFalse(unstable[0].stable)

    def test_augmented_morris_lecar_has_a_slow_explicit_third_state(self) -> None:
        parameters = {"applied_current": 92.0, "phi": 0.04,
                      "slow_rate": 0.004, "adaptation_gain": 18.0}
        rate = morris_lecar_bursting(0.0, np.array([-55.0, 0.05, 0.0]), parameters)
        self.assertEqual(rate.shape, (3,))
        solution = simulate(
            morris_lecar_bursting, [-55.0, 0.05, 0.0], (0, 100), parameters,
            t_eval=np.linspace(0, 100, 501), method="LSODA",
        )
        self.assertTrue(solution.success)
        self.assertTrue(np.all(np.isfinite(solution.y)))
    def test_explicit_grid_and_vector_field_match_direct_equations(self) -> None:
        parameters = {"alpha_1": 5.0, "alpha_2": 5.0, "beta": 4.0, "gamma": 4.0}
        xx, yy = state_grid((0.0, 5.5), (0.0, 5.5), nx=11, ny=9)
        dx, dy = evaluate_vector_field(toggle_switch, parameters, xx, yy)
        direct_dx = parameters["alpha_1"] / (1.0 + yy**parameters["beta"]) - xx
        direct_dy = parameters["alpha_2"] / (1.0 + xx**parameters["gamma"]) - yy
        self.assertTrue(np.allclose(dx, direct_dx))
        self.assertTrue(np.allclose(dy, direct_dy))

    def test_toggle_nullcline_formula_has_zero_component_residual(self) -> None:
        parameters = {"alpha_1": 5.0, "alpha_2": 5.0, "beta": 4.0, "gamma": 4.0}
        v = np.linspace(0.0, 5.5, 25)
        u_on_du_zero = parameters["alpha_1"] / (1.0 + v**parameters["beta"])
        du = np.array([
            toggle_switch(0.0, [u, current_v], parameters)[0]
            for u, current_v in zip(u_on_du_zero, v)
        ])
        self.assertLess(np.max(np.abs(du)), 1e-12)

    def test_toggle_has_two_stable_equilibria_and_one_saddle(self) -> None:
        parameters = {"alpha_1": 5.0, "alpha_2": 5.0, "beta": 4.0, "gamma": 4.0}
        guesses = [[u, v] for u in np.linspace(0, 5, 9) for v in np.linspace(0, 5, 9)]
        equilibria = find_equilibria(toggle_switch, guesses, parameters)
        self.assertEqual(len(equilibria), 3)
        self.assertEqual(sum(item.stable for item in equilibria), 2)
        self.assertEqual(sum(item.classification == "saddle" for item in equilibria), 1)
        self.assertLess(max(item.residual_norm for item in equilibria), 1e-7)

    def test_saddle_node_continuation_turns_at_fold(self) -> None:
        def saddle_node(_t, state, parameters):
            return np.array([parameters["mu"] - state[0] ** 2])

        branch = continue_equilibria(
            saddle_node,
            [1.0],
            "mu",
            {"mu": 1.0},
            initial_parameter_step=-0.02,
            arclength_step=0.025,
            parameter_bounds=(-0.1, 1.2),
            max_points=180,
        )
        self.assertLess(np.min(branch.parameters), 1e-3)
        self.assertTrue(np.any(branch.stable))
        self.assertTrue(np.any(~branch.stable))

    def test_periodic_orbit_shooting_recovers_hopf_normal_form_cycle(self) -> None:
        def hopf(_t, state, parameters):
            x, y = state
            radius_squared = x * x + y * y
            mu = parameters["mu"]
            return np.array(
                [mu * x - y - radius_squared * x, x + mu * y - radius_squared * y]
            )

        times = np.linspace(0, 2 * np.pi, 240)
        radius = np.sqrt(0.5)
        guess = np.vstack([radius * np.cos(times), radius * np.sin(times)])
        branch = continue_periodic_orbits(
            hopf, guess, times, "mu", [0.5, 0.6], {"mu": 0.5}
        )
        self.assertTrue(np.all(branch.converged))
        self.assertTrue(np.all(branch.stable))
        self.assertTrue(np.allclose(branch.periods, 2 * np.pi, rtol=2e-3))
        self.assertTrue(np.allclose(branch.maxima[:, 0], np.sqrt([0.5, 0.6]), rtol=2e-3))
        for mu, multipliers in zip((0.5, 0.6), branch.floquet_multipliers):
            neutral = np.argmin(np.abs(multipliers - 1.0))
            self.assertLess(abs(multipliers[neutral] - 1.0), 2e-3)
            radial = np.delete(multipliers, neutral)[0]
            self.assertAlmostEqual(abs(radial), np.exp(-4 * np.pi * mu), delta=2e-3)

    def test_sir_and_seir_conserve_closed_population(self) -> None:
        times = np.linspace(0, 180, 900)
        sir_solution = simulate(
            sir, [0.999, 0.001, 0.0], (0, 180),
            {"beta": 0.32, "gamma": 0.1}, t_eval=times,
        )
        seir_solution = simulate(
            seir, [0.999, 0.0, 0.001, 0.0], (0, 180),
            {"beta": 0.32, "sigma": 0.25, "gamma": 0.1}, t_eval=times,
        )
        self.assertLess(np.max(np.abs(sir_solution.y.sum(axis=0) - 1)), 1e-9)
        self.assertLess(np.max(np.abs(seir_solution.y.sum(axis=0) - 1)), 1e-9)

    def test_logistic_lyapunov_sign_matches_stable_and_chaotic_examples(self) -> None:
        def exponent(rate: float) -> float:
            state = 0.217
            for _ in range(1000):
                state = rate * state * (1 - state)
            logs = []
            for _ in range(1000):
                state = rate * state * (1 - state)
                logs.append(np.log(max(abs(rate * (1 - 2 * state)), 1e-14)))
            return float(np.mean(logs))

        self.assertLess(exponent(2.8), 0)
        self.assertGreater(exponent(3.9), 0)

    def test_lorenz_and_repressilator_analysis_produce_finite_results(self) -> None:
        times = np.linspace(0, 20, 2000)
        lorenz_solution = simulate(
            lorenz, [1, 1, 1], (0, 20),
            {"sigma": 10.0, "rho": 28.0, "beta": 8 / 3},
            t_eval=times, method="DOP853",
        )
        self.assertEqual(lorenz_solution.y.shape, (3, times.size))
        self.assertTrue(np.all(np.isfinite(lorenz_solution.y)))

        rep_times = np.linspace(0, 180, 3601)
        rep_solution = simulate(
            repressilator, [0.2, 1.3, 2.1], (0, 180),
            {"alpha": 10.0, "hill": 3.0, "basal": 0.0}, t_eval=rep_times,
        )
        keep = rep_times >= 60
        signal = rep_solution.y[0, keep]
        kept_times = rep_times[keep]
        peaks, _ = find_peaks(signal, prominence=0.5, distance=80)
        self.assertGreaterEqual(peaks.size, 4)
        peak_frequency = 1 / np.mean(np.diff(kept_times[peaks]))
        centred = signal - np.mean(signal)
        frequencies = np.fft.rfftfreq(centred.size, d=kept_times[1] - kept_times[0])
        power = np.abs(np.fft.rfft(centred)) ** 2
        fft_frequency = frequencies[np.argmax(power[1:]) + 1]
        self.assertAlmostEqual(peak_frequency, fft_frequency, delta=0.01)


if __name__ == "__main__":
    unittest.main()
