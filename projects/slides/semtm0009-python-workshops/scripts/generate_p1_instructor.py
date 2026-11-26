"""Generate the canonical P1 reduced-neuron instructor notebook.

The existing ``practical1-continuation-neurons.ipynb`` is intentionally left
untouched as identifiable legacy FHN material.
"""

from __future__ import annotations

from pathlib import Path

import nbformat
from nbformat.notebooknode import NotebookNode


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "notebooks" / "instructor" / "p1-reduced-neuron-foundation.ipynb"


def markdown(cell_id: str, source: str, *tags: str) -> NotebookNode:
    cell = nbformat.v4.new_markdown_cell(source)
    cell["id"] = cell_id
    cell["metadata"]["tags"] = list(tags)
    return cell


def code(cell_id: str, source: str, *tags: str) -> NotebookNode:
    cell = nbformat.v4.new_code_cell(source)
    cell["id"] = cell_id
    cell["metadata"]["tags"] = list(tags)
    return cell


def build_notebook() -> NotebookNode:
    cells = [
        markdown(
            "p1-title",
            """# P1 Numerical Foundation — $I_{Na,p}+I_K$ reduced neuron

**Instructor notebook.** State ordering is $[V,n]$: membrane potential $V$ in mV is
`state[0]`; dimensionless potassium activation $n$ is `state[1]`. The returned array
`[dV_dt, dn_dt]` is the local vector field. Lecture 3 slides 19–24 supply the model,
interpretation, and nullclines; the executable constants are the named **Izhikevich
practical parameter set** documented in `sources/documents/README.md`.
The lecture writes a voltage-dependent recovery time tau_n(V); this practical
uses the constant approximation tau_n = 1 ms.

Timing: 90–120 min. Prediction stops precede the phase portrait, stability, fold, and
transfer results. Expected answers and common errors are included for instructors.
""",
            "instructor-only",
        ),
        markdown(
            "p1-1-heading",
            """## P1.1 Model and biological interpretation

**Prediction stop:** Which current initially amplifies depolarisation, and which gate
provides slower recovery? Expected: instantaneous persistent sodium amplifies; $n$
opens potassium channels more slowly. Common errors: swapping `[V,n]`, reversing
driving-force signs, or treating $n$ as mV. Optional extension: vary $k_n$.""",
        ),
        markdown(
            "p1-colab-setup",
            """### Quick start in Google Colab

The teaching package is hosted at
[`DRAGGON-Lab/pySEMTM0009`](https://github.com/DRAGGON-Lab/pySEMTM0009).
For the reviewed teaching API, Colab accepts:

```python
!pip install -q "git+https://github.com/DRAGGON-Lab/pySEMTM0009.git@4e8ae8d47ad1e2b2b578b4ce6617ea5e604a4aee"
```

The executable setup cell uses that full reviewed commit. The notebook
imports its helpers from `semtm0009`; its local path fallback is only for executing
inside a source checkout.""",
            "colab-setup",
        ),
        code(
            "p1-colab-install",
            """# Install only on Google Colab. Local validation supplies a reviewed package
# checkout or uses the workshop source fallback without changing environments.
import subprocess
import sys

PACKAGE_GIT_URL = "https://github.com/DRAGGON-Lab/pySEMTM0009.git"
PACKAGE_GIT_REF = "4e8ae8d47ad1e2b2b578b4ce6617ea5e604a4aee"
PACKAGE_SPEC = f"git+{PACKAGE_GIT_URL}@{PACKAGE_GIT_REF}"

try:
    import google.colab  # type: ignore[import-not-found]  # noqa: F401
    IN_COLAB = True
except ImportError:
    IN_COLAB = False

if IN_COLAB:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", PACKAGE_SPEC])
    print(f"Installed pySEMTM0009 from {PACKAGE_GIT_REF}")
else:
    print("Local execution: package installation skipped.")""",
            "colab-setup",
        ),
        markdown(
            "p1-rendering-heading",
            """### Figure output configuration

Choose `"inline"` to display figures only in the notebook, `"files"` to export
PDF/PNG pairs only to a separate folder, or `"both"` to do both. The default is
`"both"` so a complete execution checks the student-facing inline views and the
slide-ready files together. Change the output directory if you want the exported
assets somewhere else.""",
        ),
        code(
            "p1-rendering-config",
            """from pathlib import Path
import sys

ROOT = Path.cwd()
try:
    import semtm0009 as semtm0009_package
except ModuleNotFoundError:  # Local workshop checkout; Colab uses the installed package.
    sys.path.insert(0, str(ROOT / "python"))
    import semtm0009 as semtm0009_package
from semtm0009 import configure_figure_output

# Valid choices: "inline", "files", or "both".
FIGURE_OUTPUT_MODE = "both"
FIGURE_OUTPUT_DIRECTORY = ROOT / "figures" / "generated"
render_figure = configure_figure_output(
    FIGURE_OUTPUT_MODE,
    FIGURE_OUTPUT_DIRECTORY,
)""",
            "figure-configuration",
        ),
        markdown(
            "p1-1-equations",
            r"""### From the mathematical model to a vector-field function

The instantaneous activation gates are

\[
\begin{aligned}
m_\infty(V)=\frac{1}{1+\exp[(V_m-V)/k_m]},\qquad
n_\infty(V)=\frac{1}{1+\exp[(V_n-V)/k_n]}.
\end{aligned}
\]

The reduced neuron is the two-dimensional ODE

\[
\begin{aligned}
C\frac{dV}{dt}
  &= I-g_L(V-E_L)
     -g_{\mathrm{Na}}m_\infty(V)(V-E_{\mathrm{Na}})
     -g_K n(V-E_K),\\
\frac{dn}{dt}
  &= \frac{n_\infty(V)-n}{\tau_n}.
\end{aligned}
\]

We translate the mathematical state into a plain NumPy vector,

\[
\begin{aligned}
\texttt{state}=[V,n],\qquad
\texttt{reduced\_neuron}(t,\texttt{state},\texttt{params})
=\left[\frac{dV}{dt},\frac{dn}{dt}\right].
\end{aligned}
\]

Thus one call evaluates the arrow of the vector field at one state. An ODE
solver obtains behaviour over time by repeatedly evaluating this same function
while advancing the state. Lecture 3 writes $\tau_n(V)$; the practical fixes
$\tau_n=1\,\mathrm{ms}$ in the implemented equations.""",
            "slide-math-p1-model",
        ),
        code(
            "p1-1-model",
            """import time
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, root
from scipy.signal import find_peaks

from semtm0009 import continue_equilibrium, d_green, d_orange, d_purple, d_red

PACKAGE_ORIGIN = Path(semtm0009_package.__file__).resolve()
PACKAGE_VERSION = semtm0009_package.__version__
print(f"Using semtm0009 {PACKAGE_VERSION} from {PACKAGE_ORIGIN}")

PARAMS = dict(C=1.0, g_L=8.0, g_Na=20.0, g_K=10.0,
              E_L=-80.0, E_Na=60.0, E_K=-90.0,
              V_m=-20.0, k_m=15.0, V_n=-25.0, k_n=5.0,
              tau_n=1.0, I=0.0)
started = time.perf_counter()

def gate_inf(V, half, slope):
    return 1.0 / (1.0 + np.exp(np.clip((half - np.asarray(V))/slope, -700, 700)))

def reduced_neuron(t, state, params):
    # Explicit mapping: V <-> state[0], n <-> state[1].
    V, n = np.asarray(state, dtype=float)
    m_inf = gate_inf(V, params["V_m"], params["k_m"])
    n_inf = gate_inf(V, params["V_n"], params["k_n"])
    dV_dt = (params["I"] - params["g_L"]*(V-params["E_L"])
             - params["g_Na"]*m_inf*(V-params["E_Na"])
             - params["g_K"]*n*(V-params["E_K"])) / params["C"]
    dn_dt = (n_inf - n) / params["tau_n"]
    return np.array([dV_dt, dn_dt])  # local vector field [dV/dt, dn/dt]""",
            "slide-code-p1-model",
        ),
        code(
            "p1-1-numerical-example",
            """example_state = np.array([-65.0, 0.01])
example_rate = reduced_neuron(0.0, example_state, PARAMS)

print("Input state [V, n]:", example_state)
print("Output vector [dV/dt, dn/dt]:", example_rate)
print(f"At V={example_state[0]:g} mV and n={example_state[1]:g}:")
print(f"  dV/dt = {example_rate[0]:.6f} mV/ms")
print(f"  dn/dt = {example_rate[1]:.6f} ms^-1")""",
            "slide-code-p1-model-example",
        ),
        markdown(
            "p1-2-heading",
            """## P1.2 Numerical simulation

Matched simulations at $I=0,4,5$.

The numerical solver now calls the vector-field function repeatedly to construct
$V(t)$ and $n(t)$ from the initial state. The resulting time series are the first
direct visualisation of the model's behaviour.

These use the same initial condition, duration, sampling, and solver tolerances.
Expected: stable rest at 0 and 4; sustained spiking at 5. Common error: comparing
different transient windows. Optional extension: estimate frequency versus current.""",
        ),
        code(
            "p1-2-simulations",
            """def simulate_visible(model, initial_state, t_span, params, t_eval):
    result = solve_ivp(lambda t, y: model(t, y, params), t_span,
                       np.asarray(initial_state, float), t_eval=t_eval,
                       method="LSODA", rtol=1e-8, atol=1e-10)
    if not result.success:
        raise RuntimeError(result.message)
    return result

times = np.linspace(0.0, 500.0, 10001)
simulations = {I: simulate_visible(reduced_neuron, [-70.0, 0.0], (0, 500),
                                   {**PARAMS, "I": I}, times)
               for I in (0.0, 4.0, 5.0)}
fig, axes = plt.subplots(3, 1, figsize=(8.0, 6.6), sharex=True)
for axis, (I, solution) in zip(axes, simulations.items()):
    axis.plot(solution.t, solution.y[0], color=d_purple, lw=1.35,
              label=fr"$I={I:g}$ $\\mu$A cm$^{{-2}}$")
    axis.set_ylabel("V (mV)"); axis.legend(frameon=False, loc="upper right")
axes[-1].set_xlabel("time (ms)")
fig.suptitle("Reduced neuron: matched current protocol")
fig.tight_layout()
render_figure(fig, "p1-reduced-neuron-timeseries")

keep = times >= 250
peaks, _ = find_peaks(simulations[5.0].y[0, keep], prominence=20, distance=100)
periods = np.diff(times[keep][peaks])
print("I=5 amplitude (mV):", np.ptp(simulations[5.0].y[0, keep]))
print("I=5 mean period (ms):", periods.mean())""",
            "slide-figure-p1-timeseries",
        ),
        markdown(
            "p1-3-heading",
            """## P1.3 Phase portrait

Construct grids, vector fields, and trajectories.

**Prediction stop:** Before plotting, sketch the direction below and above each
nullcline. Expected: crossing the $V$ nullcline reverses horizontal flow; crossing
the $n$ nullcline reverses vertical flow. Common error: normalising arrows without
guarding zero magnitude.""",
        ),
        code(
            "p1-3-phase",
            """def state_grid_visible(v_bounds, n_bounds, nv=25, nn=21):
    V = np.linspace(*v_bounds, nv); n = np.linspace(*n_bounds, nn)
    return np.meshgrid(V, n)

def vector_field_visible(model, params, VV, NN):
    dV = np.empty_like(VV); dn = np.empty_like(NN)
    for index in np.ndindex(VV.shape):
        dV[index], dn[index] = model(0.0, [VV[index], NN[index]], params)
    return dV, dn

fig, axes = plt.subplots(1, 3, figsize=(11.2, 3.6), sharex=True, sharey=True,
                         layout="constrained")
VV, NN = state_grid_visible((-85, 25), (0, 0.8))
for axis, I in zip(axes, (0.0, 4.0, 5.0)):
    params = {**PARAMS, "I": I}; dV, dn = vector_field_visible(reduced_neuron, params, VV, NN)
    # Normalize in displayed coordinates. mV/ms and 1/ms cannot be combined
    # into an unqualified physical speed or used for a speed colour scale.
    dv_display = dV / 110.0
    dn_display = dn / 0.8
    direction_norm = np.maximum(np.hypot(dv_display, dn_display), 1e-12)
    arrow_v = 0.035 * 110.0 * dv_display / direction_norm
    arrow_n = 0.035 * 0.8 * dn_display / direction_norm
    axis.quiver(VV, NN, arrow_v, arrow_n, color=d_purple, alpha=.62,
                angles="xy", scale_units="xy", scale=1)
    trajectory = simulations[I]
    axis.plot(trajectory.y[0], trajectory.y[1], color=d_orange, lw=1.5, label="trajectory")
    axis.set_title(fr"$I={I:g}$ $\\mu$A cm$^{{-2}}$"); axis.set_xlabel("V (mV)")
axes[0].set_ylabel("n (dimensionless)"); axes[-1].legend(frameon=False)
fig.suptitle("Vector fields and matched trajectories")
render_figure(fig, "p1-reduced-neuron-phase-portraits")""",
            "slide-code-p1-vector-field",
            "slide-figure-p1-phase",
        ),
        markdown(
            "p1-4-heading",
            """## P1.4 Nullclines and equilibria

Analytical nullclines are shown first: $n=n_\\infty(V)$ and the rearranged
$\\dot V=0$ expression. Contour extraction then checks the same zero sets
numerically. This cell explicitly evaluates and plots the vector field again on
the P1.3 grid, then adds trajectories, both nullcline representations, and
equilibria to the same axes. Expected resting state at $I=0$: approximately
$(-65.953\\,\\mathrm{mV},2.77\\times10^{-4})$.""",
        ),
        code(
            "p1-4-nullclines",
            """def n_nullcline(V, params):
    return gate_inf(V, params["V_n"], params["k_n"])

def v_nullcline(V, params):
    m = gate_inf(V, params["V_m"], params["k_m"])
    numerator = (params["I"] - params["g_L"]*(V-params["E_L"])
                 - params["g_Na"]*m*(V-params["E_Na"]))
    return numerator / (params["g_K"]*(V-params["E_K"]))

def find_equilibria_visible(model, params, guesses):
    found = []
    for guess in guesses:
        answer = root(lambda state: model(0.0, state, params), guess)
        residual = np.linalg.norm(answer.fun, ord=np.inf)
        if answer.success and residual < 1e-8 and not any(np.linalg.norm(answer.x-x) < 1e-5 for x in found):
            found.append(answer.x)
    return sorted(found, key=lambda x: x[0])

Vline = np.linspace(-89.5, 30, 900)
fig, axes = plt.subplots(1, 3, figsize=(11.2, 3.6), sharex=True, sharey=True)
all_equilibria = {}
guesses = [[V, n] for V in np.linspace(-85, 20, 12) for n in np.linspace(0, .8, 6)]
for axis, I in zip(axes, (0.0, 4.0, 5.0)):
    params = {**PARAMS, "I": I}; dV, dn = vector_field_visible(reduced_neuron, params, VV, NN)
    magnitude = np.hypot(dV, dn); scale = np.where(magnitude > 0, magnitude, 1)
    axis.quiver(VV, NN, dV/scale, dn/scale, magnitude,
                cmap="viridis", alpha=.28)
    trajectory = simulations[I]
    axis.plot(trajectory.y[0], trajectory.y[1], color=d_red, lw=1.15,
              alpha=.75, label="trajectory")
    axis.plot(Vline, v_nullcline(Vline, params), color=d_purple, lw=2, label=r"analytic $\\dot V=0$")
    axis.plot(Vline, n_nullcline(Vline, params), color=d_orange, lw=2, label=r"analytic $\\dot n=0$")
    axis.contour(VV, NN, dV, levels=[0], colors=[d_purple], linestyles="--", linewidths=1)
    axis.contour(VV, NN, dn, levels=[0], colors=[d_orange], linestyles="--", linewidths=1)
    equilibria = find_equilibria_visible(reduced_neuron, params, guesses); all_equilibria[I] = equilibria
    for index, state in enumerate(equilibria):
        axis.plot(*state, "o", color=d_green, ms=6,
                  label="equilibrium" if index == 0 else None)
    axis.set(title=fr"$I={I:g}$ $\\mu$A cm$^{{-2}}$", xlabel="V (mV)", ylim=(0, .8))
axes[0].set_ylabel("n (dimensionless)"); axes[-1].legend(frameon=False, fontsize=8)
fig.suptitle("P1.4 vector fields, nullclines, trajectories, and equilibria")
fig.subplots_adjust(left=.07, right=.99, bottom=.18, top=.78, wspace=.04)
render_figure(fig, "p1-reduced-neuron-nullclines-equilibria")
print("I=0 equilibria:", all_equilibria[0.0])""",
            "slide-code-p1-nullclines",
            "slide-figure-p1-nullclines",
        ),
        markdown(
            "p1-5-heading",
            """## P1.5 Local stability

Compare analytical and numerical Jacobians before classifying eigenvalues.

**Prediction stop:** Which equilibrium should lose stability at the knee?
Expected: one eigenvalue approaches zero at the saddle-node. Common errors:
differentiating $m_\\infty$ with the wrong sign or judging stability from trace alone.""",
        ),
        code(
            "p1-5-stability",
            """def analytical_jacobian_visible(state, params):
    V, n = state
    m = gate_inf(V, params["V_m"], params["k_m"])
    ni = gate_inf(V, params["V_n"], params["k_n"])
    dm = m*(1-m)/params["k_m"]; dni = ni*(1-ni)/params["k_n"]
    j11 = -(params["g_L"] + params["g_Na"]*(dm*(V-params["E_Na"])+m)
            + params["g_K"]*n) / params["C"]
    j12 = -params["g_K"]*(V-params["E_K"])/params["C"]
    return np.array([[j11, j12], [dni/params["tau_n"], -1/params["tau_n"]]])

def numerical_jacobian_visible(model, state, params, relative_step=1e-6):
    state = np.asarray(state, float); jac = np.empty((state.size, state.size))
    for column in range(state.size):
        h = relative_step*max(1.0, abs(state[column])); delta = np.zeros_like(state); delta[column] = h
        jac[:, column] = (model(0, state+delta, params)-model(0, state-delta, params))/(2*h)
    return jac

records = []
for I, states in all_equilibria.items():
    for state in states:
        params = {**PARAMS, "I": I}; analytic = analytical_jacobian_visible(state, params)
        numeric = numerical_jacobian_visible(reduced_neuron, state, params)
        eig = np.linalg.eigvals(analytic)
        records.append((I, state[0], np.max(eig.real), np.max(np.abs(analytic-numeric))))
        print(f"I={I:g}, state={state}, eigenvalues={eig}, Jacobian max error={np.max(np.abs(analytic-numeric)):.2e}")
fig, axis = plt.subplots(figsize=(7.2, 4.2))
for I in (0.0, 4.0, 5.0):
    subset = [r for r in records if r[0] == I]
    axis.scatter([r[1] for r in subset], [r[2] for r in subset], s=55, label=fr"$I={I:g}$")
axis.axhline(0, color="black", ls=":", lw=1); axis.set(xlabel="equilibrium V (mV)", ylabel="max Re(eigenvalue) (ms$^{-1}$)", title="Local equilibrium stability")
axis.legend(frameon=False); fig.tight_layout()
render_figure(fig, "p1-reduced-neuron-stability")""",
            "slide-code-p1-jacobian",
            "slide-figure-p1-stability",
        ),
        markdown(
            "p1-6-heading",
            """## P1.6 Natural continuation

Report correction failure honestly near the fold.

Natural continuation corrects at fixed $I$. A large jump is failure, even if a root
solver finds a distant equilibrium. Expected: the lower branch reaches the fold near
$I=4.5129$ and the first $0.05$ step beyond it is rejected rather than connected to
the remote depolarised branch.""",
        ),
        code(
            "p1-6-natural",
            """def natural_continuation_visible(model, initial_state, currents, base_params, max_jump=1.0):
    state = np.asarray(initial_state, float); accepted = []; failure = None
    for current in currents:
        params = {**base_params, "I": float(current)}
        corrected = root(lambda value: model(0.0, value, params), state)
        residual = np.linalg.norm(corrected.fun, ord=np.inf)
        jump = np.linalg.norm(corrected.x-state)
        if not corrected.success or residual > 1e-8 or jump > max_jump:
            failure = dict(I=float(current), residual=float(residual), jump=float(jump))
            break
        state = corrected.x; accepted.append((float(current), *state))
    return np.asarray(accepted), failure

natural, natural_failure = natural_continuation_visible(
    reduced_neuron, all_equilibria[0.0][0], np.arange(0, 4.61, .05), PARAMS)
print("last accepted:", natural[-1]); print("reported failure:", natural_failure)
fig, axis = plt.subplots(figsize=(7.2, 4.2))
axis.plot(natural[:,0], natural[:,1], color=d_purple, lw=2, label="accepted natural branch")
axis.scatter([natural_failure["I"]], [natural[-1,1]], marker="x", s=80, color=d_red, label="rejected next step")
axis.set(xlabel=r"applied current $I$ ($\\mu$A cm$^{-2}$)", ylabel="equilibrium V (mV)", title="Natural continuation stops at the fold")
axis.legend(frameon=False); fig.tight_layout()
render_figure(fig, "p1-reduced-neuron-natural-continuation-failure")""",
            "slide-code-p1-natural",
            "slide-figure-p1-natural",
        ),
        markdown(
            "p1-7-heading",
            """### P1.6 extension — pseudo-arclength recovery

The stable façade returns ordinary NumPy-backed branch data. It currently delegates
to the internal teaching implementation; no pyoomph dependency is used. Expected:
the branch turns in $I$, with stable and unstable points on opposite sides of the
fold. Optional extension: compare arclength step sizes.""",
        ),
        code(
            "p1-7-pseudo",
            """pseudo = continue_equilibrium(
    reduced_neuron, all_equilibria[0.0][0], "I", PARAMS,
    initial_parameter_step=.05, arclength_step=.15,
    max_points=100, parameter_bounds=(-1, 6))
valid = pseudo.converged
fig, axis = plt.subplots(figsize=(7.2, 4.4))
for stable, style, label in ((True, "-", "stable"), (False, "--", "unstable")):
    mask = valid & (pseudo.stable == stable)
    axis.plot(np.where(mask, pseudo.parameters, np.nan),
              np.where(mask, pseudo.states[:,0], np.nan), style, lw=2.2, label=label)
axis.plot(natural[:,0], natural[:,1], color=d_orange, lw=1.2, alpha=.8, label="natural")
turn = np.nanargmax(pseudo.parameters[valid]); branch_indices = np.flatnonzero(valid)
axis.scatter([pseudo.parameters[branch_indices[turn]]], [pseudo.states[branch_indices[turn],0]],
             color=d_green, zorder=5, label="fold neighbourhood")
axis.set(xlabel=r"applied current $I$ ($\\mu$A cm$^{-2}$)", ylabel="equilibrium V (mV)", title="Pseudo-arclength continuation traverses the fold")
axis.legend(frameon=False); fig.tight_layout()
render_figure(fig, "p1-reduced-neuron-pseudo-arclength-recovery")
print("maximum branch current:", np.nanmax(pseudo.parameters[valid]))
print("stable/unstable points:", np.sum(pseudo.stable[valid]), np.sum(~pseudo.stable[valid]))""",
            "slide-code-p1-pseudo",
            "slide-figure-p1-pseudo",
        ),
        markdown(
            "p1-7-parameter-sweep-heading",
            """### Advanced / optional — two-parameter equilibrium sweep

Continuation follows one connected branch. A parameter sweep asks a different
question: how many equilibria can be found across a region of parameter space,
and how do their locations and stability change? Here we sweep applied current
$I$ and persistent-sodium conductance $g_{Na}$. The regime map is descriptive:
it counts roots detected inside the stated voltage interval and resolution; it
is not a proof that no additional roots exist outside that search domain.

**Prediction stop:** Where should the one-to-three-equilibrium transition meet
the $g_{Na}=20$ slice relative to the fold found above?""",
            "instructor-only",
        ),
        code(
            "p1-7-parameter-sweep",
            """def equilibrium_voltage_roots(params, v_bounds=(-89.5, 40.0), samples=420):
    voltages = np.linspace(*v_bounds, samples)
    gates = n_nullcline(voltages, params)
    residuals = reduced_neuron(0.0, np.vstack([voltages, gates]), params)[0]
    roots = []
    for left, right, f_left, f_right in zip(
        voltages[:-1], voltages[1:], residuals[:-1], residuals[1:]
    ):
        if f_left == 0:
            candidate = float(left)
        elif f_left * f_right < 0:
            candidate = brentq(
                lambda voltage: reduced_neuron(
                    0.0, [voltage, n_nullcline(voltage, params)], params
                )[0],
                left,
                right,
            )
        else:
            continue
        if not roots or abs(candidate - roots[-1]) > 1e-5:
            roots.append(candidate)
    return roots

def voltage_root_is_stable(voltage, params):
    state = np.array([voltage, n_nullcline(voltage, params)])
    return np.max(np.linalg.eigvals(analytical_jacobian_visible(state, params)).real) < 0

current_values = np.linspace(-2.0, 12.0, 33)
g_Na_values = np.linspace(14.0, 26.0, 29)
equilibrium_counts = np.empty((g_Na_values.size, current_values.size), dtype=int)
for row, conductance in enumerate(g_Na_values):
    for column, current in enumerate(current_values):
        sweep_params = {**PARAMS, "I": current, "g_Na": conductance}
        equilibrium_counts[row, column] = len(equilibrium_voltage_roots(sweep_params))

fig, (axis_map, axis_branches) = plt.subplots(1, 2, figsize=(11.4, 4.4), layout="constrained")
regime_colors = ListedColormap([d_purple, d_orange])
regime = axis_map.pcolormesh(
    current_values, g_Na_values, equilibrium_counts,
    shading="nearest", cmap=regime_colors, vmin=1, vmax=3,
)
axis_map.contour(current_values, g_Na_values, equilibrium_counts,
                 levels=[2], colors=[d_green], linewidths=2)
colorbar = fig.colorbar(regime, ax=axis_map, orientation="horizontal",
                        pad=.16, ticks=[1, 3])
colorbar.set_label("number of detected equilibria")
axis_map.set(
    xlabel=r"applied current $I$ ($\\mu$A cm$^{-2}$)",
    ylabel=r"$g_{Na}$ (mS cm$^{-2}$)",
    title="Equilibrium-count regime map",
)

branch_currents = np.linspace(-2.0, 12.0, 71)
for conductance, color in ((16.0, d_purple), (20.0, d_orange), (24.0, d_red)):
    stable_I, stable_V, unstable_I, unstable_V = [], [], [], []
    for current in branch_currents:
        sweep_params = {**PARAMS, "I": current, "g_Na": conductance}
        for voltage in equilibrium_voltage_roots(sweep_params):
            target = (stable_I, stable_V) if voltage_root_is_stable(voltage, sweep_params) else (unstable_I, unstable_V)
            target[0].append(current); target[1].append(voltage)
    axis_branches.scatter(stable_I, stable_V, s=13, color=color,
                          label=fr"$g_{{Na}}={conductance:g}$")
    axis_branches.scatter(unstable_I, unstable_V, s=18, marker="x", color=color)
axis_branches.set(
    xlabel=r"applied current $I$ ($\\mu$A cm$^{-2}$)",
    ylabel="equilibrium V (mV)",
    title="Filled: stable; crosses: unstable",
)
axis_branches.legend(frameon=False)
render_figure(fig, "p1-reduced-neuron-parameter-sweep")
print("detected equilibrium counts:", np.unique(equilibrium_counts))
print("three-equilibrium grid points:", np.count_nonzero(equilibrium_counts == 3))""",
            "slide-code-p1-parameter-sweep",
            "slide-figure-p1-parameter-sweep",
            "instructor-only",
        ),
        markdown(
            "p1-8-heading",
            """## P1.7 FitzHugh–Nagumo transfer

Transfer the complete workflow to FitzHugh–Nagumo (FHN): equations and code,
time-domain dynamics, vector fields, analytical and numerical nullclines,
trajectories, equilibria, Jacobian stability, and a current sweep checked against
pseudo-arclength continuation. This follows the teaching progression in legacy
Workshop 1, pages 9–20 (SHA-256
`25b7409ec9174b3f23fc4799ffe7872466bc8c0526193a66f433e46b31e07878`).

This completed transfer is for instructor comparison. Ask students to implement
the model and reach the time-series and phase-portrait checkpoint before
revealing these results. [RUN LIVE] the reduced-neuron method first;
[COMMON ERROR] giving students the FHN nullclines before they derive them.""",
            "instructor-only",
        ),
        markdown(
            "p1-8-fhn-equations",
            r"""### FHN equations and state mapping

\[
\begin{aligned}
\frac{dv}{dt}=v-\frac{v^3}{3}-w+I,\qquad
\frac{dw}{dt}=\epsilon(v+a-bw).
\end{aligned}
\]

with `state = [v, w]`. The analytical nullclines are

\[
\begin{aligned}
w=v-\frac{v^3}{3}+I\quad (\dot v=0),\qquad
w=\frac{v+a}{b}\quad (\dot w=0).
\end{aligned}
\]

As for the reduced neuron, the same function supplies a single vector-field
arrow, the right-hand side for time integration, root equations for equilibria,
and the residual used by continuation.""",
            "instructor-only",
        ),
        code(
            "p1-8-fhn-interactions",
            """# Effective interactions read directly from the FHN rate equations.
fig, ax = plt.subplots(figsize=(6.4, 2.5), layout="constrained")
ax.set(xlim=(0, 1), ylim=(0, 1)); ax.set_axis_off()
ax.text(.35, .5, "v\\nfast excitation", ha="center", va="center",
        bbox=dict(boxstyle="round,pad=0.55", fc="#eee8f6", ec=d_purple, lw=1.7))
ax.text(.74, .5, "w\\nslow recovery", ha="center", va="center",
        bbox=dict(boxstyle="round,pad=0.55", fc="#e5f3ea", ec=d_green, lw=1.7))
arrow = dict(arrowstyle="->", lw=2, color=d_purple, shrinkA=0, shrinkB=0)
ax.annotate("", xy=(.22,.5), xytext=(.04,.5), arrowprops=arrow)
ax.text(.10,.60, "input I", ha="center", fontsize=11)
ax.annotate("", xy=(.64,.68), xytext=(.45,.68), arrowprops=arrow)
ax.text(.55,.77, r"$+\\epsilon v$", ha="center", fontsize=11)
ax.annotate("", xy=(.45,.32), xytext=(.64,.32),
            arrowprops={**arrow,"color":d_orange})
ax.text(.55,.17, "-w inhibits v", ha="center", fontsize=11)
ax.text(.35,.08, r"intrinsic $v-v^3/3$", ha="center", fontsize=10)
ax.text(.74,.08, r"relaxes via $-\\epsilon bw$", ha="center", fontsize=10)
render_figure(fig, "p1-fhn-interactions")""",
            "slide-figure-p1-fhn-interactions",
            "instructor-only",
        ),
        code(
            "p1-8-fhn-timeseries",
            """def fhn(t, state, params):
    v, w = state
    dv_dt = v - v**3/3 - w + params["I"]
    dw_dt = params["epsilon"]*(v + params["a"] - params["b"]*w)
    return np.array([dv_dt, dw_dt])

fhn_base = {"I": 0.0, "epsilon": 0.08, "a": 0.7, "b": 0.8}
fhn_currents = (0.0, 0.5, 1.0)
fhn_times = np.linspace(0.0, 300.0, 6001)
fhn_simulations = {
    current: simulate_visible(
        fhn, [-1.5, 1.0], (0.0, 300.0),
        {**fhn_base, "I": current}, fhn_times,
    )
    for current in fhn_currents
}

fig, axes = plt.subplots(3, 1, figsize=(8.0, 6.6), sharex=True)
for axis, current in zip(axes, fhn_currents):
    solution = fhn_simulations[current]
    axis.plot(solution.t, solution.y[0], color=d_purple, lw=1.25,
              label=fr"$I={current:g}$")
    axis.set_ylabel("v (dimensionless)"); axis.legend(frameon=False)
axes[-1].set_xlabel("time (dimensionless)")
fig.suptitle("FHN dynamics under a matched current protocol")
fig.tight_layout()
render_figure(fig, "p1-fhn-timeseries")
for current in fhn_currents:
    amplitude = np.ptp(fhn_simulations[current].y[0, fhn_times >= 200])
    print(f"FHN I={current:g} late-time v amplitude: {amplitude:.4f}")""",
            "slide-code-p1-fhn-dynamics",
            "slide-figure-p1-fhn-timeseries",
            "instructor-only",
        ),
        code(
            "p1-8-fhn-phase",
            """def fhn_v_nullcline(v, params):
    return v - v**3/3 + params["I"]

def fhn_w_nullcline(v, params):
    return (v + params["a"]) / params["b"]

fhn_VV, fhn_WW = state_grid_visible((-2.5, 2.5), (-1.0, 2.0), nv=27, nn=23)
fhn_vline = np.linspace(-2.5, 2.5, 600)
fhn_guesses = [[v, w] for v in np.linspace(-2.2, 2.2, 9)
               for w in np.linspace(-0.8, 1.8, 7)]
fhn_equilibria = {}
fig, axes = plt.subplots(1, 3, figsize=(11.4, 3.8), sharex=True, sharey=True,
                         layout="constrained")
for axis, current in zip(axes, fhn_currents):
    params = {**fhn_base, "I": current}
    dv, dw = vector_field_visible(fhn, params, fhn_VV, fhn_WW)
    magnitude = np.hypot(dv, dw); scale = np.where(magnitude > 0, magnitude, 1)
    axis.quiver(fhn_VV, fhn_WW, dv/scale, dw/scale, magnitude,
                cmap="viridis", alpha=.35)
    axis.plot(fhn_vline, fhn_v_nullcline(fhn_vline, params),
              color=d_purple, lw=2, label=r"analytic $\\dot v=0$")
    axis.plot(fhn_vline, fhn_w_nullcline(fhn_vline, params),
              color=d_orange, lw=2, label=r"analytic $\\dot w=0$")
    axis.contour(fhn_VV, fhn_WW, dv, levels=[0], colors=[d_purple],
                 linestyles="--", linewidths=1)
    axis.contour(fhn_VV, fhn_WW, dw, levels=[0], colors=[d_orange],
                 linestyles="--", linewidths=1)
    trajectory = fhn_simulations[current]
    axis.plot(trajectory.y[0], trajectory.y[1], color=d_red, lw=1.15,
              alpha=.8, label="trajectory")
    states = find_equilibria_visible(fhn, params, fhn_guesses)
    fhn_equilibria[current] = states
    for index, state in enumerate(states):
        eigenvalues = np.linalg.eigvals(numerical_jacobian_visible(fhn, state, params))
        stable = np.max(eigenvalues.real) < 0
        axis.scatter(*state, s=55, marker="o" if stable else "x",
                     color=d_green if stable else d_red, zorder=6,
                     label="equilibrium" if index == 0 else None)
    axis.set(title=fr"$I={current:g}$", xlabel="v (dimensionless)",
             xlim=(-2.5, 2.5), ylim=(-1.0, 2.0))
axes[0].set_ylabel("w (dimensionless)")
axes[-1].legend(frameon=False, fontsize=8)
fig.suptitle("FHN vector fields, nullclines, trajectories, and equilibria")
render_figure(fig, "p1-fhn-phase-portraits")""",
            "slide-code-p1-fhn-phase",
            "slide-figure-p1-fhn-phase",
            "instructor-only",
        ),
        code(
            "p1-8-fhn-sweep",
            """fhn_eq = fhn_equilibria[0.0][0]
fhn_sweep_currents = np.linspace(-0.1, 1.2, 131)
fhn_sweep_states, fhn_sweep_max_real = [], []
state_guess = fhn_eq.copy()
for current in fhn_sweep_currents:
    params = {**fhn_base, "I": current}
    answer = root(lambda state: fhn(0.0, state, params), state_guess)
    if not answer.success or np.linalg.norm(answer.fun, ord=np.inf) > 1e-9:
        raise RuntimeError(f"FHN equilibrium sweep failed at I={current}")
    state_guess = answer.x
    eigenvalues = np.linalg.eigvals(numerical_jacobian_visible(fhn, state_guess, params))
    fhn_sweep_states.append(state_guess.copy())
    fhn_sweep_max_real.append(np.max(eigenvalues.real))
fhn_sweep_states = np.asarray(fhn_sweep_states)
fhn_sweep_max_real = np.asarray(fhn_sweep_max_real)

fhn_branch = continue_equilibrium(
    fhn, fhn_eq, "I", fhn_base,
    initial_parameter_step=.02, arclength_step=.04,
    max_points=90, parameter_bounds=(-.2, 1.3),
)
branch_valid = fhn_branch.converged
fig, (axis_state, axis_stability) = plt.subplots(1, 2, figsize=(10.8, 4.2),
                                                 layout="constrained")
sweep_stable = fhn_sweep_max_real < 0
axis_state.scatter(fhn_sweep_currents[sweep_stable], fhn_sweep_states[sweep_stable, 0],
                   s=15, color=d_green, label="stable sweep")
axis_state.scatter(fhn_sweep_currents[~sweep_stable], fhn_sweep_states[~sweep_stable, 0],
                   s=18, marker="x", color=d_red, label="unstable sweep")
axis_state.plot(fhn_branch.parameters[branch_valid], fhn_branch.states[branch_valid, 0],
                color=d_purple, lw=1.2, label="pseudo-arclength check")
axis_state.set(xlabel="FHN applied current I (dimensionless)",
               ylabel="equilibrium v (dimensionless)",
               title="Equilibrium parameter sweep")
axis_state.legend(frameon=False)
axis_stability.plot(fhn_sweep_currents, fhn_sweep_max_real, color=d_orange, lw=2)
axis_stability.axhline(0, color="black", ls=":", lw=1)
axis_stability.set(xlabel="FHN applied current I (dimensionless)",
                   ylabel="max Re(eigenvalue) (dimensionless)",
                   title="Stability along the sweep")
render_figure(fig, "p1-fhn-transfer-checkpoint")
runtime = time.perf_counter()-started
print("FHN sweep stable/unstable samples:", np.sum(sweep_stable), np.sum(~sweep_stable))
print("FHN continuation points:", np.count_nonzero(branch_valid))
print(f"Notebook computation runtime: {runtime:.2f} s")""",
            "slide-code-p1-fhn-sweep",
            "slide-figure-p1-fhn-sweep",
            "instructor-only",
        ),
        markdown(
            "p1-coursework-connection",
            """## P1.8 Coursework connection

[DISCUSS FIGURE] A time series shows realised dynamics; equilibrium residuals,
Jacobians, and continuation answer different questions. Functions provided as
part of SEMTM0009 may be reused in Coursework 2. Students remain responsible
for implementing their assigned model, selecting parameters and analyses,
producing their own figures, and interpreting the results. Do not demonstrate
an assessed paper model here. [COMMON ERROR] treating a solver trace as proof
of a bifurcation.""",
            "instructor-only",
        ),
    ]
    notebook = nbformat.v4.new_notebook(cells=cells)
    notebook["metadata"] = {
        "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python", "version": "3.12"},
        "semtm0009": {"audience": "instructor", "practical": "P1", "canonical": True},
    }
    return notebook


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    nbformat.write(build_notebook(), OUTPUT)
    print(f"wrote {OUTPUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
