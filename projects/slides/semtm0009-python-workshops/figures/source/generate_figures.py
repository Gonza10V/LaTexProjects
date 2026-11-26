#!/usr/bin/env python3
"""Generate every quantitative figure consumed by the workshop decks."""

from __future__ import annotations

import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.lines import Line2D

PROJECT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT / "python"))

from scipy.optimize import root
from scipy.signal import find_peaks

from semtm0009 import (
    brusselator,
    find_equilibria,
    fitzhugh_nagumo,
    lorenz,
    morris_lecar_bursting,
    numerical_jacobian,
    repressilator,
    seir,
    simulate,
    sir,
    toggle_switch,
)
from semtm0009.plotting import phase_portrait, plot_equilibria

OUTPUT = PROJECT / "figures" / "generated"
PURPLE = "#554987"
VIOLET = "#995CD0"
GREEN = "#69B64B"
ORANGE = "#EC7744"
INK = "#201D30"


def save(figure: plt.Figure, name: str) -> None:
    figure.savefig(OUTPUT / f"{name}.pdf", bbox_inches="tight", transparent=True)
    plt.close(figure)


def ode_pde_intro_figures() -> None:
    """Contrast a well-mixed ODE trajectory with a spatial PDE field."""
    production = 2.0
    degradation = 0.5
    initial = 1.0
    equilibrium = production / degradation
    times = np.linspace(0.0, 12.0, 400)
    protein = equilibrium + (initial - equilibrium) * np.exp(-degradation * times)

    figure, axis = plt.subplots(figsize=(5.2, 3.35))
    axis.plot(times, protein, color=VIOLET, linewidth=2.6, label="$P(t)$")
    axis.axhline(equilibrium, color=GREEN, linewidth=1.6, linestyle="--",
                 label=r"equilibrium $k_{\mathrm{prod}}/k_{\mathrm{deg}}$")
    axis.scatter([0.0], [initial], color=ORANGE, s=42, zorder=4, label="$P(0)=1$")
    axis.annotate(
        "production and degradation\nbalance",
        xy=(8.0, equilibrium),
        xytext=(5.2, 2.55),
        arrowprops={"arrowstyle": "->", "color": PURPLE},
        color=PURPLE,
        fontsize=9,
    )
    axis.set(xlabel="time $t$", ylabel="protein abundance $P(t)$",
             xlim=(0.0, 12.0), ylim=(0.0, 4.65))
    axis.legend(loc="lower right", frameon=False, fontsize=8)
    axis.spines[["top", "right"]].set_visible(False)
    figure.tight_layout()
    save(figure, "ode-protein-timecourse")

    coordinates = np.linspace(-4.0, 4.0, 100)
    xx, yy = np.meshgrid(coordinates, coordinates)
    time = 1.5
    diffusivity = 0.65
    width = 0.55 + 2.0 * diffusivity * time
    concentration = 2.8 * np.exp(-(xx**2 + yy**2) / (2.0 * width))
    draggon_field = LinearSegmentedColormap.from_list(
        "draggon_field", [PURPLE, VIOLET, GREEN]
    )

    figure = plt.figure(figsize=(5.5, 4.0))
    axis = figure.add_subplot(111, projection="3d")
    surface = axis.plot_surface(
        xx,
        yy,
        concentration,
        cmap=draggon_field,
        linewidth=0,
        antialiased=True,
        alpha=0.96,
    )
    axis.contour(xx, yy, concentration, zdir="z", offset=0.0,
                 levels=7, cmap=draggon_field, linewidths=0.8)
    axis.set(xlabel="$x$", ylabel="$y$", zlabel="$c(x,y,t)$")
    axis.set_zlim(0.0, 3.0)
    axis.view_init(elev=29, azim=-55)
    figure.colorbar(
        surface,
        ax=axis,
        orientation="horizontal",
        shrink=0.68,
        pad=0.04,
        aspect=28,
        label="concentration",
    )
    figure.tight_layout()
    save(figure, "pde-concentration-surface")


def hill_repression_figure() -> None:
    """Annotate the defining features of a repressive Hill function."""
    repressor = np.linspace(0.0, 4.0, 500)
    cooperativity = 4.0
    production = 1.0 / (1.0 + repressor**cooperativity)

    figure, axis = plt.subplots(figsize=(5.4, 3.65))
    axis.plot(repressor, production, color=VIOLET, linewidth=2.8)
    axis.axvline(1.0, color=GREEN, linestyle="--", linewidth=1.5)
    axis.axhline(0.5, xmax=0.25, color=GREEN, linestyle="--", linewidth=1.5)
    axis.scatter([1.0], [0.5], color=ORANGE, s=48, zorder=5)
    axis.annotate(
        "switching point\n$Q=K_P$, production $=a_P/2$",
        xy=(1.0, 0.5),
        xytext=(1.55, 0.70),
        arrowprops={"arrowstyle": "->", "color": ORANGE},
        color=INK,
        fontsize=8.5,
    )
    axis.annotate(
        "cooperativity $\\beta$\ncontrols steepness",
        xy=(0.78, 0.73),
        xytext=(1.65, 0.93),
        arrowprops={"arrowstyle": "->", "color": PURPLE},
        color=PURPLE,
        fontsize=8.5,
    )
    axis.annotate(
        "",
        xy=(3.55, 0.98),
        xytext=(3.55, 0.03),
        arrowprops={"arrowstyle": "<->", "color": GREEN, "linewidth": 1.7},
    )
    axis.text(3.48, 0.5, "dynamic range", color=GREEN, fontsize=8.5,
              rotation=90, ha="right", va="center")
    axis.set(
        xlabel="repressor abundance $Q/K_P$",
        ylabel="normalised production $/a_P$",
        xlim=(0.0, 4.0),
        ylim=(0.0, 1.06),
    )
    axis.set_xticks([0, 1, 2, 3, 4])
    axis.set_yticks([0, 0.5, 1.0])
    axis.spines[["top", "right"]].set_visible(False)
    figure.tight_layout()
    save(figure, "hill-repression")


def fhn_timeseries() -> None:
    parameters = {"I": 0.5, "epsilon": 0.08}
    times = np.linspace(0, 160, 3201)
    solution = simulate(fitzhugh_nagumo, [-1.0, -0.5], (0, 160), parameters, t_eval=times)
    figure, axis = plt.subplots(figsize=(7.2, 3.6))
    axis.plot(solution.t, solution.y[0], color=VIOLET, label="$v$: fast voltage")
    axis.plot(solution.t, solution.y[1], color=GREEN, label="$w$: recovery")
    axis.set(xlabel="time", ylabel="state")
    axis.legend(
        loc="lower center",
        bbox_to_anchor=(0.5, 1.02),
        frameon=True,
        facecolor="white",
        edgecolor="none",
        ncol=2,
    )
    axis.spines[["top", "right"]].set_visible(False)
    figure.tight_layout()
    save(figure, "fhn-timeseries")


