#!/usr/bin/env python3
"""Generate paired student/instructor notebooks from reviewable source cells."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def markdown(source: str) -> dict:
    return {"cell_type": "markdown", "metadata": {}, "source": source.splitlines(True)}


def code(source: str) -> dict:
    return {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": source.splitlines(True),
    }


def notebook(cells: list[dict]) -> dict:
    prepared = [{**cell, "id": f"cell-{index:03d}"} for index, cell in enumerate(cells, 1)]
    return {
        "cells": prepared,
        "metadata": {
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "language_info": {"name": "python", "version": "3"},
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }


def write_pair(number: int, slug: str, student: list[dict], instructor: list[dict]) -> None:
    name = f"workshop{number}-{slug}.ipynb"
    for audience, cells in (("student", student), ("instructor", instructor)):
        target = ROOT / "notebooks" / audience / name
        target.write_text(json.dumps(notebook(cells), indent=1) + "\n")


SETUP = """from pathlib import Path
import sys
from collections.abc import Callable
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
from scipy.optimize import root, least_squares
from scipy.signal import find_peaks

for candidate in [Path.cwd(), *Path.cwd().parents]:
    package_dir = candidate / "python"
    if package_dir.exists():
        sys.path.insert(0, str(package_dir))
        break

from semtm0009 import *
from semtm0009.plotting import (
    state_grid, evaluate_vector_field, plot_vector_field, plot_nullclines,
    plot_trajectories, phase_portrait, plot_equilibria, equilibrium_branch,
)
plt.rcParams.update({"figure.figsize": (7, 4), "axes.spines.top": False,
                     "axes.spines.right": False})
"""

INTRO = markdown(
    "# SEMTM0009 pure-Python workshop\n\n"
    "Work from biology to equations to code. Run cells in order and retain the model, parameters, "
    "initial state, numerical settings, and validation evidence with every result.\n\n"
    "The notebooks use PEP 484 annotations: `FloatArray` represents floating NumPy state/rate vectors, "
    "model-specific parameter schemas catch missing or misspelled names, and return annotations encode "
    "the expected mathematical output. Static types cannot prove vector length, units, or numerical "
    "accuracy, so runtime checks and mathematical validation remain necessary."
)


def workshop1() -> None:
    shared = [
        INTRO,
        markdown(r"""## Workshop 1 — from ODE solvers to phase portraits

This notebook follows the lecture sequence:

1. compare numerical ODE solvers;
2. complete a FitzHugh–Nagumo simulation and phase portrait;
3. transfer the workflow to a genetic toggle switch.

Keep the equations, state order, parameters, initial conditions, solver settings, and validation evidence beside every result."""),
        code(SETUP),
        markdown(r"""## Part A — how an ODE solver constructs a trajectory

Use the test problem

$$\dot x=x,\qquad x(0)=1,$$

whose exact solution is $x(t)=e^t$. Euler uses one slope per step,

$$x_{n+1}=x_n+\Delta t\,f(t_n,x_n),$$

whereas classical Runge–Kutta (RK4) combines four slopes. Comparing both methods against the same exact solution isolates numerical error from model error."""),
        code("""def exponential_rhs(t: float, x: float) -> float:
    return x

def euler_scalar(rhs: Callable[[float, float], float], x0: float,
                 times: FloatArray) -> FloatArray:
    values = np.empty_like(times)
    values[0] = x0
    for n in range(len(times) - 1):
        dt = times[n + 1] - times[n]
        values[n + 1] = values[n] + dt*rhs(times[n], values[n])
    return values

def rk4_scalar(rhs: Callable[[float, float], float], x0: float,
               times: FloatArray) -> FloatArray:
    values = np.empty_like(times)
    values[0] = x0
    for n in range(len(times) - 1):
        t, x = times[n], values[n]
        dt = times[n + 1] - times[n]
        k1 = rhs(t, x)
        k2 = rhs(t + dt/2, x + dt*k1/2)
        k3 = rhs(t + dt/2, x + dt*k2/2)
        k4 = rhs(t + dt, x + dt*k3)
        values[n + 1] = x + dt*(k1 + 2*k2 + 2*k3 + k4)/6
    return values"""),
        code("""coarse_times = np.arange(0.0, 2.0 + 0.2, 0.2)
fine_times = np.linspace(0.0, 2.0, 500)
euler_values = euler_scalar(exponential_rhs, 1.0, coarse_times)
rk4_values = rk4_scalar(exponential_rhs, 1.0, coarse_times)

fig, axes = plt.subplots(1, 2, figsize=(11, 4), sharex=True, sharey=True)
for ax, values, name, color in zip(
        axes, [euler_values, rk4_values], ['Euler', 'RK4'],
        ['tab:orange', 'tab:green']):
    ax.plot(fine_times, np.exp(fine_times), color='black', label='exact')
    ax.plot(coarse_times, values, '--o', color=color, label=name)
    ax.set(title=name, xlabel='time', ylabel='x(t)')
    ax.legend()

