# SEMTM0009 numerical-continuation practicals

The canonical P1 and P2 teaching sequence is:

- P1: reduced persistent-sodium/potassium neuron, then FitzHugh--Nagumo transfer;
- P2: worked toggle switch and repressilator, then Brusselator transfer.

Each has a Beamer deck, a private instructor notebook, a completed reference
notebook, and a runnable student notebook. The worked core is executable and
visible in the student version; the transfer RHS remains a minimal runnable
placeholder with hints. P3 remains a legacy optional bursting practical, and
P4 continues P1/P2 with a worked investigation of cellular oscillations and an independent transfer exercise.

## Reproducible Python environment

The local baseline is Python 3.12 with NumPy 2.0.2, close to the current Google
Colab runtime. It is locked by `uv.lock` rather than relying on preinstalled
Colab packages. Reuse the existing environment without synchronization:

```bash
./scripts/python.sh scripts/generate_practicals.py
./scripts/python.sh scripts/verify_notebooks.py
UV_CACHE_DIR=.tools/uv-cache uv run --no-sync mypy python
```

The wrapper uses project-local uv and Matplotlib caches so it also works when an
agent's home directory is read-only. If `.venv` is missing or stale,
environment repair is a mutation: obtain explicit user approval before running

```bash
./scripts/sync-python-env.sh --user-approved
```

For Colab, upload or clone the student release and install `requirements.txt`
in a setup cell. The optional Drive mount remains commented; notebooks run
without it.

### Install the teaching package from GitHub in Colab

The `python/` directory mirrors the standalone
[`DRAGGON-Lab/pySEMTM0009`](https://github.com/DRAGGON-Lab/pySEMTM0009)
package. The canonical P1 and P2 notebooks pin the reviewed full commit in
their setup cells. The corresponding Colab command is:

```python
!pip install -q "git+https://github.com/DRAGGON-Lab/pySEMTM0009.git@4e8ae8d47ad1e2b2b578b4ce6617ea5e604a4aee"
```

Students can then use the packaged façade directly:

```python
from semtm0009 import continue_equilibrium, reduced_neuron
```

The distribution name is `pysemtm0009`; the import name is
`semtm0009`. See `python/README.md` for the release layout and a minimal usage
example. Pinning a tag or commit is preferred over installing a moving branch.

## Reproducible LaTeX build

The repository pins Tectonic and exposes a non-installing wrapper. Confirm the
existing environment and build all decks with:

```bash
./scripts/tectonic.sh --version
make slides
```

If the binary is missing or stale, obtain explicit user approval before running
`make install-tectonic USER_APPROVED=yes`. The root installer downloads the
reviewed Tectonic 0.17.0 release to `.tools/` without `sudo`, verifies its
checksum, and the wrapper caches the pinned TeX bundle under `.tools/` with a
fixed `SOURCE_DATE_EPOCH`. The exact same Tectonic version is pinned in CI.

The notebooks use synthetic examples and transferable diagnostics only. They do
not include Coursework 2 solutions or analyses of supplied assessment material.

## P1 reduced-neuron checkpoint

The canonical numerical-foundation source is
`notebooks/instructor/p1-reduced-neuron-foundation.ipynb`; its clean-kernel
execution is stored separately under `notebooks/executed/`. Generate and
validate it with:

```bash
./scripts/python.sh scripts/generate_p1_instructor.py
./scripts/python.sh scripts/validate_p1.py
./scripts/python.sh scripts/validate_package.py
./scripts/python.sh -m pytest -q
```

`notebooks/instructor/practical1-continuation-neurons.ipynb` and
`src/practical1-continuation-neurons.tex` remain identifiable legacy FHN
material. The synchronized instructor deck is
`src/p1-reduced-neuron-foundation.tex`; its compiled, visually inspected PDF is
`build/p1-reduced-neuron-foundation/p1-reduced-neuron-foundation.pdf`. It follows
the progressive equation-to-code-to-phase-portrait structure of archived
Workshop 1 while using the validated reduced-neuron and FHN P1 assets.

The P1 student notebook is `notebooks/student/p1-reduced-neuron-foundation.ipynb`.
Its reduced-neuron RHS, simulation, phase portrait, nullclines, Jacobian, and
continuation are fully worked. The FitzHugh--Nagumo transfer asks students to
adapt that workflow from a minimal RHS signature and hints. The completed
reference is under `notebooks/solutions/`. Fresh remote Colab execution and
pyoomph evaluation remain pending.

## P2 genetic switches, oscillators, and transfer

The canonical instructor source is
`notebooks/instructor/p2-genetic-switches-oscillators-transfer.ipynb`; the
student-facing deck is `src/p2-genetic-switches-oscillators-transfer.tex`.
Generate and validate without changing the locked environment:

```bash
./scripts/python.sh scripts/generate_p2_instructor.py
./scripts/python.sh scripts/validate_p2.py
./scripts/python.sh -m pytest -q
```

The validator executes a temporary copy, preserves the unexecuted source,
and writes an executed notebook plus figure parity evidence. The original
`practical2-continuation-systems` notebook and deck remain legacy material.
The P2 student notebook is
`notebooks/student/p2-genetic-switches-oscillators-transfer.ipynb`. It keeps
worked toggle and repressilator protocols, including a matched production-rate
sweep, peak measurements, Fourier analysis, and conceptual Hopf/periodic-orbit
interpretation. The Brusselator transfer asks students to implement the RHS
and adapt the preceding workflow from short prompts.
The current student deck bridges Lecture 4's inducer toggle to the practical's
zero-inducer model and places an effective-flow diagram beside the Brusselator
equations before the transfer task. The optional topics each occupy a separate
backup frame. See `validation/p1-p2-current-release.md` for current page
counts, figure inventories, numerical checks, and checksums.

Regenerate both student notebooks and validate temporary clean-kernel copies with:

```bash
./scripts/python.sh scripts/generate_canonical_students.py
./scripts/python.sh scripts/validate_canonical_students.py
./scripts/export_student_release.sh
```

The student release includes the canonical P1/P2 notebooks and decks plus the
teaching package source before P3. The package source includes reusable model
implementations, including the transfer models; the student notebooks do not
import those transfer solutions. The instructor and reference notebooks are
excluded from the student bundle and are scheduled for release after the third
session. The old practical sources remain as legacy material.

## P4 dynamics and biological interpretation

The final practical is four hours (220 teaching minutes and two 10-minute breaks).
Fully worked toggle, repressilator, FitzHugh–Nagumo and Selkov examples connect
biological questions to traces, equilibria, stability, portraits and parameter diagrams.
There is no unfinished transfer task. All scientific examples are in the student copy.
Existing P4 notebook and PDF filenames are retained.

Reproduce using the existing locked environment:

```sh
./scripts/python.sh scripts/assemble_p4.py
./scripts/python.sh scripts/generate_p4_clinic.py
./scripts/python.sh scripts/validate_p4_clinic.py
```

Build from the repository root with
`./scripts/build-project.sh slides semtm0009-python-workshops`, then inspect logs
and every PDF page. See `validation/p4-teaching-notes.md`. Remote Colab execution
is separate from local execution and remains untested unless explicitly recorded.
