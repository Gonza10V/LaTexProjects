# P1/P2 canonical teaching release — audited 2026-10-05

This record supersedes the artifact counts and checksums in the older P1, P2,
and student-notebook checkpoint reports. Those reports retain the numerical
development history and source decisions. The build and notebook executions
were completed on 2026-10-03; this audit rechecked their evidence and the
student bundle on 2026-10-05.

## Teaching design delivered

- P1.1–P1.8 and P2.1–P2.10 appear with the same identifiers in slides and
  notebook variants. Slide code listings match executable student code.
- Student notebooks keep the complete worked reduced-neuron, toggle, and
  repressilator core. FitzHugh–Nagumo and Brusselator remain transfer tasks with
  minimal runnable RHS placeholders, short hints, and no imported transfer
  implementation. Completed reference notebooks are held outside the student
  bundle for release after session three.
- The repressilator now has matched alpha=1, 5, 10 retained traces and a
  31-sample production-rate sweep (alpha=1–16) of half-range amplitude,
  peak period, and reciprocal frequency. A sample is blank where the finite
  retained window does not establish settled peaks. At alpha=10 the sweep gives
  amplitude 2.4213, period 4.9609, frequency 0.20158 in dimensionless units.
  The separate peak/one-sided FFT comparison uses the *same* signal retained
  from t>=60, with a bin-width explanation and the limit of finite windows.
- P2 explains the local candidate Hopf threshold conceptually in the core,
  shows two corrected periodic-orbit envelope samples, and reserves shooting
  and Floquet details for clearly marked optional material. The original
  Elowitz–Leibler mRNA/protein construct is distinguished from this simplified
  three-protein model. See [the original paper](https://doi.org/10.1038/35002125).
- The Brusselator task has its equations and signed interaction diagram before
  the task; the worked results appear in a later debrief. P1's two-parameter
  equilibrium map and the FHN answers are in optional/debrief slides. P1's
  student-facing provenance/Colab slide was removed.

## Verification

| Check | Result |
|---|---|
| Existing Python environment | Python 3.12.13; no install, sync, or lock change |
| `./scripts/python.sh -m pytest -q` | 25 passed, including a radial Floquet-multiplier reference check |
| `./scripts/python.sh scripts/validate_p1.py` | Clean kernel; 11 inline/export PDF/PNG figure pairs; source unchanged |
| `./scripts/python.sh scripts/validate_p2.py` | Clean kernel, 47 cells, 23 inline/export figure pairs; source unchanged |
| `./scripts/python.sh scripts/validate_canonical_students.py` | All four student/reference notebooks executed top-to-bottom in temporary clean kernels; P1 student/reference 8/11 figures, P2 student/reference 17/23 figures; exactly one intentional transfer TODO output per student notebook and none in references |
| P1/P2 Beamer builds | Repository-local Tectonic 0.17.0; 30/34 pages |
| `../../../scripts/check-latex-log.sh .` | Pass; no layout/reference errors |
| Visual inspection | Every deck page rasterized and reviewed; final P1 optional pages and final P2 sweep pages reviewed again at full size |
| `./scripts/export_student_release.sh` | 22 allowlisted files copied byte-identically; no instructor/reference paths |
| Fresh remote Colab run | `not_run` |
| pyoomph backend preflight | `not_run`; the current teaching notebooks use the existing package continuation facade |

Numerical checks also retain the toggle's two stable roots and saddle at
alpha1=alpha2=5, beta=gamma=4; representative one- and two-attractor regions;
low-alpha repressilator rest and alpha=10 sustained oscillation; agreement of
peak and Fourier frequencies within one FFT bin; corrected orbit closure;
Brusselator equilibrium (1,b), stability boundary b=2 at a=1, and matched
rest/oscillatory retained traces. Detailed numerical values and individual
figure hashes are in `p1-validation-evidence.json` and
`p2-validation-evidence.json`. A local eigenvalue crossing is labelled as a
candidate threshold rather than proof of a fully characterized bifurcation.

## Artifact checksums (SHA-256)

| Artifact | SHA-256 |
|---|---|
| P1 instructor source | `1c0c61699bdc441d8078f61528b810d965391dc5f2814a12bf27180825f09368` |
| P1 executed notebook | `96d6a748341ccf45db7be05b02edcabe20c31a0dc7dba43e1edee1b5047966e6` |
| P1 student | `2c04a1dac0fead1dbc676a0268cad9a61977f1a1bc60694fa6d8b51574521f49` |
| P1 reference | `d61d17d23d229d7606ba431bcd9f9f46bac1615f38cca03a504edd0a7145c4ef` |
| P1 PDF | `c44e4ba520622839a36815a5163891feaa0ed23d005d809af3eb8119aaa5b4ba` |
| P2 instructor source | `3e05d38022160a38e3f26f796cd1e7fdbf3fee9f80e53ef607c1b7dd48af3942` |
| P2 executed notebook | `b44118cb6fc33d9e8d139378a46fd4b9a03e9d9aba44d7c8f22b473a62de76ca` |
| P2 student | `bcfe96a5106e112eabebf2d4df7e9bf7b4d29258d24a09633e5f5ab70f07f109` |
| P2 reference | `4e6c8ab87b020e960b354e50c3103be2359d6276b5271af5240b9725487494d9` |
| P2 PDF | `9d4a8a6d483e43a8d8471a8fb7e4cbe13d03859c211eb756d933658dd46dd183` |

P1 has 11 figure pairs: seven reduced-neuron views, one FHN interaction
diagram, and three FHN debrief views. P2 has 23: nine toggle views, seven
repressilator views, four Brusselator views, and three optional views, with the
interaction diagram counted among the Brusselator four. Machine-readable
inventories are authoritative.

The student bundle includes teaching package source before P3. That package
contains reusable model implementations, including transfer models, by the
agreed release policy; neither student notebook imports those transfer RHS
implementations. P3 remains optional legacy material and P4 is still a later
stage. Classroom timing and a fresh remote Colab run have not been measured.