print(f'Euler final error: {abs(euler_values[-1] - np.exp(2)):.3e}')
print(f'RK4 final error:   {abs(rk4_values[-1] - np.exp(2)):.3e}')"""),
        markdown("""**Interpretation.** Both methods approximate the same mathematical trajectory using the same step size. RK4 usually has much smaller global error, but it evaluates the rate four times per step. `solve_ivp` adds adaptive step-size control and offers methods suited to different numerical problems.

Try increasing the step size. At what point would the numerical error change your scientific interpretation?"""),
        markdown(r"""## Part B — complete FitzHugh–Nagumo example

The FitzHugh–Nagumo model couples a fast voltage-like state $v$ to a slower recovery state $w$:

$$\dot v=v-v^3/3-w+I,\qquad
\dot w=\varepsilon(v+0.7-0.8w).$$

We use the state order $\mathbf{x}=(v,w)$ everywhere."""),
        markdown("""### 1. Translate the equations into one right-hand-side function

The state order in the returned array must match the order used everywhere else. Named rate variables make the correspondence visible."""),
        code("""def fhn_explicit(t: float, state: FloatArray,
                 p: FHNParameters) -> FloatArray:
    v, w = state
    v_dot = v - v**3/3 - w + p['I']
    w_dot = p['epsilon']*(v + 0.7 - 0.8*w)
    return np.array([v_dot, w_dot])

pars = {'I': 0.5, 'epsilon': 0.08}
print(fhn_explicit(0.0, [-1.0, 1.0], pars))"""),
        markdown("""### 2. Integrate and plot both state variables

An initial-value solver estimates a trajectory through time. The rows of `sol.y` preserve the declared state order `(v, w)`. Check solver success before interpreting the output."""),
        code("""times = np.linspace(0, 120, 2400)
sol = solve_ivp(lambda t, x: fhn_explicit(t, x, pars), (0, 120), [-1, 1],
                t_eval=times, method='LSODA', rtol=1e-8, atol=1e-10)
assert sol.success
plt.plot(sol.t, sol.y[0], label='v')
plt.plot(sol.t, sol.y[1], label='w')
plt.xlabel('time'); plt.ylabel('state'); plt.legend();"""),
        markdown(r"""### 3. Sample the phase space

A two-dimensional phase space contains every possible state $(v,w)$. A rectangular grid is the Cartesian product of sampled $v$ and $w$ coordinates; it is not a trajectory."""),
        code("""v_values = np.linspace(-2.5, 2.5, 21)
w_values = np.linspace(-1.0, 2.2, 17)
V, W = np.meshgrid(v_values, w_values)
states = np.column_stack([V.ravel(), W.ravel()])
plt.scatter(V, W, s=8); plt.xlabel('v'); plt.ylabel('w');"""),
        markdown(r"""### 4. Evaluate the vector field

At grid point $(V_{ij},W_{ij})$, evaluate $(\dot V_{ij},\dot W_{ij})=\mathbf f(V_{ij},W_{ij})$. Normalising preserves direction while suppressing large magnitude differences."""),
        code("""rates = np.array([fhn_explicit(0.0, state, pars) for state in states])
dV = rates[:, 0].reshape(V.shape)
dW = rates[:, 1].reshape(W.shape)
speed = np.hypot(dV, dW)
scale = np.where(speed > 0, speed, 1)
fig, ax = plt.subplots()
ax.quiver(V, W, dV/scale, dW/scale)
ax.set(xlabel='v', ylabel='w');"""),
        markdown(r"""### 5. Add nullclines

On the $v$-nullcline, $\dot v=0$; on the $w$-nullcline, $\dot w=0$. Their intersections satisfy both balance equations and are candidate equilibria."""),
        code("""v_curve = np.linspace(-2.5, 2.5, 500)
v_nullcline = v_curve - v_curve**3/3 + pars['I']
w_nullcline = (v_curve + 0.7)/0.8
fig, ax = plt.subplots()
ax.quiver(V, W, dV/scale, dW/scale, alpha=0.55)
ax.plot(v_curve, v_nullcline, label=r'$dv/dt=0$')
ax.plot(v_curve, w_nullcline, label=r'$dw/dt=0$')
ax.set(xlabel='v', ylabel='w', xlim=(-2.5, 2.5), ylim=(-1, 2.2)); ax.legend();"""),
        markdown("""### 6. Add trajectories from declared initial states

Each curve below is a different initial-value problem. Arrows describe local directions everywhere; trajectories show realised motion only from the selected starts."""),
        code("""initial_states = [[-1.5, 1.4], [0.0, 0.0]]
