# SEMTM0009 P1 numerical-foundation validation

**Current release evidence:** see [P1/P2 canonical teaching release](p1-p2-current-release.md).
The artifact counts, page counts, and checksums below are historical checkpoints.

## Current lecture-alignment revision — 2026-10-03

Lecture 3 PDF p. 47 writes a voltage-dependent recovery time; the P1 model
slide and notebook now identify their constant tau_n = 1 ms approximation.
Lecture 2's fast--slow FitzHugh--Nagumo discussion is connected to an original
interaction diagram beside the transfer equations. Phase-field arrows now use
normalized displayed coordinates and a single color; their former mixed-unit
"relative speed" label has been removed. The nullcline wording now describes
zero rates and regular sign crossings accurately.

The canonical source notebook was regenerated, then a temporary copy was
executed from a clean Python 3.12.13 kernel with the project validator. The
source hash was unchanged. All **11** inline PNGs matched their exported PNGs
byte for byte, with matching PDF exports. The existing regression suite passed
**25 tests**. Repository-local Tectonic 0.17.0 compiled the **29-page** P1 PDF;
the log checker reported no layout, reference, or citation diagnostics.
All 29 pages were rasterized and inspected in contact sheets; the revised
transfer page was also inspected at 140 dpi. Fresh remote Colab execution
remains **not_run**.

| Current artifact | SHA-256 |
|---|---|
| Instructor source notebook | 3c4709ffa94949a5fbe5478d9133d2bcda756676a8f13e231baa4fa9fb979f5a |
| Separately executed notebook | 268b7993db128deeac9e910df9419106c85c6d8c882effb2215c07baefa706ae |
| P1 compiled PDF | 9ceffb88c5c883774890ba92243981cfe68a64f9347b7d12098146015ec840cf |

Current figure inventory: p1-reduced-neuron-timeseries,
p1-reduced-neuron-phase-portraits,
p1-reduced-neuron-nullclines-equilibria, p1-reduced-neuron-stability,
p1-reduced-neuron-natural-continuation-failure,
p1-reduced-neuron-pseudo-arclength-recovery,
p1-reduced-neuron-parameter-sweep, p1-fhn-interactions,
p1-fhn-timeseries, p1-fhn-phase-portraits, and
p1-fhn-transfer-checkpoint. Individual PDF/PNG hashes, dimensions, and
numerical results are in p1-validation-evidence.json.

## Earlier checkpoint record

Validated 2026-09-30/2026-10-01 (America/Denver) against Git base
`da663fc33ef435748efc9a63ec4a5ccff1a2d4e2`. The repository and this project
were already untracked/dirty, so that revision identifies the inspected base;
no commit was created.

## Outcome

P1 reduced-neuron numerics, the canonical instructor notebook, the stable
continuation façade, installable GitHub/Colab package, ten slide-ready
PDF/PNG figure pairs, the synchronized 28-page instructor deck, focused tests,
and the standalone validators pass. This is a reviewed checkpoint, not a
complete P1 release: student/solution notebooks, P2--P4, pyoomph evaluation,
and fresh remote Colab execution remain pending.

## Source decision and model

`SEMTM0009_materials/Week8/lecture_3.pdf` logical slides 19--24 are the
authoritative teaching source for the equations, interpretation, and analytic
nullclines. SHA-256:
`cedac6fc990116383c13c3ac20e23abe6b0e6c747a01c9c0fef927fa5e9b31be`.
The inherited PDF was not copied. Because those slides give generic
`m_infinity(V)`, `n_infinity(V)`, and `tau_n(V)` without an executable table,
the implementation explicitly names the constants the **Izhikevich practical
parameter set**, referenced to Izhikevich's official textbook copy and the
published formulation at HAL-04077398.

The implemented state is `[V, n]` and

\[
C\dot V=I-g_L(V-E_L)-g_{Na}m_\infty(V)(V-E_{Na})-g_Kn(V-E_K),\qquad
\dot n=\frac{n_\infty(V)-n}{\tau_n},
\]

with `x_infinity(V) = 1/(1 + exp((V_x - V)/k_x))`. Parameters are
`C=1 uF/cm^2`; `g_L=8`, `g_Na=20`, `g_K=10 mS/cm^2`; `E_L=-80`,
`E_Na=60`, `E_K=-90`, `V_m=-20`, `k_m=15`, `V_n=-25`, `k_n=5 mV`;
and constant `tau_n=1 ms`. Applied current is in `uA/cm^2`.