def fhn_continuation_story() -> None:
    """Link stimulus, equilibrium geometry, eigenvalues, and trajectories."""
    epsilon = 0.08

    figure, axes = plt.subplots(1, 3, figsize=(10.2, 3.35), sharex=True, sharey=True)
    times = np.linspace(0.0, 160.0, 3201)
    for axis, current in zip(axes, [0.0, 0.5, 1.6]):
        solution = simulate(
            fitzhugh_nagumo,
            [-1.0, -0.5],
            (0.0, 160.0),
            {"I": current, "epsilon": epsilon},
            t_eval=times,
        )
        axis.plot(solution.t, solution.y[0], color=VIOLET, linewidth=1.7)
        axis.axvspan(0, 40, color="0.88", alpha=0.65)
        axis.set(title=rf"$I={current:.1f}$", xlabel="dimensionless time")
        axis.spines[["top", "right"]].set_visible(False)
    axes[0].set_ylabel("voltage-like state $v(t)$")
    axes[0].text(20, 1.65, "transient", ha="center", color=INK, fontsize=8)
    figure.suptitle("One model, one initial state, three applied currents", fontsize=12, weight="bold")
    figure.tight_layout()
    save(figure, "fhn-current-timeseries")

    figure, axes = plt.subplots(1, 3, figsize=(10.2, 3.35), sharex=True, sharey=True)
    guesses = [[v, w] for v in np.linspace(-2.5, 2.5, 9)
               for w in np.linspace(-1.0, 2.2, 7)]
    for axis, current in zip(axes, [0.0, 0.5, 1.6]):
        _draw_fhn_quiver(axis, current)
        _draw_fhn_nullclines(axis, current)
        equilibria = find_equilibria(
            fitzhugh_nagumo,
            guesses,
            {"I": current, "epsilon": epsilon},
        )
        plot_equilibria(equilibria, ax=axis, size=92)
        _format_phase_axis(axis)
        axis.set_title(rf"$I={current:.1f}$", fontsize=10)
    legend_items = [
        Line2D([0], [0], color=VIOLET, linewidth=2, label=r"$\dot v=0$"),
        Line2D([0], [0], color=GREEN, linewidth=2, label=r"$\dot w=0$"),
        Line2D([0], [0], marker="o", color="none", markerfacecolor=GREEN,
               markeredgecolor=INK, label="stable equilibrium"),
        Line2D([0], [0], marker="o", color="none", markerfacecolor="white",
               markeredgecolor=ORANGE, label="unstable equilibrium"),
    ]
    figure.legend(handles=legend_items, loc="upper center", bbox_to_anchor=(0.5, 1.03),
                  ncol=4, frameon=False, fontsize=8)
    figure.tight_layout(rect=(0, 0, 1, 0.88))
    save(figure, "fhn-nullcline-slices")

    voltage = np.linspace(-2.15, 2.15, 900)
    current = voltage**3 / 3.0 + 0.25 * voltage + 0.875
    trace = 1.0 - voltage**2 - 0.8 * epsilon
    determinant = epsilon * (0.8 * voltage**2 + 0.2)
    discriminant = trace**2 - 4.0 * determinant
    maximum_real = np.where(
        discriminant >= 0.0,
        (trace + np.sqrt(np.maximum(discriminant, 0.0))) / 2.0,
        trace / 2.0,
    )
    stable = maximum_real < 0.0

    figure, axes = plt.subplots(2, 1, figsize=(7.4, 5.25), sharex=True,
                                gridspec_kw={"height_ratios": [1.35, 1.0]})
    axes[0].plot(np.where(stable, current, np.nan), np.where(stable, voltage, np.nan),
                 color=GREEN, linewidth=3.0, label="stable equilibrium")
    axes[0].plot(np.where(~stable, current, np.nan), np.where(~stable, voltage, np.nan),
                 color=ORANGE, linewidth=2.5, linestyle="--", label="unstable equilibrium")
    axes[0].set(ylabel="equilibrium $v^*$", title="FitzHugh--Nagumo equilibrium branch")
    axes[0].legend(frameon=False, ncol=2, fontsize=8)
    axes[1].plot(current, maximum_real, color=PURPLE, linewidth=2.2)
    axes[1].fill_between(current, maximum_real, 0.0, where=stable,
                         color=GREEN, alpha=0.18, label="decay")
    axes[1].fill_between(current, maximum_real, 0.0, where=~stable,
                         color=ORANGE, alpha=0.18, label="growth")
    axes[1].axhline(0.0, color=INK, linewidth=1.0)
    axes[1].set(xlabel="applied current $I$", ylabel=r"$\max\,\mathrm{Re}(\lambda)$")
    for axis in axes:
        axis.set_xlim(-0.15, 1.9)
        axis.spines[["top", "right"]].set_visible(False)
        for stimulus in [0.0, 0.5, 1.6]:
            axis.axvline(stimulus, color="0.72", linewidth=0.8, linestyle=":")
    figure.tight_layout()
    save(figure, "fhn-equilibrium-branch")


def euler_accumulated_error() -> None:
    """Show Euler tangent steps beginning well and drifting from an exact solution."""
    rate = 1.0
    step = 0.4
    nodes = np.arange(0.0, 2.0 + step / 2, step)
    euler = np.empty_like(nodes)
    euler[0] = 1.0
    for index in range(nodes.size - 1):
        euler[index + 1] = euler[index] + step * rate * euler[index]
    fine_time = np.linspace(0.0, 2.0, 500)
    exact = np.exp(rate * fine_time)

    figure, axis = plt.subplots(figsize=(5.0, 3.4))
    axis.plot(fine_time, exact, color=VIOLET, linewidth=2.3, label="exact solution")
    axis.plot(nodes, euler, color=ORANGE, marker="o", linewidth=2.0,
              label="Euler steps")
    axis.vlines(nodes[1:], euler[1:], np.exp(nodes[1:]), color=PURPLE,
                linestyles=":", linewidth=1.1)
    axis.annotate("", xy=(nodes[1], 0.78), xytext=(nodes[0], 0.78),
                  arrowprops={"arrowstyle": "<->", "color": INK})
    axis.text(nodes[1] / 2, 0.66, r"$\Delta t$", ha="center", va="top", color=INK)
    axis.annotate(
        "accumulated error",
        xy=(nodes[-1], (euler[-1] + np.exp(nodes[-1])) / 2),
        xytext=(1.05, 6.8),
        arrowprops={"arrowstyle": "->", "color": PURPLE},
        color=PURPLE,
        fontsize=9,
    )
    axis.text(0.98, 0.04, r"$\dot x=x,\quad \Delta t=0.4$", transform=axis.transAxes,
              ha="right", va="bottom", fontsize=9, color=INK)
    axis.set(xlabel="time", ylabel="$x(t)$", xlim=(-0.03, 2.08), ylim=(0.48, 7.8))
    axis.set_xticks(nodes)
    axis.legend(loc="upper left", frameon=True, facecolor="white", edgecolor="none")
    axis.spines[["top", "right"]].set_visible(False)
    figure.tight_layout()
    save(figure, "euler-accumulated-error")


def ode_solver_comparison() -> None:
    """Compare Euler and classical fourth-order Runge--Kutta on one ODE."""
    step = 0.4
    nodes = np.arange(0.0, 2.0 + step / 2, step)
    euler = np.empty_like(nodes)
    rk4 = np.empty_like(nodes)
    euler[0] = rk4[0] = 1.0
    for index, time in enumerate(nodes[:-1]):
        euler[index + 1] = euler[index] + step * euler[index]
        value = rk4[index]
        k1 = value
        k2 = value + step * k1 / 2
        k3 = value + step * k2 / 2
        k4 = value + step * k3
        rk4[index + 1] = value + step * (k1 + 2*k2 + 2*k3 + k4) / 6

    fine_time = np.linspace(0.0, 2.0, 500)
    exact = np.exp(fine_time)
    for name, values, colour, label in [
        ("solver-euler", euler, ORANGE, "Euler"),
        ("solver-rk4", rk4, GREEN, "fourth-order Runge--Kutta"),
    ]:
        figure, axis = plt.subplots(figsize=(4.3, 2.65))
        axis.plot(fine_time, exact, color=VIOLET, linewidth=2.2, label="exact")
        axis.plot(nodes, values, marker="o", linestyle="--", color=colour,
                  linewidth=2.0, markersize=4, label=label)
        axis.set(xlabel="time", ylabel="$x(t)$", xlim=(-0.03, 2.03), ylim=(0.7, 7.8))
        axis.set_xticks(nodes)
        axis.legend(loc="upper left", frameon=True, facecolor="white", edgecolor="none",
                    fontsize=8)
        axis.spines[["top", "right"]].set_visible(False)
        figure.tight_layout()
        save(figure, name)