fig, ax = plt.subplots()
ax.quiver(V, W, dV/scale, dW/scale, alpha=0.45)
ax.plot(v_curve, v_nullcline, label=r'$dv/dt=0$')
ax.plot(v_curve, w_nullcline, label=r'$dw/dt=0$')
for initial in initial_states:
    trial = simulate(fhn_explicit, initial, (0, 120), pars, t_eval=times)
    ax.plot(trial.y[0], trial.y[1], color='black')
    ax.scatter(*initial, color='black', s=18)
ax.set(xlabel='v', ylabel='w', xlim=(-2.5, 2.5), ylim=(-1, 2.2)); ax.legend();"""),
        markdown(r"""### 7. Find and verify equilibria

Solve $\mathbf f(\mathbf x^*)=0$ from several guesses. Accept a root only when the solver succeeds and $\|\mathbf f(\mathbf x^*)\|_\infty$ is small; deduplicate repeated roots."""),
        code("""guesses = [[v, w] for v in np.linspace(-2.5, 2.5, 9)
                    for w in np.linspace(-1, 2.2, 7)]
equilibria = find_equilibria(fhn_explicit, guesses, pars)
for eq in equilibria:
    print('state=', eq.state, 'residual=', eq.residual_norm,
          'eigenvalues=', eq.eigenvalues, 'class=', eq.classification)"""),
        markdown("""### 8. Complete the phase portrait

Filled circle = stable; open circle = unstable; X = saddle; diamond = non-hyperbolic. Marker position reports state, while marker shape reports local eigenvalue evidence."""),
        code("""fig, ax = plt.subplots()
phase_portrait(fhn_explicit, pars, (-2.5, 2.5), (-1, 2.2), ax=ax)
plot_trajectories(fhn_explicit, pars, initial_states, (0, 120), ax=ax)
plot_equilibria(equilibria, ax=ax)
ax.set(xlabel='v', ylabel='w'); ax.legend();"""),
    ]
    toggle_intro = markdown(r"""## Part C — workshop exercise: genetic toggle switch

Gene $u$ produces protein $u$, which represses gene $v$; protein $v$ represses gene $u$. In dimensionless time,

$$\dot u=\frac{\alpha_1}{1+v^\beta}-u,\qquad
\dot v=\frac{\alpha_2}{1+u^\gamma}-v.$$

Use $\alpha_1=\alpha_2=5$ and $\beta=\gamma=4$. Complete the missing code rather than calling the supplied `toggle_switch` model. Preserve the state order $\mathbf{x}=(u,v)$ and validate each numerical conclusion.""")

    student_toggle = [
        toggle_intro,
        markdown("""### C1. Encode the model

Fill both rate expressions. The production of `u` must depend on its repressor `v`, and the production of `v` must depend on `u`."""),
        code("""toggle_pars: ToggleParameters = {
    'alpha_1': 5.0, 'alpha_2': 5.0, 'beta': 4.0, 'gamma': 4.0}

def toggle_student(t: float, state: FloatArray,
                   p: ToggleParameters) -> FloatArray:
    u, v = state
    # TODO: translate each balance equation.
    u_dot = ...
    v_dot = ...
    return np.array([u_dot, v_dot], dtype=float)"""),
        markdown("""### C2. Build the phase-space grid and vector field

Create the Cartesian product on $[0,5.5]^2$, evaluate `toggle_student` at every state, reshape the two rates, and normalise the arrows."""),
        code("""# TODO: replace each ellipsis.
u_values = ...
v_values = ...
U, V = ...
toggle_states = ...
toggle_rates = ...
dU = ...
dV = ...
toggle_speed = ...
toggle_scale = ...

fig, ax = plt.subplots()
# TODO: add the quiver plot.
ax.set(xlabel='u', ylabel='v', xlim=(0, 5.5), ylim=(0, 5.5));"""),
        markdown("""### C3. Derive and plot the two nullclines

Set each rate to zero and rearrange it into a curve. Plot both curves on the vector field; their intersections are equilibrium candidates."""),
        code("""curve = np.linspace(0.0, 5.5, 500)
# TODO: calculate the coordinates of both nullclines.
u_on_u_nullcline = ...
v_on_v_nullcline = ...

