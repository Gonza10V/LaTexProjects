# Claim-to-evidence map

Implementation file references below are relative to the root of `loica-source-snapshot.zip`, not claims that the base commit contains the working-tree changes. `source-spans.json` records spans extracted from the actual reviewed source, since some prebuilt graft cards predate recent edits. See `source-manifest.json` for SHA-256 hashes, the base commit, full working-tree status, environment, and archive checksum.

| Manuscript claim / comparison axis | Exact primary evidence | Evidence type and limit |
|---|---|---|
| Original LOICA operator/gene-product abstraction and Flapjack/SBOL integration | [Vidal et al. 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9127962/), Results / Design Abstraction for Genetic Networks | Published prior work; not new LOICA 2 validation |
| Components → networks → strains → community → environment → sample | `src/loica/hierarchy.py:56–395` (individual class spans in source-spans.json) | Implemented object model |
| Typed component-owned functions | `src/loica/functions.py:9–49,355–394`; `src/loica/compiler.py:68–104` | Implementation / validation rules |
| Explicit catalytic mass action and self-substrate propensity | `src/loica/functions.py:192–224` | Source-level mathematical semantics; not empirically fitted kinetics |
| Complex composition does not automatically assemble | `src/loica/hierarchy.py:136–149`; `src/loica/functions.py:227–308` | Composition definition versus explicit reactions |
| Stable IDs, shared replicons, separate strain namespaces | `src/loica/hierarchy.py:44–53,152–160`; `src/loica/compiler.py:425–682` | Source plus `tests/test_v2.py:227–239` |
| Sample-local conditions, reusable definitions | `src/loica/hierarchy.py:336–395`; `src/loica/simulation.py:266–346`; `tests/test_v2.py:41–50` | Source and executed selected regression |
| Fresh repeated execution and native digest round-trip | `data/processed/reuse.csv`, `reuse_repeat.csv`, `summary.json`; `scripts/evidence.py` | Fresh experiment; excludes run and deliberately different assay IDs only |
| Shared compiled representation and canonical digest | `src/loica/compiler.py:161–271,425–682` | Source; digest is not a scientific equivalence certificate |
| Native authoring format | `src/loica/project.py:12–38,149–237` | Source and fresh round-trip check |
| Local workbench / candidate evaluation clients | `src/loica/clients.py:14–114`; `src/loica/gg.py`; `docs/delivery.md` | Local implementation, not external deployment or full search engine |
| Growth dilution once and separate expression capacity | `src/loica/compiler.py:425–576`; `src/loica/functions.py:52–77`; `tests/test_v2.py:65–73` | Source and executed regression |
| Population-scaled exchange, sensing, feed/washout | `src/loica/compiler.py:577–626`; `tests/test_v2.py:189–224` | Source, regression, and analytical derivation |
| Conservation numerical residual | `data/processed/transport_summary.csv`, `transport_RK45.csv`, `transport_BDF.csv` | Fresh run; closed passive transport only |
| RK45/BDF and event semantics | `src/loica/simulation.py:43–84,109–198` | Source and regression |
| Restricted direct SSA and propensity feasibility | `src/loica/simulation.py:201–263`; `src/loica/compiler.py:650–661`; `tests/test_v2.py:137–167` | Executed regression, not a new ensemble benchmark |
| Observations do not mutate state, run provenance | `src/loica/functions.py:311–324`; `src/loica/simulation.py:266–346`; `tests/test_v2.py:257–270` | Source and regression |
| Production analytical errors and tolerance comparison | `data/processed/convergence.csv`, `production_comparison.csv`; `sources/protocol.md` | Fresh analytical-reference experiment |
| Independent SBML production execution | `data/processed/production.sbml.xml`, `production_comparison.csv`, `summary.json` | Fresh RoadRunner check, same mathematical model and grid |
| Distributed ring and interrupted secretion sample | `examples/gallery_models.py:140–213`; `data/processed/connected.project.json`, `broken_link.project.json` | Existing illustrative definition freshly executed |
| Community RK45/BDF agreement | `data/processed/distributed_summary.csv`, `distributed_RK45.csv`, `distributed_BDF.csv` | Descriptive solver comparison; not proof of limit cycles or synchronization |
| SBOL/SBML/SED-ML/OMEX implemented profiles | `src/loica/standards.py:170–669`; `tests/test_standards_v2.py:12–208` | Source and executed optional-adapter tests; full third-party SED-ML runner not tested |
| Structural evidence is not a Lean certificate | `src/loica/analysis.py:12–70`; `docs/delivery.md` | Explicit implementation boundary |
| Exact delays rejected | `src/loica/functions.py:327–351`; `tests/test_v2.py:97–104` | Source and executed regression |
| 105 tests passed | `sources/pytest.log` | Executed selection, not entire repository or external CI |
| Legacy function/state ownership | `src/loica/legacy/genetic_network.py:39–148`; `src/loica/legacy/geneproduct.py:24–47`; `src/loica/legacy/sample.py:26–75` | Preserved historical implementation, not a clean separate release benchmark |
| Legacy fixed-step integration | `src/loica/legacy/geneproduct.py:42–47`; `src/loica/legacy/assay.py:59–117` | Source, not measured relative performance |
| Legacy stochastic randomness | `src/loica/legacy/genetic_network.py:81–133` | Source uses global NumPy draws |
| Legacy biomass-scaled reporter measurement | `src/loica/legacy/assay.py:75–90` | Source |
| Legacy SBOL network export | `src/loica/legacy/genetic_network.py:249–443` | Source and published article |
| Legacy lacks inspected SBML/SED-ML/OMEX API | Preserved legacy module API and `docs/migration.md`, `docs/delivery.md` | Scoped absence in inspected legacy API, not all historical branches |

## Figure provenance

- Figure 1: four-quadrant TikZ composition matrix in `src/sections/abstraction.tex`; no measured data. Object ownership and terminology checked against `src/loica/hierarchy.py:210–395`, `src/loica/growth.py:116–147`, and `src/loica/simulation.py:266–356`.
- Figure A1: full-page UML class diagram in `figures/loica2-class-diagram.svg`, generated by `scripts/class_diagram.py` and placed through its vector PDF export in `src/sections/class-diagram.tex`; no measured data. The SVG preserves editable class cards, text, connectors, stereotypes, multiplicities, and level frames for Figma import. Composition diamonds, cardinalities, genome-as-metadata treatment, and Assay-level observation selection were checked against the same implementation spans. The diagram deliberately omits utility, serialization, adapter, and compiler-internal classes.
- Figure 2: `scripts/evidence.py` → production/reuse/transport CSVs and analytical equations → `figures/generated/verification.pdf` and `.png`.
- Figure 3: `examples/gallery_models.py:140–213` → `scripts/evidence.py` → two resolved native projects, RK45/BDF CSVs and run JSON → `figures/generated/distributed.pdf` and `.png`. Horizontal panels use shared y limits by row, the same x grid, units, and amounts.
- Tables: architecture comparison mapped above; numerical table generated from `convergence.csv` by the experiment script. Scalar macros are generated in `src/numbers.tex` to avoid transcription drift.

All numerical parameters are illustrative and unfitted. No held-out predictive performance, biological success rate, throughput speedup, or successful formal certificate is claimed.