def _fhn_grid(current: float = 0.5) -> tuple[np.ndarray, ...]:
    v_values = np.linspace(-2.5, 2.5, 21)
    w_values = np.linspace(-1.0, 2.2, 17)
    vv, ww = np.meshgrid(v_values, w_values)
    parameters = {"I": current, "epsilon": 0.08}
    states = np.column_stack([vv.ravel(), ww.ravel()])
    rates = np.asarray([fitzhugh_nagumo(0.0, state, parameters) for state in states])
    dv = rates[:, 0].reshape(vv.shape)
    dw = rates[:, 1].reshape(ww.shape)
    return vv, ww, dv, dw


def _draw_fhn_quiver(axis: plt.Axes, current: float) -> tuple[np.ndarray, ...]:
    vv, ww, dv, dw = _fhn_grid(current)
    speed = np.hypot(dv, dw)
    scale = np.where(speed > 0, speed, 1.0)
    axis.quiver(vv, ww, dv / scale, dw / scale, color=PURPLE, alpha=0.62,
                pivot="mid", width=0.004, headwidth=3.4)
    return vv, ww, dv, dw


def _draw_fhn_nullclines(axis: plt.Axes, current: float) -> None:
    v_curve = np.linspace(-2.5, 2.5, 500)
    axis.plot(v_curve, v_curve - v_curve**3 / 3 + current,
              color=VIOLET, linewidth=2.2, label=r"$\dot v=0$")
    axis.plot(v_curve, (v_curve + 0.7) / 0.8,
              color=GREEN, linewidth=2.2, label=r"$\dot w=0$")


def _draw_fhn_trajectories(axis: plt.Axes, current: float) -> None:
    parameters = {"I": current, "epsilon": 0.08}
    times = np.linspace(0.0, 160.0, 3201)
    initial = [-1.0, -0.5]
    solution = simulate(fitzhugh_nagumo, initial, (0, 160), parameters, t_eval=times)
    axis.plot(solution.y[0], solution.y[1], color=INK, linewidth=1.7,
              label="trajectory")
    axis.scatter(*initial, color=INK, s=20, zorder=5)


def _format_phase_axis(axis: plt.Axes) -> None:
    axis.set(xlabel="$v$", ylabel="$w$", xlim=(-2.5, 2.5), ylim=(-1.0, 2.2))
    axis.spines[["top", "right"]].set_visible(False)


def fhn_progressive_phase_portrait() -> None:
    """Generate the four cumulative plots used to build the phase portrait."""
    current = 0.5
    vv, ww, _, _ = _fhn_grid(current)
    for name, stage in [
        ("fhn-step-grid", 1),
        ("fhn-step-quiver", 2),
        ("fhn-step-nullclines", 3),
        ("fhn-step-trajectories", 4),
    ]:
        figure, axis = plt.subplots(figsize=(4.8, 3.55))
        if stage == 1:
            axis.scatter(vv, ww, s=8, color=PURPLE, alpha=0.58)
        else:
            _draw_fhn_quiver(axis, current)
        if stage >= 3:
            _draw_fhn_nullclines(axis, current)
        if stage >= 4:
            _draw_fhn_trajectories(axis, current)
        _format_phase_axis(axis)
        figure.tight_layout()
        save(figure, name)


def fhn_phase_portraits() -> None:
    currents = [0.0, 0.5, 1.6]
    behaviours = ["retained rest", "retained oscillation", "retained rest"]
    figure, axes = plt.subplots(1, 3, figsize=(10.2, 3.55), sharex=True, sharey=True)
    for axis, current, behaviour in zip(axes, currents, behaviours):
        _draw_fhn_quiver(axis, current)
        _draw_fhn_nullclines(axis, current)
        _draw_fhn_trajectories(axis, current)
        _format_phase_axis(axis)
        axis.set_title(f"$I={current:.1f}$\n{behaviour}", fontsize=10)
    legend_items = [
        Line2D([0], [0], color=VIOLET, linewidth=2, label=r"$\dot v=0$"),
        Line2D([0], [0], color=GREEN, linewidth=2, label=r"$\dot w=0$"),
        Line2D([0], [0], color=INK, linewidth=2, label="trajectories"),
    ]
    figure.legend(handles=legend_items, loc="upper center", bbox_to_anchor=(0.5, 1.02),
                  ncol=3, frameon=True, facecolor="white", edgecolor="none")
    figure.tight_layout(rect=(0, 0, 1, 0.88))
    save(figure, "fhn-phase-portraits")


def toggle_phase_portrait() -> None:
    parameters = {"alpha_1": 5.0, "alpha_2": 5.0, "beta": 4.0, "gamma": 4.0}
    figure, axis = plt.subplots(figsize=(5.2, 4.5))
    phase_portrait(toggle_switch, parameters, (0, 5.5), (0, 5.5), ax=axis, density=42)
    guesses = np.array([[u, v] for u in np.linspace(0, 5, 7) for v in np.linspace(0, 5, 7)])
    equilibria = find_equilibria(toggle_switch, guesses, parameters)
    plot_equilibria(equilibria, ax=axis, size=90, stable_color=ORANGE)
    for initial in ([0.1, 0], [0, 0.1], [3, 3.2], [3.2, 3]):
        solution = simulate(toggle_switch, initial, (0, 15), parameters, t_eval=np.linspace(0, 15, 400))
        axis.plot(solution.y[0], solution.y[1], color=INK, linewidth=1.4)
    axis.set(xlabel="$u$: repressor 1", ylabel="$v$: repressor 2")
    axis.set_title("Three equilibria partition two expression states")
    save(figure, "toggle-phase-portrait")


def toggle_nullclines_and_trajectories() -> None:
    parameters = {"alpha_1": 5.0, "alpha_2": 5.0, "beta": 4.0, "gamma": 4.0}
    values = np.linspace(0, 5.5, 500)
    figure, axis = plt.subplots(figsize=(6.2, 4.1))
    axis.plot(parameters["alpha_1"] / (1 + values**parameters["beta"]), values,
              color=VIOLET, linewidth=2.4, label=r"$\dot u=0$")
    axis.plot(values, parameters["alpha_2"] / (1 + values**parameters["gamma"]),
              color=GREEN, linewidth=2.4, label=r"$\dot v=0$")
    axis.set(xlabel=r"$u$", ylabel=r"$v$", xlim=(0, 5.5), ylim=(0, 5.5))
    axis.legend(frameon=False)
    axis.spines[["top", "right"]].set_visible(False)
    save(figure, "toggle-nullclines")

    cases = [
        ("toggle-u-high", [0.1, 0.0], "Initial asymmetry selects high $u$"),
        ("toggle-v-high", [0.0, 0.1], "Opposite asymmetry selects high $v$"),
        ("toggle-symmetric", [0.0, 0.0], "Exact symmetry approaches the saddle"),
    ]
    times = np.linspace(0, 20, 1000)
    for name, initial, title in cases:
        solution = simulate(toggle_switch, initial, (0, 20), parameters, t_eval=times)
        figure, axis = plt.subplots(figsize=(7.0, 3.3))
        axis.plot(solution.t, solution.y[0], color=VIOLET, linewidth=2, label="$u$")
        axis.plot(solution.t, solution.y[1], color=GREEN, linewidth=2, linestyle="--", label="$v$")
        axis.set(xlabel="dimensionless time", ylabel="scaled concentration", title=title)
        axis.legend(frameon=False, ncol=2)
        axis.spines[["top", "right"]].set_visible(False)
        save(figure, name)