# TODO: plot both nullclines on the existing axes and add a legend."""),
        markdown("""### C4. Compare matched initial conditions

Keep the equations, parameters, solver, and time interval fixed. Compare `(0.1, 0)`, `(0, 0.1)`, and the perfectly symmetric `(0, 0)` case. Plot both time series and add the corresponding paths to the phase portrait."""),
        code("""toggle_times = np.linspace(0.0, 20.0, 1000)
initial_conditions = [(0.1, 0.0), (0.0, 0.1), (0.0, 0.0)]

# TODO: simulate every initial condition.
toggle_solutions = ...

# TODO: make three time-series panels with labelled u and v curves.
# TODO: add each trajectory to the phase portrait."""),
        markdown(r"""### C5. Find, verify, and classify every equilibrium

Search from multiple guesses in the declared region. Report each state, residual $\|\mathbf f(\mathbf x^*)\|_\infty$, eigenvalues, and classification. Then add the agreed markers to the portrait."""),
        code("""# TODO: create a two-dimensional collection of starting guesses.
toggle_guesses = ...
# TODO: call find_equilibria with your model.
toggle_eq = ...

# TODO: print the state, residual, eigenvalues, and classification.
# TODO: add equilibrium markers to the phase portrait."""),
        markdown("""### C6. Interpret the result

Answer in words:

1. What evidence supports bistability at these fixed parameter values?
2. Why can the exactly symmetric deterministic trajectory approach the middle equilibrium?
3. Does this fixed-parameter experiment demonstrate hysteresis? What additional experiment would be required?"""),
    ]

    instructor_toggle = [
        toggle_intro,
        markdown("### C1. Encode the model — solution"),
        code("""toggle_pars: ToggleParameters = {
    'alpha_1': 5.0, 'alpha_2': 5.0, 'beta': 4.0, 'gamma': 4.0}

def toggle_student(t: float, state: FloatArray,
                   p: ToggleParameters) -> FloatArray:
    u, v = state
    u_dot = p['alpha_1']/(1.0 + v**p['beta']) - u
    v_dot = p['alpha_2']/(1.0 + u**p['gamma']) - v
    return np.array([u_dot, v_dot], dtype=float)

np.testing.assert_allclose(toggle_student(0.0, np.array([1.0, 2.0]), toggle_pars),
                           toggle_switch(0.0, np.array([1.0, 2.0]), toggle_pars))"""),
        markdown("### C2. Build the phase-space grid and vector field — solution"),
        code("""u_values = np.linspace(0.0, 5.5, 25)
v_values = np.linspace(0.0, 5.5, 25)
U, V = np.meshgrid(u_values, v_values)
toggle_states = np.column_stack([U.ravel(), V.ravel()])
toggle_rates = np.array([toggle_student(0.0, state, toggle_pars)
                         for state in toggle_states])
dU = toggle_rates[:, 0].reshape(U.shape)
dV = toggle_rates[:, 1].reshape(V.shape)
toggle_speed = np.hypot(dU, dV)
toggle_scale = np.where(toggle_speed > 0, toggle_speed, 1.0)

fig, toggle_ax = plt.subplots(figsize=(6, 5))
toggle_ax.quiver(U, V, dU/toggle_scale, dV/toggle_scale, alpha=0.55)
toggle_ax.set(xlabel='u', ylabel='v', xlim=(0, 5.5), ylim=(0, 5.5));"""),
        markdown("### C3. Derive and plot the two nullclines — solution"),
        code("""curve = np.linspace(0.0, 5.5, 500)
u_on_u_nullcline = toggle_pars['alpha_1']/(1.0 + curve**toggle_pars['beta'])
v_on_v_nullcline = toggle_pars['alpha_2']/(1.0 + curve**toggle_pars['gamma'])

toggle_ax.plot(u_on_u_nullcline, curve, color='tab:purple', label=r'$du/dt=0$')
toggle_ax.plot(curve, v_on_v_nullcline, color='tab:green', label=r'$dv/dt=0$')
toggle_ax.legend();
fig"""),
        markdown("### C4. Compare matched initial conditions — solution"),
        code("""toggle_times = np.linspace(0.0, 20.0, 1000)
initial_conditions = [(0.1, 0.0), (0.0, 0.1), (0.0, 0.0)]
toggle_solutions = [simulate(toggle_student, initial, (0.0, 20.0), toggle_pars,
                             t_eval=toggle_times)
                    for initial in initial_conditions]

fig_time, axes = plt.subplots(1, 3, figsize=(14, 3.5), sharex=True, sharey=True)
for ax, initial, solution in zip(axes, initial_conditions, toggle_solutions):
    ax.plot(solution.t, solution.y[0], label='u')
    ax.plot(solution.t, solution.y[1], '--', label='v')
    ax.set(title=f'x(0)={initial}', xlabel='dimensionless time')
    toggle_ax.plot(solution.y[0], solution.y[1], color='black', lw=1.3)
axes[0].set_ylabel('scaled concentration')
axes[0].legend()
fig_time.tight_layout()
fig"""),
        markdown("### C5. Find, verify, and classify every equilibrium — solution"),
        code("""toggle_guesses = [[u, v] for u in np.linspace(0.0, 5.5, 9)
                         for v in np.linspace(0.0, 5.5, 9)]
toggle_eq = find_equilibria(toggle_student, toggle_guesses, toggle_pars)
for eq in toggle_eq:
    print('state=', np.round(eq.state, 6),
          'residual=', f'{eq.residual_norm:.2e}',
          'eigenvalues=', np.round(eq.eigenvalues, 6),
          'class=', eq.classification)
plot_equilibria(toggle_eq, ax=toggle_ax)
fig"""),
        markdown("""### C6. Interpretation — solution

1. The same equations and fixed parameters have two locally stable equilibria, and asymmetric initial states approach different ones. This is evidence of bistability and distinct basins.
2. With symmetric parameters, the line $u=v$ is invariant. The exactly symmetric trajectory can approach the middle saddle along its stable manifold; noise or asymmetry breaks this special case.
3. No. Hysteresis requires changing an input parameter upward and downward and comparing transition thresholds, or following branches by continuation."""),
    ]
    write_pair(1, "phase-portraits", shared + student_toggle,
               shared + instructor_toggle)