The expanded instructor-only FHN transfer follows the progression in
`archive_build/workshop1/workshop1.pdf` pages 9--20: model and time series,
grid and vector field, nullclines, trajectories, parameter-dependent phase
portraits, equilibrium roots, Jacobian classification, and equilibrium markers.
That legacy PDF has SHA-256
`25b7409ec9174b3f23fc4799ffe7872466bc8c0526193a66f433e46b31e07878`.

## Measured numerical evidence

| Check | Result | Status |
|---|---:|---|
| Model output/state ordering | finite two-component `[dV/dt, dn/dt]` | pass |
| Analytical nullcline residual | below `1e-10` | pass |
| Rest at `I=0` | `(-65.9529513 mV, 2.7717334e-4)` | pass |
| Rest residual, infinity norm | `2.01e-14` | pass |
| Rest eigenvalues | `-1.71528`, `-1.01863 ms^-1` (stable node) | pass |
| Analytic/numeric Jacobian | maximum observed entry error `3.61e-8` across displayed equilibria | pass |
| Saddle-node | `V=-60.9325176 mV`, `I=4.5128676 uA/cm^2` | pass |
| Fold-system residual | `5.11e-14` | pass |
| Below-threshold response (`I=4`) | converges to stable rest at `V=-62.5947 mV` | pass |
| Sustained response (`I=5`) | amplitude `86.4518 mV`; mean period `15.1000 ms` | pass |
| Natural continuation | last accepted `I=4.50`; reports non-convergence at `I=4.55`; no remote branch joined | pass |
| Pseudo-arclength | turns near `I=4.51182`; 48 stable and 52 unstable converged points | pass |
| Reduced-neuron two-parameter sweep | detected equilibrium counts `{1, 3}`; 290 three-equilibrium grid points | pass |
| FHN matched dynamics | late-time amplitudes `0.0000`, `3.8225`, `3.8428` at `I=0,0.5,1` | pass |
| FHN phase portraits | vector fields, analytic/numeric nullclines, trajectories, equilibria | pass |
| FHN equilibrium sweep | 44 stable and 87 unstable samples; 90 continuation points | pass |

The `I=5` period range over the retained window was
`15.099999999999966--15.100000000000023 ms`; tests intentionally use broad
qualitative bounds rather than this machine-specific exact repetition.

## Notebook and figures

The source notebook SHA-256 is
`a4a8f658eefadbc3f18d9393a592ec62c08754e60b9bbe10ecf225e28aa92011`.
It was copied to a temporary directory and executed in order from a clean
Python 3.12.13 kernel. The source hash was unchanged. Total client runtime was
`15.22 s`; timed notebook computation was `12.50 s`. The separately delivered
executed notebook SHA-256 is
`ba1603d347cb85b61cb23be0238975cc00697a87e4e8e02337726eaccc4ce90f`.

The notebook's figure configuration accepts `inline`, `files`, or `both` and
defaults to `both`. The final clean execution produced exactly one embedded PNG
in each of the ten plotting cells and also regenerated every PDF/PNG file
pair. Every embedded PNG decoded successfully and matched the dimensions and
content hash of its exported PNG counterpart. Configuration, rendering, and
the named DRAGGON palette variables `d_purple`, `d_orange`, `d_green`, and
`d_red` now come from the public `semtm0009` package API rather than notebook
boilerplate. P1.4 explicitly recomputes and plots the P1.3 vector field before
drawing trajectories, analytical nullclines, numerical contours, and
equilibria on the same axes.

P1.1 now preserves the student-built scientific path: a LaTeX cell states the
activation functions and two ODEs, the next cell implements the visible
`reduced_neuron` vector field, a third cell evaluates
`[-65 mV, 0.01] -> [-3.935317 mV/ms, -0.009665 ms^-1]`, and P1.2 then uses
that function repeatedly for time integration and visualization. The validator
checks the cell order and the executed numerical result. Every displayed
notebook equation now uses an explicit `aligned` environment inside display
math delimiters; a structural regression test checks this convention.

