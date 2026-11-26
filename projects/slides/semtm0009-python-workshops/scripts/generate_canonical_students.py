"""Generate aligned student and reference notebooks from canonical instructor cells.

The P1 reduced neuron and P2 toggle/repressilator remain worked examples.
Only the transfer tasks and advanced exercises are scaffolded in student copies.
"""
from __future__ import annotations

from copy import deepcopy
from pathlib import Path

import nbformat

from generate_p1_instructor import build_notebook as p1_instructor
from generate_p2_instructor import build_notebook as p2_instructor

ROOT = Path(__file__).resolve().parents[1]
STUDENT_DIR = ROOT / "notebooks/student"
REFERENCE_DIR = ROOT / "notebooks/solutions"
NAMES = {
    "p1": "p1-reduced-neuron-foundation.ipynb",
    "p2": "p2-genetic-switches-oscillators-transfer.ipynb",
}

P1_MARKDOWN = {
    "p1-title": "# P1 — Phase space, equilibria, stability and continuation\n\n**Student practical · 90–120 minutes.** The reduced neuron is a worked example. Use its methods for the FitzHugh–Nagumo transfer in P1.7. Advanced sections can be skipped.",
    "p1-1-heading": "## P1.1 Model and biological interpretation\n\n**Predict:** Which current amplifies depolarisation, and which gate provides slower recovery? Keep the state order `[V,n]` and label each derivative's units. The lecture's voltage-dependent recovery time is approximated here by a stated constant.",
    "p1-2-heading": "## P1.2 Numerical simulation\n\nHold initial state, solver, duration and sampling fixed at $I=0,4,5$. Predict the qualitative late-time behaviour before running the matched simulations.",
    "p1-3-heading": "## P1.3 Phase portrait\n\nFirst predict arrow directions on each side of a nullcline. The code builds a grid, evaluates the RHS at each point, then overlays trajectories.",
    "p1-4-heading": "## P1.4 Nullclines and equilibria\n\nDerive both zero-rate curves, then compare them with numerical contours. Check equilibrium candidates against the full two-state residual.",
    "p1-5-heading": "## P1.5 Local stability\n\nCompare analytical and numerical Jacobians before using eigenvalues to classify the validated roots.",
    "p1-6-heading": "## P1.6 Natural continuation\n\nFollow a root as $I$ changes. A failed correction near a fold is a gap in this parameterization; inspect the pseudo-arclength extension below.",
    "p1-7-heading": "### P1.6 extension — pseudo-arclength recovery\n\nThe public continuation interface uses an arclength coordinate to pass the fold. Check residuals and stable/unstable plotting styles.",
    "p1-7-parameter-sweep-heading": "### Advanced / optional — two-parameter equilibrium map\n\nA finite grid gives a numerical estimate of regime boundaries. Check for missed roots near folds.",
    "p1-8-heading": "## P1.7 FitzHugh–Nagumo transfer\n\n**Your turn.** Use the reduced-neuron workflow for a new model. In class, aim to implement the RHS, simulate, and draw a phase portrait; complete roots, stability and continuation afterward if needed.",
    "p1-8-fhn-equations": r"""### Equations and state mapping

\[ \begin{aligned}
\dot v&=v-v^3/3-w+I,\\
\dot w&=\epsilon(v+a-bw).
\end{aligned} \]

Use `state=[v,w]` and $a=0.7$, $b=0.8$, $\epsilon=0.08$. **Derive both analytical nullclines yourself.** Use `solve_ivp` as in P1.2 and build the phase portrait as in P1.3–P1.4.""",
    "p1-coursework-connection": "## P1.8 Coursework connection\n\nYou can now translate a biological ODE into code, simulate it, construct phase-space evidence, classify equilibria and follow parameter changes. Functions provided as part of SEMTM0009 may be reused in Coursework 2. You remain responsible for implementing your assigned model, choosing parameters and appropriate analyses, producing your own figures, and interpreting the results. This practical does not implement an assessed paper model.",
}