def workshop2() -> None:
    shared = [
        INTRO,
        markdown(r"""## Workshop 2 — stability, cobwebs, and bifurcations

Use the logistic map to connect iteration, fixed-point stability, cobweb plots, and bifurcation diagrams. Then transfer the branch workflow to continuous-time models."""),
        code(SETUP),
        markdown(r"""### 1. Logistic map

$$x_{n+1}=F(x_n)=rx_n(1-x_n),\qquad F'(x)=r(1-2x).$$

A fixed point satisfies $F(x^*)=x^*$ and is locally stable when $|F'(x^*)|<1$."""),
        code("""def logistic(x: float, r: float) -> float:
    return r*x*(1-x)

def iterate_map(update: Callable[[float, float], float],
                x0: float, steps: int, r: float) -> FloatArray:
    values = np.empty(steps + 1)
    values[0] = x0
    for n in range(steps):
        values[n+1] = update(values[n], r)
    return values

iterate_map(logistic, 0.2, 8, 2.8)"""),
        markdown("""### 2. Construct a cobweb plot

The vertical segment applies the model update. The horizontal segment copies the result onto the next horizontal coordinate via $y=x$."""),
        code("""def cobweb(ax, update, x0, steps, *args):
    domain = np.linspace(0, 1, 500)
    ax.plot(domain, [update(x, *args) for x in domain], label='F(x)')
    ax.plot(domain, domain, '--', label='y=x')
    x = x0
    for _ in range(steps):
        x_next = update(x, *args)
        ax.plot([x, x], [x, x_next], color='tab:orange', lw=0.8)
        ax.plot([x, x_next], [x_next, x_next], color='tab:orange', lw=0.8)
        x = x_next
    ax.set(xlabel='$x_n$', ylabel='$x_{n+1}$', xlim=(0, 1), ylim=(0, 1))

fig, axes = plt.subplots(1, 3, figsize=(12, 3.5), sharex=True, sharey=True)
for ax, r in zip(axes, [2.8, 3.2, 3.8]):
    cobweb(ax, logistic, 0.2, 45, r); ax.set_title(f'r={r}')
axes[0].legend();"""),
        markdown("""### 3. Build the bifurcation diagram

At each parameter value, discard a stated transient and retain a long-term sample. These are iteration values, not roots or a continuous trajectory."""),
        code("""r_values = np.linspace(2.5, 4.0, 700)
plot_r, plot_x = [], []
for r in r_values:
    x = 0.217
    for _ in range(1000):
        x = logistic(x, r)
    for _ in range(300):
        x = logistic(x, r)
        plot_r.append(r); plot_x.append(x)
fig, ax = plt.subplots()
ax.scatter(plot_r, plot_x, s=0.1)
ax.set(xlabel='r', ylabel='retained long-term $x_n$');"""),
        markdown(r"""### 4. Continuous-time branches

For $\dot x=f(x;\mu)$, an equilibrium branch satisfies $f(x^*;\mu)=0$. Reuse the previous root as the next starting guess, calculate the local eigenvalue, and leave gaps at failures."""),
        code("""def normal_form(t: float, state: FloatArray,
                p: Parameters) -> FloatArray:
    x, = state
    return np.array([p['mu']*x - x**3])

mu_values = np.linspace(-1, 1.2, 240)
branches = []
for initial_guess in [-1.2, 0.0, 1.2]:
    states, stable, residuals = [], [], []
    guess = np.array([initial_guess])
    for mu in mu_values:
        p = {'mu': mu}
        result = root(lambda x: normal_form(0, x, p), guess)
        error = np.linalg.norm(normal_form(0, result.x, p), ord=np.inf)
        if not result.success or error > 1e-8:
            states.append(np.nan); stable.append(False); residuals.append(np.nan); continue
        guess = result.x
        eigenvalue = mu - 3*guess[0]**2
        states.append(guess[0]); stable.append(eigenvalue < 0); residuals.append(error)
    branches.append((np.array(states), np.array(stable), np.array(residuals)))"""),
        markdown("""### 5. Plot stable and unstable solutions with consistent semantics"""),
        code("""fig, ax = plt.subplots()
for states, stable, residuals in branches:
    ax.plot(mu_values, np.ma.masked_where(~stable, states), '-', color='tab:green')
    ax.plot(mu_values, np.ma.masked_where(stable, states), '--', color='tab:orange')
ax.set(xlabel='$\\mu$', ylabel='equilibrium $x^*$');"""),
        markdown("""### 6. Compare simulation and branch evidence

A simulation requires one initial state and reveals the attracting trajectory it reaches. A branch calculation represents stationary roots, including unstable roots when the numerical search finds them. Do not interpret the parameter axis as time."""),
        markdown("""### 7. Workshop exercise

Reproduce the logistic-map cobwebs and bifurcation diagram. Vary the transient length and parameter spacing. Then apply equilibrium stepping to a continuous-time model and report roots, residuals, eigenvalues, stability, and failed points."""),
        code("""# TODO: choose a continuous-time model and one meaningful parameter.
# TODO: keep all non-varied conditions fixed and document them.
"""),
    ]
    instructor = shared + [
        markdown("""## Instructor extension — pseudo-arclength

Use `continue_equilibria` when natural parameter stepping cannot turn around a fold. Compare coarse and fine arclength steps and inspect corrector residuals before labelling candidate events."""),
        code("""def saddle_node(t, state, p):
    return np.array([p['mu'] - state[0]**2])

branch = continue_equilibria(saddle_node, [1.0], 'mu', {'mu': 1.0},
    initial_parameter_step=-0.02, arclength_step=0.03,
    parameter_bounds=(-0.2, 1.2), max_points=160)
fig, ax = plt.subplots(); equilibrium_branch(branch, ax=ax); ax.legend();"""),
    ]
    write_pair(2, "bifurcations", shared, instructor)