Each inventory item exists as a nonempty vector PDF and PNG preview, has axes
with units (or explicit dimensionless labels), and has an appropriate legend:

- `p1-reduced-neuron-timeseries`
- `p1-reduced-neuron-phase-portraits`
- `p1-reduced-neuron-nullclines-equilibria`
- `p1-reduced-neuron-stability`
- `p1-reduced-neuron-natural-continuation-failure`
- `p1-reduced-neuron-pseudo-arclength-recovery`
- `p1-reduced-neuron-parameter-sweep`
- `p1-fhn-timeseries`
- `p1-fhn-phase-portraits`
- `p1-fhn-transfer-checkpoint`

All ten final PNGs were visually inspected. Labels were legible; plotted
content was not clipped; analytic and numerical nullclines agreed visually;
natural-continuation failure and pseudo-arclength recovery were distinguishable
by marker/line style as well as color. The reduced-neuron sweep clearly separates
one- and three-equilibrium regimes and shows stable/unstable root locations. The
FHN views show rest versus oscillation, complete phase portraits, and stability
changes along the equilibrium sweep. File sizes, dimensions, and final hashes are
recorded in `p1-validation-evidence.json`.

The reduced-neuron regime map is deliberately labeled as an equilibrium-count
sweep: it identifies parameter regions with one or three fixed points. Unlike
the toggle-switch reference image, it does not by itself claim bistability;
that would additionally require basin and attractor classification.

## Synchronized instructor slides

`src/p1-reduced-neuron-foundation.tex` is a new LaTeX-first P1 deck; the legacy
`src/practical1-continuation-neurons.tex` remains unchanged. The new deck uses
the strongest teaching progression from archived Workshop 1 pages 9--20:
equations, visible code, one numerical vector, matched time traces, state-space
grid and vector field, nullclines, trajectories, roots, Jacobian stability,
natural-continuation failure, pseudo-arclength recovery, and a parameter sweep.
FHN follows as a complete transfer rather than replacing the reduced neuron.

The repository-local Tectonic 0.17.0 build produced a 28-page PDF at
`build/p1-reduced-neuron-foundation/p1-reduced-neuron-foundation.pdf` (721,177
bytes; SHA-256
`49d8cc0e06d3e0f59201190266f2ab834185cd3faa5ca98ef341bfbe20a2c26e`).
The log checker found no overfull/underfull boxes, unresolved references, or
citations. All 28 pages were rasterized and inspected as a contact sheet; the
code, nullcline, reduced-neuron sweep, FHN time-series, and FHN sweep pages were
also inspected at full resolution. Text and axes were legible, no content was
clipped, and the DRAGGON palette was used as reinforcement rather than the sole
stability cue.

## Standalone GitHub/Colab package

The `python/` directory is the upstream mirror for the independent PEP 517
repository at `https://github.com/DRAGGON-Lab/pySEMTM0009`. Its distribution
is `pysemtm0009==0.1.0`; its import name is `semtm0009`. The wheel exposes
`continue_equilibrium` and
`continue_periodic_orbit` through the package root and retains the implementation
in `semtm0009.continuation_api`. It also exposes
`configure_figure_output`, `FigureOutput`, and the named DRAGGON palette. The previous top-level
`semtm0009_continuation.py` remains a workshop-only compatibility shim.

An offline `uv build` produced both an sdist and `py3-none-any` wheel without
installing into or synchronizing the project environment. The wheel was then
imported directly as a ZIP artifact. It contained all eight expected module
files and the MIT license. Final package hashes are recorded in
`package-validation-evidence.json`.

The notebook follows GitHub `main` temporarily while the figure-output API is
under pre-release testing. It imports the public API from `semtm0009`; local
execution uses the installed package or an explicit source-path fallback. An
earlier clean-kernel run and the external public-API tests resolved the
synchronized `/Users/gonzalovidal/Gonzalo/DRAGGONLab/pySEMTM0009` checkout. The
final equation-format rerun resolved the workshop mirror and again passed all
numerical and rendering checks. External `main` at `4e8ae8d...` exposes the API;
only the final single-render parity edit to `semtm0009/plotting.py` remains
uncommitted and unpushed. Actual remote Colab execution remains `not_run`.

## Commands and status