P2_MARKDOWN = {
    "p2-title": "# P2 — Bistability, oscillations and advanced continuation\n\n**Student practical · 90–120 minutes.** Toggle and repressilator are worked examples. Use their methods for the Brusselator transfer in P2.9. Advanced shooting details are optional.",
    "p2-setup-note": "## Setup and output\n\nThe Colab cell installs the reviewed full package commit. Figures display inline by default; change `FIGURE_OUTPUT_MODE` to `both` to export PDF/PNG pairs. The package source is public and inspectable.",
    "p2-rep-simulation-heading": "## P2.5 Repressilator simulation\n\n**Predict:** Which production rate should rest, and which should support repeated oscillations? Use matched initial state, solver, duration, sampling, and axes. The paper's mRNA/protein model is richer than this three-protein teaching reduction.",
    "p2-rep-space-heading": "## P2.7 Higher-dimensional state space\n\nCompare the three-dimensional retained trajectory with its two-state projection. The projection cannot display separation in the omitted state.",
    "p2-rep-hopf-core": "### Local transition and sampled periodic envelope\n\nThe symmetric equilibrium loses local stability near the candidate $\\alpha=3\\sqrt[3]{2}$. A complex-pair crossing is local evidence; corrected periodic orbits provide separate evidence. The sampled envelope uses $\\alpha=10$ and $10.5$, so it does not trace the orbit to onset.",
    "p2-bruss-model": "### Implement the Brusselator\n\nFrom the interaction diagram and equations above, write `brusselator(t, state, params)` with `state=[x,y]`. Check that the two rates sum to $a-x$.",
    "p2-bruss-nullclines": "### Derive nullclines\n\nSet both rates to zero. Solve for $y$ when $x>0$, find their intersections and check each candidate in the original RHS.",
    "p2-bruss-stability": "### Equilibrium, Jacobian, and sweep\n\nDifferentiate both rates with respect to `[x,y]`. Compare with a numerical Jacobian, then locate the stability change while checking matched retained dynamics.",
    "p2-optional-hopf": "### Advanced / optional — candidate Hopf derivation and shooting\n\nDerive the local complex-pair crossing from the symmetric equilibrium, then inspect the corrected orbit's closure and nontrivial Floquet multipliers. The core section already supplies the conceptual interpretation.",
    "p2-conclusion": "## P2.10 Coursework connection\n\nP1 and P2 now supply the core computational toolkit for Coursework 2: model translation, simulation, geometry, equilibria, local stability, parameter sweeps, continuation, and oscillation diagnostics. Functions provided as part of SEMTM0009 may be reused. You remain responsible for implementing your assigned model, choosing parameters and appropriate analyses, producing your own figures, and interpreting the results. No assigned paper model is implemented here.",
}

P1_TRANSFER = {
    "p1-8-fhn-timeseries": ("def fhn(t, state, params):\n    v, w = np.asarray(state, dtype=float)\n    # TODO: return both rates from the equations above.\n    return np.array([np.nan, np.nan])\n\nprint('TODO: implement FHN, then simulate matched currents as in P1.2.')", "Implement the RHS, then use the P1.2 solver pattern for matched $I$ values. State what late-time feature distinguishes rest from repeated oscillation."),
    "p1-8-fhn-phase": (None, "Construct a phase portrait from your FHN RHS. Derive both nullclines, overlay numerical zero contours and trajectories, then validate their intersections as equilibria."),
    "p1-8-fhn-sweep": (None, "**Advanced / optional:** classify FHN roots with a Jacobian and follow them across current. Record failed corrections as gaps; compare with pseudo-arclength continuation."),
}
P2_TRANSFER = {
    "p2-bruss-one-state": (None, "Evaluate your RHS at `[1.2,2.0]` for $a=1,b=1.5$. Label both rates and verify that their sum is $a-x$."),
    "p2-bruss-matched": (None, r"Simulate $b=1.5$ and $2.5$ with the same initial `[1.2,2.0]`, LSODA, $t\in[0,80]$ and sampling. Plot both states, and retain $t\ge30$ for comparison."),
    "p2-bruss-phase": (None, "Use matched axes for both phase portraits. Add arrows, trajectory, both analytic nullclines, numerical zero contours and validated equilibrium."),
    "p2-bruss-sweep": (None, "Sweep $b$ with $a=1$. Check equilibrium residuals, Jacobian eigenvalues, retained amplitudes, periods and the onset of oscillation. Explain what each diagnostic establishes."),
    "p2-optional-hysteresis": (None, "**Advanced / optional:** compare stated pulse durations under the same production-shutoff intervention, then restore the baseline and check both switching directions."),
    "p2-optional-cooperativity": (None, "**Advanced / optional:** repeat the toggle root/stability map with a matched parameter grid and two cooperativity choices. Call sampled boundaries numerical estimates."),
    "p2-optional-orbit": (None, "**Advanced / optional:** seed shooting from consecutive retained peaks, correct closure, inspect Floquet multipliers, and display failed corrections as gaps."),
}


def _markdown(identifier: str, source: str):
    cell = nbformat.v4.new_markdown_cell(source)
    cell.id = identifier
    return cell


def _strip_instructor(cell):
    cell.metadata = {"tags": [tag for tag in cell.metadata.get("tags", [])
                              if tag != "instructor-only"]}
    if cell.cell_type == "code":
        cell.outputs = []
        cell.execution_count = None
    return cell


