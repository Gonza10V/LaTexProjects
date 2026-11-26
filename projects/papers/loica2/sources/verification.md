# Verification report — updated 23 September 2026

## Delivered scope

A 12-page technical manuscript, four figures (a four-quadrant abstraction, an appendix class diagram, and two figures generated from fresh runs), two tables, editable LaTeX, numerical reproduction script, protocol, data, run provenance, source snapshot, and claim-to-evidence map. The paper describes LOICA 2.0.0a1, including local changes beyond its base commit. The LOICA implementation was not edited.

## Executed checks

| Check | Result | Evidence and boundary |
|---|---|---|
| Selected regression tests | **105 passed**, no skips/failures | `pytest.log`; selection below; not entire repository or external CI |
| Production analytical reference, RK45 | **Pass**, max error 1.6729060803299944e-8 molecules/cell at rtol 1e-9 | `../data/processed/convergence.csv`; target <1e-5 |
| Production analytical reference, BDF | **Pass**, max error 3.1299977365506493e-7 molecules/cell at rtol 1e-9 | Same model, grid, units and threshold as RK45 |
| Coarse-to-fine tolerance improvement | **Pass** for both methods | Three settings 1e-5, 1e-7, 1e-9, with atol=rtol/100; not a universal accuracy bound |
| Closed transport conservation | **Pass**, largest relative amount residual 7.275957614183426e-16 | 100000 initial molecules, 1000 cells, fixed compartments; threshold <1e-7 |
| Transport analytical relaxation | RK45 max error 9.10567621303926e-9; BDF 2.7623880782812194e-7 molecules/cell | `../data/processed/transport_summary.csv`; both values reported without a newly invented threshold |
| Definition/initialization preservation and repeated results | **Pass** | Two samples share a strain; only run ID and intentionally differing assay ID excluded from result equality |
| Native JSON / compiled digest round-trip | **Pass** | `../data/processed/summary.json` |
| Independent SBML execution against exact production solution | **Pass**, RoadRunner max error 4.152958865688561e-8 molecules/cell | Target <1e-5; SBML and comparison CSV retained |
| Community RK45/BDF agreement | Connected 2.584008695756713e-7; interrupted 1.1531841613376784e-7 | Maximum per-signal normalized difference; descriptive, no prespecified pass threshold |
| Archived-source replay | **Pass**; every value in summary.json equals original | Unpacked source archive into `/tmp`, verified source hashes, ran with existing pinned LOICA interpreter; `archive-replay.log` |
| Source unchanged during experiments | **Pass** | Per-file hashes checked again after execution |
| LaTeX compile | **Pass**, 12 pages | Tectonic 0.15.0, pinned tlextras-2022.0r0.tar; `../build/paper/paper.log` |
| Final TeX warnings / unresolved references | **None** | No overfull/underfull boxes, undefined references, or TeX warning entries in final log |
| PDF rendering | **Pass** | Ghostscript 9.50 rasterized all 12 pages and extracted text |
| Visual review | **Pass** | Full contact sheet inspected; Figure 1 and the new full-page vector Figure A1 also inspected individually at high resolution. No clipping, overlapping text, crossed object contents, or connectors covering class labels were observed. Horizontal community panels share scales by row. |
| Diagram/source agreement | **Pass** | Figure 1 shows the four requested levels. Figure A1 uses conventional UML class compartments, stereotypes, composition diamonds, multiplicities, and a dashed result dependency while preserving implemented ownership: Strain → Chassis → Metabolism, Sample → Environment/Conditions/Interventions, and Assay → Samples/Simulation/observation selection; genome remains metadata. |
| Comparison contract | **Pass** | Architecture rows read horizontally: same semantic role and evidence type on each side. Numerical rows match construct, grid, units, initialization and tolerances. Version comparison explicitly descriptive. |

The selected test files were `test_v2.py`, `test_contract_edges.py`, `test_standards_v2.py`, `test_clients_v2.py`, and `test_review_fixes.py`. Execution used the LOICA `.venv/bin/python -m pytest`, `-q -p no:cacheprovider`, and a temporary directory for fixtures. The log reports 7.34 seconds; no speed claim is based on this runtime.

## Corrected authoring/tooling failures

The first experiment script compared tables with intentionally different assay names while excluding only run IDs. That harness assertion failed before export/transport/community experiments. It was corrected to exclude both run ID and assay ID; no biological/numerical values or acceptance thresholds were changed. The initial log is retained as `experiments-initial-harness-error.log`.

The repository template used an `inputs` key not accepted by Tectonic 0.15.0; this project uses `index` and empty preamble/postamble wrappers. A LaTeX table-input expansion error was corrected by defining a generated rows macro. Ragged table labels and adjusted float placement removed layout warnings and excessive float-only whitespace. In the first redesigned Figure 1, relationship labels crossed object text; the final composition matrix removes those crossing connectors. Figure A1 was first implemented in TikZ, then replaced by a full-page editable SVG using conventional UML notation. Its initial vector export exposed overflowing type labels and connectors crossing stacked classes; wrapped attributes, side routing, and back-layer connectors corrected those defects. The final successful build supersedes these intermediate authoring attempts.

## Not evaluated

- New biological experiments, empirical parameter fitting or held-out predictive validation.
- Matched LOICA 1/2 timing or accuracy benchmark.
- A new stochastic ensemble benchmark, spatial backend, exact delays or proof certificates.
- Full third-party SED-ML execution service, graphical workbench socket tests, or external deployment.
- Fresh installation of every dependency from the archive on another machine. The archive replay used the recorded existing environment; the lock and exact versions are provided for future installation.

Authorship and submission declarations remain explicit draft items. The original LOICA citation has an author-name variant across source providers, documented in `external-sources.md`.