def workshop3() -> None:
    shared = [
        INTRO,
        markdown(r"""## Workshop 3 — SIR and SEIR models

This notebook uses synthetic data and illustrative parameters. It teaches transferable Coursework 1 methods without calculating the assessed dataset results."""),
        code(SETUP),
        markdown(r"""### 1. SIR balances

$$\dot S=-\beta SI,\qquad \dot I=\beta SI-\gamma I,\qquad \dot R=\gamma I.$$

Incidence $\beta SI$ is a matched loss from $S$ and gain to $I$; recovery $\gamma I$ is a matched loss from $I$ and gain to $R$."""),
        code("""pars = {'beta': 0.32, 'gamma': 0.10}
initial = [0.999, 0.001, 0.0]
times = np.linspace(0, 180, 1200)
solution = simulate(sir, initial, (0, 180), pars, t_eval=times)
for series, label in zip(solution.y, ['S', 'I', 'R']):
    plt.plot(solution.t, series, label=label)
plt.xlabel('time (days)'); plt.ylabel('population fraction'); plt.legend();"""),
        markdown(r"""### 2. Verify conservation and calculate epidemic summaries

For the closed model, $S+I+R$ should remain equal to its initial value. Prevalence is $I(t)$; incidence is the new-infection flow $\beta S(t)I(t)$."""),
        code("""total = solution.y.sum(axis=0)
print('maximum conservation error:', np.max(np.abs(total-total[0])))
incidence = pars['beta']*solution.y[0]*solution.y[1]
peak = np.argmax(solution.y[1])
print('peak time, prevalence:', solution.t[peak], solution.y[1, peak])
fig, ax = plt.subplots(); ax.plot(solution.t, incidence)
ax.set(xlabel='time (days)', ylabel='incidence per day');"""),
        markdown(r"""### 3. Threshold and early growth

For a nearly susceptible population, $R_0=\beta/\gamma$ and $\dot I\approx(\beta S_0-\gamma)I$. The dimensionless threshold and inverse-time growth rate are related but not interchangeable."""),
        code("""R0 = pars['beta']/pars['gamma']
growth_rate = pars['beta']*initial[0]-pars['gamma']
print('R0=', R0, 'early growth rate=', growth_rate, 'per day')
early = solution.t <= 20
fig, ax = plt.subplots(); ax.semilogy(solution.t[early], solution.y[1, early])
ax.set(xlabel='time (days)', ylabel='infectious fraction (log scale)');"""),
        markdown("""### 4. Sweep one parameter under matched conditions"""),
        code("""fig, ax = plt.subplots()
for beta in [0.16, 0.24, 0.32]:
    trial = {'beta': beta, 'gamma': 0.10}
    sol = simulate(sir, initial, (0, 180), trial, t_eval=times)
    ax.plot(times, sol.y[1], label=rf'$\\beta={beta}$, $R_0={beta/0.1:.1f}$')
ax.set(xlabel='time (days)', ylabel='infectious fraction'); ax.legend();"""),
        markdown(r"""### 5. Add an exposed compartment

$$\dot S=-\beta SI,\quad \dot E=\beta SI-\sigma E,\quad
\dot I=\sigma E-\gamma I,\quad \dot R=\gamma I.$$

The mean latent duration is $1/\sigma$."""),
        code("""seir_pars = {'beta': 0.32, 'sigma': 1/4, 'gamma': 0.10}
seir_initial = [0.999, 0.0, 0.001, 0.0]
seir_solution = simulate(seir, seir_initial, (0, 180), seir_pars, t_eval=times)
fig, ax = plt.subplots()
ax.plot(times, solution.y[1], label='SIR infectious')
ax.plot(times, seir_solution.y[2], '--', label='SEIR infectious')
ax.set(xlabel='time (days)', ylabel='infectious fraction'); ax.legend();
print('SEIR conservation error=',
      np.max(np.abs(seir_solution.y.sum(axis=0)-sum(seir_initial))))"""),
        markdown(r"""### 6. Generate non-assessed synthetic incidence

The observation model is $y_k=\rho\beta S(t_k)I(t_k)+\epsilon_k$. We fit incidence to incidence, rather than fitting the infectious compartment to a different evidence type."""),
        code("""rng = np.random.default_rng(9)
observation_times = np.arange(0, 91, 5)
truth_pars = {'beta': 0.27, 'gamma': 0.11}
truth = simulate(sir, initial, (0, 90), truth_pars, t_eval=observation_times)
observed = truth_pars['beta']*truth.y[0]*truth.y[1]
observed = np.clip(observed + rng.normal(0, 0.0015, observed.size), 0, None)
plt.scatter(observation_times, observed)
plt.xlabel('time (days)'); plt.ylabel('synthetic incidence');"""),
        markdown("""### 7. Fit the observation model with repeated simulation"""),
        code("""def fit_residuals(theta: FloatArray) -> FloatArray:
    beta, gamma = theta
    p = {'beta': beta, 'gamma': gamma}
    trial = simulate(sir, initial, (0, 90), p, t_eval=observation_times)
    prediction = beta*trial.y[0]*trial.y[1]
    return prediction-observed

fits = [least_squares(fit_residuals, start, bounds=([0, 0], [2, 2]))
        for start in ([0.2, 0.08], [0.4, 0.2], [0.8, 0.5])]
for fit in fits:
    print(fit.x, np.sum(fit.fun**2), fit.success)"""),
        markdown("""### 8. Inspect fitted values and residual structure"""),
        code("""best = min(fits, key=lambda item: np.sum(item.fun**2))
beta_hat, gamma_hat = best.x
fitted = simulate(sir, initial, (0, 90), {'beta': beta_hat, 'gamma': gamma_hat},
                  t_eval=observation_times)
prediction = beta_hat*fitted.y[0]*fitted.y[1]
fig, axes = plt.subplots(1, 2, figsize=(11, 4))
axes[0].scatter(observation_times, observed, label='observed')
axes[0].plot(observation_times, prediction, label='fitted'); axes[0].legend()
axes[1].axhline(0, color='black'); axes[1].scatter(observation_times, observed-prediction)
axes[0].set(xlabel='time', ylabel='incidence'); axes[1].set(xlabel='time', ylabel='residual');"""),
        markdown("""### 9. Workshop exercise

Repeat the SIR-to-SEIR comparison at a second latent duration, holding all other conditions fixed. Explain how the timing changes. Then perturb the synthetic observations and examine whether fitted parameters and predictions remain stable."""),
    ]
    instructor = shared + [markdown("""## Instructor note

Do not load the assessed `data.csv`. Require students to define the observed quantity, units, bounds, starting points, residual checks, and uncertainty before interpreting fitted epidemiological parameters.""")]
    write_pair(3, "epidemic-models", shared, instructor)