def build_student(which: str):
    source = p1_instructor() if which == "p1" else p2_instructor()
    rewritten = P1_MARKDOWN if which == "p1" else P2_MARKDOWN
    transfer = P1_TRANSFER if which == "p1" else P2_TRANSFER
    cells = []
    for original in source.cells:
        cell = _strip_instructor(deepcopy(original))
        if cell.id in rewritten:
            assert cell.cell_type == "markdown"
            cell.source = rewritten[cell.id]
        elif cell.id == "p2-transfer-task":
            cell.source = cell.source.replace("\nThe completed instructor answer follows.", "")
        elif cell.id == "p1-rendering-heading":
            cell.source = "### Figure output\n\nFigures display inline by default. Choose `files` or `both` for exports."
        elif cell.id == "p2-bruss-flow":
            cell.source = cell.source.split("flow_rate=brusselator", 1)[0].rstrip()
        if cell.id == "p1-rendering-config" or cell.id == "p2-imports":
            cell.source = cell.source.replace('FIGURE_OUTPUT_MODE = "both"',
                                              'FIGURE_OUTPUT_MODE = "inline"')
        if cell.id == "p2-imports":
            cell.source = cell.source.replace("toggle_switch, repressilator, brusselator, simulate,",
                                              "toggle_switch, repressilator, simulate,")
        if cell.id in transfer:
            scaffold, hint = transfer[cell.id]
            if scaffold is None:
                cell = _markdown(cell.id, "**Your turn.** " + hint)
            else:
                cell.source = scaffold
                cell.metadata = {"tags": ["student-transfer"]}
                cells.append(_markdown(cell.id + "-hint", "**Your turn.** " + hint))
        if cell.id == "p2-bruss-model":
            cells.append(cell)
            model = nbformat.v4.new_code_cell(
                "def brusselator(t, state, params):\n"
                "    x, y = np.asarray(state, dtype=float)\n"
                "    a, b = params['a'], params['b']\n"
                "    # TODO: implement both rates from the equations above.\n"
                "    return np.array([np.nan, np.nan])\n\n"
                "print('TODO: implement the Brusselator RHS before the transfer tasks.')")
            model.id = "p2-bruss-model-code"
            model.metadata = {"tags": ["student-transfer"]}
            cells.append(model)
            continue
        cells.append(cell)
    source.cells = cells
    source.metadata["semtm0009"] = {"audience": "student", "practical": which.upper(),
                                     "canonical": True}
    nbformat.validate(source)
    return source


def build_reference(which: str):
    reference = build_student(which)
    original = {cell.id: cell for cell in
                (p1_instructor() if which == "p1" else p2_instructor()).cells}
    exercises = P1_TRANSFER if which == "p1" else P2_TRANSFER
    cells = []
    for cell in reference.cells:
        if cell.id.endswith("-hint"):
            continue
        if cell.id == "p2-bruss-model-code":
            cell.source = ("def brusselator(t, state, params):\n"
                           "    x, y = np.asarray(state, dtype=float)\n"
                           "    a, b = params['a'], params['b']\n"
                           "    reaction = x*x*y\n"
                           "    return np.array([a-(b+1)*x+reaction, b*x-reaction])")
            cell.metadata = {"tags": ["reference-solution"]}
        elif cell.id in exercises:
            cell = _strip_instructor(deepcopy(original[cell.id]))
            cell.metadata = {"tags": ["reference-solution"]}
        elif cell.id == "p1-8-fhn-equations":
            cell.source = original[cell.id].source
        elif cell.id == "p2-optional-hopf":
            cell.source = original[cell.id].source
        cells.append(cell)
        if cell.id == "p1-8-fhn-sweep":
            cells.append(_markdown("p1-reference-interpretation",
                "**Interpretation.** The FHN simulation and equilibrium sweep answer different questions. State the validated current interval and local stability separately from the realised trajectory; do not infer a bifurcation from spikes alone."))
        elif cell.id == "p2-bruss-sweep":
            cells.append(_markdown("p2-reference-interpretation",
                "**Interpretation.** The equilibrium persists as $b$ passes 2. Its Jacobian changes local stability, while the matched retained traces provide separate evidence of oscillation. The eigenvalue crossing alone is not a complete bifurcation characterization."))
    reference.cells = cells
    reference.metadata["semtm0009"]["audience"] = "reference"
    nbformat.validate(reference)
    return reference


def main():
    STUDENT_DIR.mkdir(parents=True, exist_ok=True)
    REFERENCE_DIR.mkdir(parents=True, exist_ok=True)
    for which, name in NAMES.items():
        student_path = STUDENT_DIR / name
        reference_path = REFERENCE_DIR / name
        nbformat.write(build_student(which), student_path)
        nbformat.write(build_reference(which), reference_path)
        print(student_path)
        print(reference_path)


if __name__ == "__main__":
    main()