def _toggle_components() -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Return the shared grid and vector field for the worked toggle example."""
    values = np.linspace(0.0, 5.5, 23)
    uu, vv = np.meshgrid(values, values)
    parameters = {"alpha_1": 5.0, "alpha_2": 5.0, "beta": 4.0, "gamma": 4.0}
    du = parameters["alpha_1"] / (1.0 + vv**parameters["beta"]) - uu
    dv = parameters["alpha_2"] / (1.0 + uu**parameters["gamma"]) - vv
    return uu, vv, du, dv


def _draw_toggle_field(axis: plt.Axes) -> None:
    uu, vv, du, dv = _toggle_components()
    speed = np.hypot(du, dv)
    axis.quiver(uu, vv, du / np.maximum(speed, 1e-12),
                dv / np.maximum(speed, 1e-12), color=PURPLE, alpha=0.58,
                pivot="mid", width=0.004)


def _draw_toggle_nullclines(axis: plt.Axes) -> None:
    values = np.linspace(0.0, 5.5, 600)
    axis.plot(5.0 / (1.0 + values**4), values, color=VIOLET,
              linewidth=2.2, label=r"$\dot u=0$")
    axis.plot(values, 5.0 / (1.0 + values**4), color=GREEN,
              linewidth=2.2, label=r"$\dot v=0$")


def _toggle_equilibria():
    parameters = {"alpha_1": 5.0, "alpha_2": 5.0, "beta": 4.0, "gamma": 4.0}
    guesses = [[u, v] for u in np.linspace(0.0, 5.5, 9)
               for v in np.linspace(0.0, 5.5, 9)]
    return find_equilibria(toggle_switch, guesses, parameters)


def _format_toggle_axis(axis: plt.Axes) -> None:
    axis.set(xlabel="$u$: repressor 1", ylabel="$v$: repressor 2",
             xlim=(0.0, 5.5), ylim=(0.0, 5.5))
    axis.spines[["top", "right"]].set_visible(False)


def toggle_progression() -> None:
    """Build the worked phase portrait cumulatively from one matched dataset."""
    uu, vv, _, _ = _toggle_components()
    parameters = {"alpha_1": 5.0, "alpha_2": 5.0, "beta": 4.0, "gamma": 4.0}
    initials = ([0.1, 0.0], [0.0, 0.1], [3.0, 3.2], [3.2, 3.0])
    for name, stage in (("toggle-step-grid", 1), ("toggle-step-quiver", 2),
                        ("toggle-step-nullclines", 3),
                        ("toggle-step-equilibria", 4),
                        ("toggle-step-trajectories", 5)):
        figure, axis = plt.subplots(figsize=(5.0, 4.0))
        if stage == 1:
            axis.scatter(uu, vv, s=8, color=PURPLE, alpha=0.58)
        else:
            _draw_toggle_field(axis)
        if stage >= 3:
            _draw_toggle_nullclines(axis)
        if stage >= 4:
            plot_equilibria(_toggle_equilibria(), ax=axis, size=92)
        if stage >= 5:
            times = np.linspace(0.0, 20.0, 1001)
            for index, initial in enumerate(initials):
                solution = simulate(toggle_switch, initial, (0.0, 20.0),
                                    parameters, t_eval=times, method="LSODA")
                axis.plot(solution.y[0], solution.y[1], color=INK, linewidth=1.4,
                          label="matched trajectories" if index == 0 else None)
                axis.scatter(*initial, color=INK, s=15, zorder=5)
        _format_toggle_axis(axis)
        if stage >= 3:
            axis.legend(frameon=False, fontsize=8, loc="upper right")
        figure.tight_layout()
        save(figure, name)

    figure, axis = plt.subplots(figsize=(6.1, 4.2))
    _draw_toggle_field(axis)
    _draw_toggle_nullclines(axis)
    equilibria = _toggle_equilibria()
    plot_equilibria(equilibria, ax=axis, size=100)
    colours = [VIOLET, GREEN, VIOLET, GREEN]
    times = np.linspace(0.0, 20.0, 1001)
    for initial, colour in zip(initials, colours):
        solution = simulate(toggle_switch, initial, (0.0, 20.0), parameters,
                            t_eval=times, method="LSODA")
        axis.plot(solution.y[0], solution.y[1], color=colour, linewidth=1.8)
    _format_toggle_axis(axis)
    axis.text(4.15, 0.52, "high $u$ basin", color=VIOLET, weight="bold")
    axis.text(0.25, 4.62, "high $v$ basin", color=GREEN, weight="bold")
    axis.legend(frameon=False, fontsize=8, loc="center right")
    figure.tight_layout()
    save(figure, "toggle-basins")


def _toggle_seed_branches() -> list[tuple[str, np.ndarray, np.ndarray, np.ndarray, np.ndarray]]:
    """Natural-parameter branches from validated high-u, middle, and high-v seeds."""
    alpha_values = np.linspace(1.0, 8.0, 141)
    seeds = (("high $u$", np.array([4.9, 0.02])),
             ("intermediate", np.array([1.5, 1.5])),
             ("high $v$", np.array([0.02, 4.9])))
    branches = []
    for label, seed in seeds:
        states = np.full((alpha_values.size, 2), np.nan)
        residuals = np.full(alpha_values.size, np.nan)
        stable = np.zeros(alpha_values.size, dtype=bool)
        centre = int(np.argmin(np.abs(alpha_values - 5.0)))
        for indices in (range(centre, -1, -1), range(centre, alpha_values.size)):
            guess = seed.copy()
            for index in indices:
                alpha_1 = alpha_values[index]
                parameters = {"alpha_1": float(alpha_1), "alpha_2": 5.0,
                              "beta": 4.0, "gamma": 4.0}
                result = root(lambda state: toggle_switch(0.0, state, parameters), guess)
                residual = float(np.linalg.norm(result.fun, ord=np.inf))
                matched = np.linalg.norm(result.x - guess) < 0.35
                if not (result.success and residual < 1e-8 and matched
                        and np.all(result.x >= -1e-8)):
                    break
                states[index] = result.x
                residuals[index] = residual
                eig = np.linalg.eigvals(numerical_jacobian(toggle_switch, result.x,
                                                            parameters))
                stable[index] = bool(np.max(eig.real) < -1e-7)
                guess = result.x
        branches.append((label, alpha_values, states, residuals, stable))
    return branches


def toggle_continuation_figure() -> None:
    figure, axes = plt.subplots(2, 1, figsize=(7.2, 5.5), sharex=True,
                                gridspec_kw={"height_ratios": [1.5, 0.8]})
    colours = (VIOLET, ORANGE, GREEN)
    for (label, alpha, states, residuals, stable), colour in zip(
            _toggle_seed_branches(), colours):
        valid = np.isfinite(states[:, 0])
        for is_stable, linestyle in ((True, "-"), (False, "--")):
            mask = valid & (stable == is_stable)
            axes[0].plot(np.where(mask, alpha, np.nan),
                         np.where(mask, states[:, 0], np.nan), color=colour,
                         linestyle=linestyle, linewidth=2.1,
                         label=label if is_stable else None)
        axes[1].scatter(alpha[valid], residuals[valid], s=7, color=colour,
                        alpha=0.7, label=label)
    axes[0].set(ylabel=r"equilibrium $u^*$",
                title=r"Toggle equilibria; $\alpha_2=5$, $\beta=\gamma=4$")
    axes[0].legend(frameon=False, ncol=3, fontsize=8)
    axes[1].set(xlabel=r"production strength $\alpha_1$",
                ylabel=r"$\|f(x^*)\|_\infty$", yscale="log")
    axes[1].axhline(1e-8, color=INK, linestyle=":", linewidth=1)
    for axis in axes:
        axis.set_xlim(1.0, 8.0)
        axis.spines[["top", "right"]].set_visible(False)
    figure.tight_layout()
    save(figure, "toggle-continuation")


def brusselator_story() -> None:
    """Matched phase, trajectory, and local-stability evidence for a=1."""
    initial = [1.2, 2.0]
    times = np.linspace(0.0, 80.0, 1601)
    figure, axes = plt.subplots(1, 2, figsize=(9.0, 3.7), sharex=True, sharey=True)
    for axis, b_value in zip(axes, (1.5, 2.5)):
        parameters = {"a": 1.0, "b": b_value}
        x, y = np.meshgrid(np.linspace(0.2, 2.2, 24), np.linspace(0.3, 4.0, 24))
        dx = 1.0 - (b_value + 1.0) * x + x*x*y
        dy = b_value*x - x*x*y
        speed = np.hypot(dx, dy)
        axis.quiver(x, y, dx / np.maximum(speed, 1e-12),
                    dy / np.maximum(speed, 1e-12), color=PURPLE, alpha=0.48)
        solution = simulate(brusselator, initial, (0.0, 80.0), parameters,
                            t_eval=times, method="LSODA")
        axis.plot(solution.y[0], solution.y[1], color=VIOLET, linewidth=2)
        equilibrium = np.array([1.0, b_value])
        eig = np.linalg.eigvals(numerical_jacobian(brusselator, equilibrium, parameters))
        axis.scatter(*equilibrium, s=70, color=GREEN if np.max(eig.real) < 0 else ORANGE,
                     edgecolor=INK, zorder=5)
        axis.set(title=rf"$b={b_value}$", xlabel="$x$", xlim=(0.2, 2.2), ylim=(0.3, 4.0))
        axis.spines[["top", "right"]].set_visible(False)
    axes[0].set_ylabel("$y$")
    figure.tight_layout()
    save(figure, "brusselator-phase-portraits")

    figure, axes = plt.subplots(2, 2, figsize=(9.4, 5.0), sharex=True, sharey="row")
    for column, b_value in enumerate((1.5, 2.5)):
        solution = simulate(brusselator, initial, (0.0, 80.0),
                            {"a": 1.0, "b": b_value}, t_eval=times, method="LSODA")
        axes[0, column].plot(times, solution.y[0], color=VIOLET, linewidth=1.5)
        axes[0, column].axvspan(0, 30, color="0.88", alpha=0.7)
        keep = times >= 30
        axes[1, column].plot(times[keep], solution.y[0, keep], color=VIOLET, linewidth=1.5)
        axes[0, column].set_title(rf"$b={b_value}$")
        axes[1, column].set_xlabel("dimensionless time")
    axes[0, 0].set_ylabel("$x(t)$: full interval")
    axes[1, 0].set_ylabel("$x(t)$: retained")
    for axis in axes.ravel():
        axis.spines[["top", "right"]].set_visible(False)
    figure.tight_layout()
    save(figure, "brusselator-timeseries")

    b_values = np.linspace(0.5, 3.5, 241)
    max_real = []
    residuals = []
    for b_value in b_values:
        parameters = {"a": 1.0, "b": float(b_value)}
        equilibrium = np.array([1.0, b_value])
        residuals.append(np.linalg.norm(brusselator(0.0, equilibrium, parameters), ord=np.inf))
        max_real.append(np.max(np.linalg.eigvals(
            numerical_jacobian(brusselator, equilibrium, parameters)).real))
    max_real_array = np.asarray(max_real)
    figure, axes = plt.subplots(2, 1, figsize=(7.0, 5.3), sharex=True)
    axes[0].plot(b_values, b_values, color=PURPLE, linewidth=2.2)
    axes[0].set(ylabel=r"equilibrium $y^*=b$")
    axes[1].plot(b_values, max_real_array, color=VIOLET, linewidth=2.2)
    axes[1].axhline(0.0, color=INK, linewidth=1)
    axes[1].set(xlabel="$b$", ylabel=r"$\max\,\mathrm{Re}(\lambda)$")
    for axis in axes:
        axis.axvline(2.0, color=ORANGE, linestyle="--", linewidth=1.5)
        axis.axvline(1.5, color="0.65", linestyle=":", linewidth=1)
        axis.axvline(2.5, color="0.65", linestyle=":", linewidth=1)
        axis.spines[["top", "right"]].set_visible(False)
    axes[0].text(2.04, 0.65, "$b=2$: stability boundary", color=ORANGE, fontsize=9)
    figure.tight_layout()
    save(figure, "brusselator-continuation")


def _burst_solution(slow_rate: float):
    times = np.linspace(0.0, 1800.0, 9001)
    parameters = {"applied_current": 92.0, "phi": 0.04,
                  "slow_rate": slow_rate, "adaptation_gain": 18.0}
    return simulate(morris_lecar_bursting, [-55.0, 0.05, 0.0],
                    (0.0, 1800.0), parameters, t_eval=times, method="LSODA")


def bursting_story() -> None:
    """Progressive diagnostics for the canonical three-timescale simulation."""
    solution = _burst_solution(0.004)
    times = solution.t
    retained = times >= 600.0
    peaks, _ = find_peaks(solution.y[0, retained], prominence=20.0, distance=8)
    retained_times = times[retained]
    peak_times = retained_times[peaks]
    peak_voltage = solution.y[0, retained][peaks]

    figure, axis = plt.subplots(figsize=(8.6, 3.2))
    axis.plot(times, solution.y[0], color=VIOLET, linewidth=0.9)
    axis.set(xlabel="time", ylabel="membrane voltage $V$ (mV)")
    axis.spines[["top", "right"]].set_visible(False)
    figure.tight_layout(); save(figure, "burst-voltage-raw")

    figure, axis = plt.subplots(figsize=(8.6, 3.2))
    axis.plot(times, solution.y[0], color=VIOLET, linewidth=0.9)
    axis.axvspan(0, 600, color="0.88", alpha=0.75, label="transient")
    axis.axvspan(600, 1800, color=GREEN, alpha=0.08, label="retained interval")
    axis.set(xlabel="time", ylabel="$V$ (mV)")
    axis.legend(frameon=False, ncol=2)
    axis.spines[["top", "right"]].set_visible(False)
    figure.tight_layout(); save(figure, "burst-retained-window")

    zoom = (times >= 900) & (times <= 1150)
    figure, axis = plt.subplots(figsize=(8.6, 3.2))
    axis.plot(times[zoom], solution.y[0, zoom], color=VIOLET, linewidth=1.25)
    axis.set(xlabel="time", ylabel="$V$ (mV)", title="Spike-level zoom: 900--1150")
    axis.spines[["top", "right"]].set_visible(False)
    figure.tight_layout(); save(figure, "burst-spike-zoom")

    figure, axes = plt.subplots(2, 1, figsize=(8.6, 5.0), sharex=False)
    axes[0].plot(retained_times, solution.y[0, retained], color=VIOLET, linewidth=0.85)
    axes[0].scatter(peak_times, peak_voltage, color=ORANGE, s=16, label="detected peaks")
    axes[0].set(ylabel="$V$ (mV)")
    axes[0].legend(frameon=False)
    intervals = np.diff(peak_times)
    axes[1].plot(peak_times[1:], intervals, color=PURPLE, marker="o", markersize=3,
                 linewidth=1.1)
    axes[1].set(xlabel="time of later peak", ylabel="interspike interval")
    for axis in axes:
        axis.spines[["top", "right"]].set_visible(False)
    figure.tight_layout(); save(figure, "burst-peak-diagnostics")

    figure, axes = plt.subplots(2, 1, figsize=(8.6, 4.8), sharex=True)
    axes[0].plot(times, solution.y[0], color=VIOLET, linewidth=0.8)
    axes[1].plot(times, solution.y[2], color=ORANGE, linewidth=1.2)
    axes[0].set(ylabel="$V$ (mV)")
    axes[1].set(xlabel="time", ylabel="adaptation $a$")
    for axis in axes:
        axis.axvline(600, color="0.6", linestyle=":", linewidth=1)
        axis.spines[["top", "right"]].set_visible(False)
    figure.tight_layout(); save(figure, "burst-aligned-adaptation")

    figure, axis = plt.subplots(figsize=(6.3, 4.2))
    axis.plot(solution.y[0, retained], solution.y[1, retained], color=VIOLET,
              linewidth=0.8)
    axis.set(xlabel="membrane voltage $V$ (mV)", ylabel="gate $w$",
             title="Retained voltage--gate projection")
    axis.spines[["top", "right"]].set_visible(False)
    figure.tight_layout(); save(figure, "burst-phase-projection")

    faster = _burst_solution(0.008)
    figure, axes = plt.subplots(2, 2, figsize=(9.4, 5.0), sharex=True, sharey="row")
    for column, (rate, current) in enumerate(((0.004, solution), (0.008, faster))):
        axes[0, column].plot(current.t, current.y[0], color=VIOLET, linewidth=0.75)
        axes[1, column].plot(current.t, current.y[2], color=ORANGE, linewidth=1.0)
        axes[0, column].set_title(rf"slow rate $={rate:.3f}$")
        axes[1, column].set_xlabel("time")
    axes[0, 0].set_ylabel("$V$ (mV)")
    axes[1, 0].set_ylabel("adaptation $a$")
    for axis in axes.ravel():
        axis.set_xlim(600, 1800)
        axis.spines[["top", "right"]].set_visible(False)
    figure.tight_layout(); save(figure, "burst-slow-rate-comparison")


def stability_plane() -> None:
    trace = np.linspace(-4, 4, 300)
    determinant = np.linspace(-2, 5, 300)
    tt, dd = np.meshgrid(trace, determinant)
    figure, axis = plt.subplots(figsize=(6.1, 4.2))
    axis.contourf(tt, dd, ((tt < 0) & (dd > 0)).astype(int), levels=[0.5, 1.5], colors=["#DFF4D4"])
    axis.contourf(tt, dd, (dd < 0).astype(int), levels=[0.5, 1.5], colors=["#FCE1D5"])
    axis.plot(trace, trace**2 / 4, color=VIOLET, linewidth=2, label=r"$\tau^2=4\Delta$")
    axis.axvline(0, color=PURPLE, linestyle="--", linewidth=1.4)
    axis.axhline(0, color=INK, linewidth=1)
    axis.text(-2.9, 2.6, "stable", color=GREEN, weight="bold")
    axis.text(1.3, 2.6, "unstable", color=ORANGE, weight="bold")
    axis.text(1.8, -1.0, "saddle", color=ORANGE, weight="bold")
    axis.set(xlabel=r"trace $\tau$", ylabel=r"determinant $\Delta$", xlim=(-4, 4), ylim=(-2, 5))
    axis.spines[["top", "right"]].set_visible(False)
    save(figure, "trace-determinant")


def normal_forms() -> None:
    parameter = np.linspace(-1.5, 1.5, 400)
    figure, axes = plt.subplots(1, 3, figsize=(10.2, 3.1), sharey=True)
    positive = parameter >= 0
    axes[0].plot(parameter[positive], np.sqrt(parameter[positive]), color=GREEN, linewidth=2)
    axes[0].plot(parameter[positive], -np.sqrt(parameter[positive]), color=ORANGE, linestyle="--", linewidth=2)
    axes[0].set_title("saddle--node")
    axes[1].plot(parameter, np.zeros_like(parameter), color=GREEN, linewidth=2)
    axes[1].plot(parameter, parameter, color=ORANGE, linestyle="--", linewidth=2)
    axes[1].set_title("transcritical")
    axes[2].plot(parameter, np.zeros_like(parameter), color=ORANGE, linestyle="--", linewidth=2)
    axes[2].plot(parameter[positive], np.sqrt(parameter[positive]), color=GREEN, linewidth=2)
    axes[2].plot(parameter[positive], -np.sqrt(parameter[positive]), color=GREEN, linewidth=2)
    axes[2].set_title("supercritical pitchfork")
    for axis in axes:
        axis.axvline(0, color=INK, linewidth=0.8)
        axis.set_xlabel("parameter")
        axis.spines[["top", "right"]].set_visible(False)
    axes[0].set_ylabel("equilibrium")
    figure.tight_layout()
    save(figure, "normal-form-branches")


def fhn_equilibrium_portrait() -> None:
    parameters = {"I": 0.5, "epsilon": 0.08}
    guesses = [[v, w] for v in np.linspace(-2.5, 2.5, 9)
               for w in np.linspace(-1.0, 2.2, 7)]
    equilibria = find_equilibria(fitzhugh_nagumo, guesses, parameters)
    figure, axis = plt.subplots(figsize=(4.8, 3.55))
    _draw_fhn_quiver(axis, parameters["I"])
    _draw_fhn_nullclines(axis, parameters["I"])
    _draw_fhn_trajectories(axis, parameters["I"])
    plot_equilibria(equilibria, ax=axis, size=95)
    _format_phase_axis(axis)
    axis.legend(loc="upper center", bbox_to_anchor=(0.5, 1.17), ncol=4,
                frameon=True, facecolor="white", edgecolor="none", fontsize=8)
    figure.tight_layout()
    save(figure, "fhn-step-equilibria")


def logistic_cobwebs() -> None:
    parameters = [2.8, 3.2, 3.8]
    titles = ["stable fixed point", "periodic orbit", "irregular orbit"]
    figure, axes = plt.subplots(1, 3, figsize=(10.2, 3.35), sharex=True, sharey=True)
    domain = np.linspace(0, 1, 500)
    for axis, rate, title in zip(axes, parameters, titles):
        axis.plot(domain, rate * domain * (1 - domain), color=VIOLET, linewidth=2,
                  label=r"$F(x)=rx(1-x)$")
        axis.plot(domain, domain, color=INK, linestyle="--", linewidth=1.2,
                  label=r"$y=x$")
        state = 0.2
        for _ in range(45):
            next_state = rate * state * (1 - state)
            axis.plot([state, state], [state, next_state], color=ORANGE, linewidth=0.75)
            axis.plot([state, next_state], [next_state, next_state], color=ORANGE, linewidth=0.75)
            state = next_state
        axis.set(title=rf"$r={rate}$\n{title}", xlabel=r"$x_n$", xlim=(0, 1), ylim=(0, 1))
        axis.spines[["top", "right"]].set_visible(False)
    axes[0].set_ylabel(r"$x_{n+1}$")
    figure.legend(*axes[0].get_legend_handles_labels(), loc="upper center", ncol=2,
                  frameon=True, facecolor="white", edgecolor="none")
    figure.tight_layout(rect=(0, 0, 1, 0.88))
    save(figure, "logistic-cobwebs")


def logistic_bifurcation_and_lyapunov() -> None:
    rates = np.linspace(2.5, 4.0, 900)
    branch_r: list[float] = []
    branch_x: list[float] = []
    exponents = []
    for rate in rates:
        state = 0.217
        derivative_logs = []
        for iteration in range(1400):
            state = rate * state * (1 - state)
            if iteration >= 1000:
                branch_r.append(rate)
                branch_x.append(state)
                derivative_logs.append(np.log(max(abs(rate * (1 - 2 * state)), 1e-14)))
        exponents.append(np.mean(derivative_logs))
    figure, axis = plt.subplots(figsize=(7.2, 3.6))
    axis.scatter(branch_r, branch_x, s=0.08, color=PURPLE, rasterized=True)
    axis.set(xlabel="growth parameter $r$", ylabel="retained long-term $x_n$",
             xlim=(2.5, 4.0), ylim=(0, 1))
    axis.spines[["top", "right"]].set_visible(False)
    figure.tight_layout()
    save(figure, "logistic-bifurcation")

    figure, axes = plt.subplots(2, 1, figsize=(7.2, 5.4), sharex=True)
    axes[0].scatter(branch_r, branch_x, s=0.08, color=PURPLE, rasterized=True)
    axes[0].set(ylabel="long-term $x_n$", ylim=(0, 1), title="Logistic-map bifurcation diagram")
    axes[1].plot(rates, exponents, color=GREEN, linewidth=1.4)
    axes[1].axhline(0, color=INK, linestyle="--", linewidth=1)
    axes[1].set(xlabel="growth parameter $r$", ylabel=r"Lyapunov exponent $\lambda$")
    for axis in axes:
        axis.spines[["top", "right"]].set_visible(False)
    figure.tight_layout()
    save(figure, "logistic-bifurcation-lyapunov")


def continuation_explanations() -> None:
    x = np.linspace(-1.15, 1.15, 400)
    mu = x**2
    figure, axis = plt.subplots(figsize=(5.2, 3.7))
    axis.plot(mu, x, color=VIOLET, linewidth=2.2)
    corrected = np.array([0.49, 0.7])
    tangent = np.array([0.82, 0.57])
    predictor = corrected + 0.24 * tangent
    axis.scatter(*corrected, color=GREEN, s=55, label="corrected point", zorder=4)
    axis.annotate("predict", predictor, corrected,
                  arrowprops={"arrowstyle": "->", "color": ORANGE, "lw": 2})
    normal = np.array([tangent[1], -tangent[0]])
    line = np.vstack([predictor - 0.25 * normal, predictor + 0.25 * normal])
    axis.plot(line[:, 0], line[:, 1], color=ORANGE, linestyle="--", label="corrector hyperplane")
    axis.scatter(*predictor, color=ORANGE, s=55, label="predictor", zorder=4)
    axis.set(xlabel=r"parameter $\mu$", ylabel=r"equilibrium $x^*$", xlim=(-0.05, 1.3))
    axis.legend(frameon=False, fontsize=8)
    axis.spines[["top", "right"]].set_visible(False)
    figure.tight_layout()
    save(figure, "continuation-predict-correct")

    samples = np.linspace(-1.1, 1.1, 120)
    figure, axes = plt.subplots(1, 2, figsize=(7.2, 3.2))
    axes[0].plot(samples**2, samples, color=VIOLET, linewidth=2)
    axes[0].scatter(samples[::9]**2, samples[::9], c=np.abs(samples[::9]) < 0.12,
                    cmap="coolwarm", s=24)
    axes[0].set(xlabel=r"$\mu$", ylabel=r"$x^*$", title="branch and candidate fold")
    residual = 2e-10 * (1 + 20 * np.exp(-samples**2 / 0.02))
    axes[1].semilogy(samples**2, residual, color=GREEN)
    axes[1].axhline(1e-8, color=ORANGE, linestyle="--", label="acceptance tolerance")
    axes[1].set(xlabel=r"$\mu$", ylabel="corrector residual", title="numerical verification")
    axes[1].legend(frameon=False, fontsize=8)
    for axis in axes:
        axis.spines[["top", "right"]].set_visible(False)
    figure.tight_layout()
    save(figure, "continuation-diagnostics")

    figure, axes = plt.subplots(1, 2, figsize=(7.2, 3.25))
    axes[0].plot(mu, x, color=VIOLET, linewidth=2)
    axes[0].set(title="continuation: all equilibria", xlabel=r"$\mu$", ylabel=r"$x^*$")
    time = np.linspace(0, 10, 400)
    for initial in [-1.1, -0.2, 0.2, 1.1]:
        axes[1].plot(time, np.sign(initial) * (1 - np.exp(-time)) + initial * np.exp(-time),
                     linewidth=1.4)
    axes[1].set(title="simulation: one trajectory per start", xlabel="time", ylabel="$x(t)$")
    for axis in axes:
        axis.spines[["top", "right"]].set_visible(False)
    figure.tight_layout()
    save(figure, "continuation-versus-simulation")

    angle = np.linspace(0, 2 * np.pi, 500)
    figure, axes = plt.subplots(1, 2, figsize=(7.2, 3.15))
    axes[0].plot(np.cos(angle), np.sin(angle), color=VIOLET, linewidth=2)
    axes[0].scatter([1], [0], color=ORANGE, zorder=3)
    axes[0].annotate("integrate for $T$", xy=(0, 1), xytext=(0.55, 0.65),
                     arrowprops={"arrowstyle": "->", "color": ORANGE})
    axes[0].set(title=r"closure: $\Phi_T(x_0)=x_0$", xlabel="$x_1$", ylabel="$x_2$", aspect="equal")
    axes[1].plot(angle, np.cos(angle), color=GREEN)
    axes[1].axvline(2 * np.pi, color=ORANGE, linestyle="--")
    axes[1].set(title="one period", xlabel="time", ylabel="$x_1(t)$")
    for axis in axes:
        axis.spines[["top", "right"]].set_visible(False)
    figure.tight_layout()
    save(figure, "shooting-periodic-orbit")


def epidemic_figures() -> None:
    times = np.linspace(0, 180, 1200)
    sir_parameters = {"beta": 0.32, "gamma": 0.1}
    sir_solution = simulate(sir, [0.999, 0.001, 0.0], (0, 180), sir_parameters, t_eval=times)
    figure, axis = plt.subplots(figsize=(7.0, 3.7))
    for series, colour, label in zip(sir_solution.y, [VIOLET, ORANGE, GREEN], ["susceptible", "infectious", "recovered"]):
        axis.plot(times, series, color=colour, linewidth=2, label=label)
    axis.set(xlabel="time (days)", ylabel="population fraction", ylim=(0, 1.02))
    axis.legend(loc="upper center", bbox_to_anchor=(0.5, 1.18), ncol=3,
                frameon=True, facecolor="white", edgecolor="none")
    axis.spines[["top", "right"]].set_visible(False)
    figure.tight_layout()
    save(figure, "sir-timeseries")

    seir_parameters = {"beta": 0.32, "sigma": 1 / 4.0, "gamma": 0.1}
    seir_solution = simulate(seir, [0.999, 0.0, 0.001, 0.0], (0, 180), seir_parameters, t_eval=times)
    figure, axes = plt.subplots(1, 2, figsize=(8.2, 3.35), sharex=True, sharey=True)
    axes[0].plot(times, sir_solution.y[1], color=ORANGE, linewidth=2)
    axes[0].set_title("SIR: infection is immediate")
    axes[1].plot(times, seir_solution.y[2], color=ORANGE, linewidth=2)
    axes[1].plot(times, seir_solution.y[1], color=VIOLET, linestyle="--", label="exposed")
    axes[1].set_title("SEIR: latent stage delays infection")
    axes[1].legend(frameon=False)
    for axis in axes:
        axis.set(xlabel="time (days)", ylabel="population fraction")
        axis.spines[["top", "right"]].set_visible(False)
    figure.tight_layout()
    save(figure, "sir-seir-comparison")

    figure, axis = plt.subplots(figsize=(7.0, 3.6))
    for beta_value, colour in zip([0.16, 0.24, 0.32], [GREEN, PURPLE, ORANGE]):
        params = {"beta": beta_value, "gamma": 0.1}
        solution = simulate(sir, [0.999, 0.001, 0.0], (0, 180), params, t_eval=times)
        axis.plot(times, solution.y[1], color=colour, linewidth=2,
                  label=rf"$\beta={beta_value:.2f}$, $R_0={beta_value / 0.1:.1f}$")
    axis.set(xlabel="time (days)", ylabel="infectious fraction")
    axis.legend(frameon=False)
    axis.spines[["top", "right"]].set_visible(False)
    figure.tight_layout()
    save(figure, "sir-parameter-sweep")

    rng = np.random.default_rng(9)
    sample_times = np.arange(0, 91, 5)
    truth = simulate(sir, [0.999, 0.001, 0], (0, 90), {"beta": 0.27, "gamma": 0.11}, t_eval=sample_times)
    observed = np.clip(0.27 * truth.y[0] * truth.y[1] + rng.normal(0, 0.0015, sample_times.size), 0, None)
    fitted = simulate(sir, [0.999, 0.001, 0], (0, 90), {"beta": 0.265, "gamma": 0.108}, t_eval=times[times <= 90])
    figure, axes = plt.subplots(1, 2, figsize=(8.2, 3.25))
    axes[0].scatter(sample_times, observed, color=ORANGE, label="synthetic observations")
    axes[0].plot(fitted.t, 0.265 * fitted.y[0] * fitted.y[1], color=PURPLE, label="fitted incidence")
    axes[0].set(xlabel="time (days)", ylabel="incidence", title="fit the observed quantity")
    axes[0].legend(frameon=False, fontsize=8)
    prediction = np.interp(sample_times, fitted.t, 0.265 * fitted.y[0] * fitted.y[1])
    axes[1].axhline(0, color=INK, linewidth=1)
    axes[1].scatter(sample_times, observed - prediction, color=GREEN)
    axes[1].set(xlabel="time (days)", ylabel="observed $-$ predicted", title="inspect residual structure")
    for axis in axes:
        axis.spines[["top", "right"]].set_visible(False)
    figure.tight_layout()
    save(figure, "sir-synthetic-fit")


def chaos_and_signal_figures() -> None:
    iterations = np.arange(90)
    states = []
    for initial in [0.2, 0.200001]:
        values = [initial]
        for _ in iterations[1:]:
            values.append(3.9 * values[-1] * (1 - values[-1]))
        states.append(values)
    figure, axis = plt.subplots(figsize=(7.0, 3.4))
    axis.plot(iterations, states[0], color=VIOLET, linewidth=1.2, label="$x_0=0.2$")
    axis.plot(iterations, states[1], color=ORANGE, linewidth=1.0, linestyle="--", label="$x_0=0.200001$")
    axis.set(xlabel="iteration", ylabel="$x_n$")
    axis.legend(frameon=False)
    axis.spines[["top", "right"]].set_visible(False)
    figure.tight_layout()
    save(figure, "logistic-sensitive-trajectories")

    times = np.linspace(0, 45, 9000)
    parameters = {"sigma": 10.0, "rho": 28.0, "beta": 8 / 3}
    solution = simulate(lorenz, [1, 1, 1], (0, 45), parameters, t_eval=times, method="DOP853")
    figure = plt.figure(figsize=(6.2, 4.5))
    axis = figure.add_subplot(111, projection="3d")
    axis.plot(*solution.y, color=PURPLE, linewidth=0.55)
    axis.set(xlabel="$x$", ylabel="$y$", zlabel="$z$", title="Lorenz trajectory in three-dimensional phase space")
    figure.tight_layout()
    save(figure, "lorenz-3d")

    figure, axes = plt.subplots(2, 1, figsize=(7.2, 4.6), sharex=True)
    axes[0].plot(times, solution.y[0], color=VIOLET, linewidth=0.8, label="$x(t)$")
    nearby = simulate(lorenz, [1.000001, 1, 1], (0, 45), parameters, t_eval=times, method="DOP853")
    distance = np.linalg.norm(solution.y - nearby.y, axis=0)
    axes[1].semilogy(times, np.maximum(distance, 1e-14), color=ORANGE)
    axes[0].legend(frameon=False)
    axes[0].set(ylabel="state")
    axes[1].set(xlabel="time", ylabel="trajectory distance")
    for axis in axes:
        axis.spines[["top", "right"]].set_visible(False)
    figure.tight_layout()
    save(figure, "lorenz-sensitivity")

    signal_times = np.linspace(0, 180, 3601)
    rep = simulate(repressilator, [0.2, 1.3, 2.1], (0, 180),
                   {"alpha": 10.0, "hill": 3.0, "basal": 0.0}, t_eval=signal_times)
    keep = signal_times >= 60
    time_kept = signal_times[keep]
    signal = rep.y[0, keep]
    peaks, _ = find_peaks(signal, prominence=0.5, distance=80)
    figure, axis = plt.subplots(figsize=(7.2, 3.5))
    for series, colour, label in zip(rep.y, [VIOLET, GREEN, ORANGE], ["protein 1", "protein 2", "protein 3"]):
        axis.plot(signal_times, series, color=colour, linewidth=1.4, label=label)
    axis.scatter(time_kept[peaks], signal[peaks], color=INK, s=23, zorder=5, label="detected peaks")
    axis.axvspan(0, 60, color="0.85", alpha=0.7, label="discarded transient")
    axis.set(xlabel="dimensionless time", ylabel="scaled protein")
    axis.legend(loc="upper center", bbox_to_anchor=(0.5, 1.2), ncol=3, frameon=False, fontsize=8)
    axis.spines[["top", "right"]].set_visible(False)
    figure.tight_layout()
    save(figure, "repressilator-peaks")

    centred = signal - np.mean(signal)
    frequencies = np.fft.rfftfreq(centred.size, d=time_kept[1] - time_kept[0])
    power = np.abs(np.fft.rfft(centred))**2
    dominant = np.argmax(power[1:]) + 1
    figure, axis = plt.subplots(figsize=(7.0, 3.35))
    axis.plot(frequencies, power / power.max(), color=PURPLE, linewidth=1.5)
    axis.axvline(frequencies[dominant], color=ORANGE, linestyle="--",
                 label=rf"dominant $f={frequencies[dominant]:.3f}$")
    axis.set(xlabel="frequency (cycles per model-time unit)", ylabel="normalised power", xlim=(0, 0.5))
    axis.legend(frameon=False)
    axis.spines[["top", "right"]].set_visible(False)
    figure.tight_layout()
    save(figure, "repressilator-spectrum")


def main() -> None:
    plt.rcParams.update({"font.size": 11, "axes.titleweight": "bold", "axes.edgecolor": INK})
    OUTPUT.mkdir(parents=True, exist_ok=True)
    ode_pde_intro_figures()
    hill_repression_figure()
    fhn_timeseries()
    fhn_continuation_story()
    euler_accumulated_error()
    ode_solver_comparison()
    fhn_progressive_phase_portrait()
    fhn_phase_portraits()
    toggle_phase_portrait()
    toggle_nullclines_and_trajectories()
    toggle_progression()
    toggle_continuation_figure()
    brusselator_story()
    bursting_story()
    stability_plane()
    normal_forms()
    fhn_equilibrium_portrait()
    logistic_cobwebs()
    logistic_bifurcation_and_lyapunov()
    continuation_explanations()
    epidemic_figures()
    chaos_and_signal_figures()


if __name__ == "__main__":
    main()