def workshop4() -> None:
    shared = [
        INTRO,
        markdown(r"""## Workshop 4 — chaos and signal analysis

Use Lyapunov exponents for sensitive dependence, three-dimensional phase space for Lorenz dynamics, and peak/FFT analysis for a reduced repressilator. Apply only diagnostics that match the model's behaviour."""),
        code(SETUP),
        markdown(r"""### 1. Logistic-map sensitivity and Lyapunov exponent

$$x_{n+1}=rx_n(1-x_n),\qquad
\lambda\approx\frac1N\sum_n\log|r(1-2x_n)|.$$"""),
        code("""def logistic(x: float, r: float) -> float:
    return r*x*(1-x)

def lyapunov(r: float, x0: float = 0.217,
             burn: int = 1000, keep: int = 400) -> float:
    x = x0
    for _ in range(burn):
        x = logistic(x, r)
    logs = []
    for _ in range(keep):
        x = logistic(x, r)
        logs.append(np.log(max(abs(r*(1-2*x)), 1e-14)))
    return np.mean(logs)

r_values = np.linspace(2.5, 4.0, 700)
lambdas = np.array([lyapunov(r) for r in r_values])
plt.plot(r_values, lambdas); plt.axhline(0, color='black', ls='--')
plt.xlabel('r'); plt.ylabel('Lyapunov exponent');"""),
        markdown("""### 2. Nearby initial states are a visual check, not the exponent itself"""),
        code("""fig, ax = plt.subplots()
for initial in [0.2, 0.200001]:
    values = [initial]
    for _ in range(89): values.append(logistic(values[-1], 3.9))
    ax.plot(values, label=f'x0={initial}')
ax.set(xlabel='iteration', ylabel='$x_n$'); ax.legend();"""),
        markdown(r"""### 3. Lorenz equations

$$\dot x=\sigma(y-x),\qquad \dot y=x(\rho-z)-y,\qquad \dot z=xy-\beta z.$$"""),
        code("""lorenz_pars = {'sigma': 10., 'rho': 28., 'beta': 8/3}
times = np.linspace(0, 45, 9000)
lorenz_solution = simulate(lorenz, [1, 1, 1], (0, 45), lorenz_pars,
                           t_eval=times, method='DOP853', rtol=1e-9, atol=1e-11)
fig = plt.figure(figsize=(8, 6)); ax = fig.add_subplot(111, projection='3d')
ax.plot(*lorenz_solution.y, lw=0.5)
ax.set(xlabel='x', ylabel='y', zlabel='z');"""),
        markdown("""### 4. Compare nearby Lorenz trajectories"""),
        code("""nearby = simulate(lorenz, [1.000001, 1, 1], (0, 45), lorenz_pars,
                  t_eval=times, method='DOP853', rtol=1e-9, atol=1e-11)
distance = np.linalg.norm(lorenz_solution.y-nearby.y, axis=0)
plt.semilogy(times, np.maximum(distance, 1e-14))
plt.xlabel('time'); plt.ylabel('trajectory distance');"""),
        markdown(r"""### 5. Reduced repressilator

$$\dot p_1=\frac{\alpha}{1+p_3^n}-p_1,\quad
\dot p_2=\frac{\alpha}{1+p_1^n}-p_2,\quad
\dot p_3=\frac{\alpha}{1+p_2^n}-p_3.$$"""),
        code("""rep_pars = {'alpha': 10., 'hill': 3., 'basal': 0.}
rep_times = np.linspace(0, 180, 3601)  # uniform sampling
rep = simulate(repressilator, [0.2, 1.3, 2.1], (0, 180), rep_pars,
               t_eval=rep_times)
for series, label in zip(rep.y, ['p1', 'p2', 'p3']):
    plt.plot(rep_times, series, label=label)
plt.xlabel('dimensionless time'); plt.ylabel('scaled protein'); plt.legend();"""),
        markdown("""### 6. Discard the transient and detect peaks

Peak spacing estimates period in the time domain. Report the retained interval, prominence, minimum distance, number of peaks, and variation between periods."""),
        code("""keep = rep_times >= 60
time_kept = rep_times[keep]
signal = rep.y[0, keep]
peaks, properties = find_peaks(signal, prominence=0.5, distance=80)
periods = np.diff(time_kept[peaks])
f_peak = 1/np.mean(periods)
print('peaks=', len(peaks), 'period mean/std=', np.mean(periods), np.std(periods),
      'frequency=', f_peak)
plt.plot(time_kept, signal); plt.scatter(time_kept[peaks], signal[peaks]);"""),
        markdown("""### 7. Calculate the one-sided Fourier spectrum

The FFT requires uniform sampling. Remove the mean, exclude the zero-frequency component when locating an oscillatory maximum, and retain frequency units."""),
        code("""dt = time_kept[1]-time_kept[0]
centred = signal-np.mean(signal)
frequency = np.fft.rfftfreq(centred.size, d=dt)
power = np.abs(np.fft.rfft(centred))**2
dominant = np.argmax(power[1:])+1
f_fft = frequency[dominant]
print('peak frequency=', f_peak, 'FFT frequency=', f_fft,
      'Nyquist=', 1/(2*dt))
plt.plot(frequency, power/power.max()); plt.axvline(f_fft, color='tab:orange', ls='--')
plt.xlim(0, 0.5); plt.xlabel('frequency'); plt.ylabel('normalised power');"""),
        markdown("""### 8. Workshop exercise

Test Lyapunov convergence with longer burn-in and retained samples. Replot Lorenz from another viewpoint. For the repressilator, vary the retained interval and peak settings, then compare peak-derived and FFT-derived frequencies. State which diagnostics would be scientifically appropriate for your assigned Coursework 2 model."""),
    ]
    instructor = shared + [markdown("""## Instructor prompts

- Irregularity alone is not evidence of chaos.
- A positive map Lyapunov exponent must be calculated after a justified transient.
- FFT analysis needs uniform sampling and an explicit frequency unit.
- If an assigned model is not oscillatory or chaotic, students should use the equilibrium, phase-plane, and bifurcation evidence required by the coursework rather than force these diagnostics.""")]
    write_pair(4, "chaos-signals", shared, instructor)


def main() -> None:
    workshop1()
    workshop2()
    workshop3()
    workshop4()


if __name__ == "__main__":
    main()