| Command/check | Status | Evidence |
|---|---|---|
| `./scripts/tectonic.sh --version` | pass | Tectonic 0.17.0 |
| `uv --version` | pass | uv 0.11.29 |
| `./scripts/python.sh --version` | pass | Python 3.12.13 |
| `./scripts/python.sh scripts/generate_p1_instructor.py` | pass | canonical source generated without replacing legacy P1 |
| `./scripts/python.sh scripts/validate_p1.py` | pass | clean-kernel execution, figures, evidence JSON |
| `./scripts/python.sh scripts/validate_package.py` | pass | offline sdist/wheel build and direct wheel import |
| `./scripts/python.sh -m pytest -q` | pass | 25 passed, including parameter-regime, FHN dynamics, package renderer, notebook, and equation-format tests |
| `./scripts/python.sh -m mypy python scripts/validate_p1.py scripts/validate_package.py scripts/generate_p1_instructor.py` | pass | no issues in 13 files |
| PNG visual inspection | pass | every P1 preview inspected after final regeneration |
| `./scripts/build-project.sh slides semtm0009-python-workshops` | pass | Tectonic 0.17.0 produced the 28-page synchronized P1 deck |
| `./scripts/check-latex-log.sh projects/slides/semtm0009-python-workshops` | pass | no layout, reference, or citation diagnostics |
| P1 slide render inspection | pass | every page inspected; five dense scientific/code pages also checked at full resolution |
| Fresh remote Google Colab execution | not_run | no remote Colab runtime exercised; structural portability checks passed |
| pyoomph backend evaluation | not_run | no installation or dependency change authorized or needed |

One initial notebook-validation attempt failed because the sandbox denied local
Jupyter kernel sockets (`PermissionError: [Errno 1]`). The same locked command
then passed with approved local-kernel execution; no dependency or environment
mutation occurred. The first expanded mypy run found 13 missing/incompatible
annotations; annotations were corrected and the final run passed.

A later clean-kernel retry encountered `OSError: [Errno 28] No space left on
device` while exporting a PNG. Read-only diagnosis showed the data volume at
100% capacity with approximately 262 MiB available after kernel cleanup. No
user files or caches were deleted; the identical validation command then passed
and regenerated all ten figure pairs.

One standalone-package test invocation was launched from `python/` through the
workshop wrapper. Because `uv` correctly treated the new nested package as the
nearest project, it created a 76 KiB empty `python/.venv` and then failed before
installing anything because pytest was absent. The generated environment was
moved intact to `/private/tmp/semtm0009-accidental-venv-20260930`; the project
contains no nested environment. The corrected test uses the locked parent
interpreter with `PYTHONPATH=python` and passed.

## Changed-file inventory

- Package/API: `python/pyproject.toml`, `python/README.md`, `python/LICENSE`,
  `python/.gitignore`, `python/.ignore`, `python/semtm0009/reduced_neuron.py`,
  `python/semtm0009/continuation_api.py`,
  `python/semtm0009/plotting.py`, `python/semtm0009_continuation.py`,
  `python/semtm0009/__init__.py`, and `python/tests/test_public_api.py`.
- Generation/validation: `scripts/generate_p1_instructor.py`,
  `scripts/validate_p1.py`, `scripts/validate_package.py`, `scripts/python.sh`,
  `tests/test_p1_reduced_neuron.py`, `tests/test_p1_notebook_rendering.py`, and
  `release/student-files.txt`.
- Slides: `Tectonic.toml`, `src/p1-reduced-neuron-foundation.tex`, and
  `build/p1-reduced-neuron-foundation/p1-reduced-neuron-foundation.pdf`.
- Notebooks: `notebooks/instructor/p1-reduced-neuron-foundation.ipynb`,
  `notebooks/executed/p1-reduced-neuron-foundation.executed.ipynb`.
- Evidence/status: `README.md`, `sources/documents/README.md`,
  `figures/generated/README.md`, `validation/p1-validation-evidence.json`,
  `validation/package-validation-evidence.json`,
  `validation/pysemtm0009-review.md`, and this report.
- Figures: the ten `p1-*` stems listed above, each as `.pdf` and `.png`.

The legacy `notebooks/instructor/practical1-continuation-neurons.ipynb` and
`src/practical1-continuation-neurons.tex` were preserved unchanged.
