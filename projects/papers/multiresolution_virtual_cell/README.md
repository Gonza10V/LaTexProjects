# Multiresolution virtual-cell internal paper

This workspace contains an evidence-first internal concept-and-methods paper. It reports no P0 experimental results.

## Working title

**Toward a Genome-Wide Multiresolution Virtual Cell: Context-Conditioned Mechanistic Graphs from Genetic Perturbation to Functional State**

## Artifact order

1. `claim_evidence_ledger.md`
2. `references.bib`
3. `math_audit.md`
4. `figure_plan.md` and `figures/*.mmd`
5. `outline.md`
6. `manuscript.md`
7. `paper_review.md`

## Provenance

The scientific project checkout was inspected at base commit `7c1c020bf7538e019817f9d252ea064ac12d93d5` with a dirty working tree. See `source_notes/repository_inspection.md`. The three requested deep-research reports were unavailable locally.

## Status

- Evidence and citations: drafted and audited against primary/official sources.
- Mathematics: dimension and property audit completed on the written formulation.
- P0 results: not yet evaluated.
- Figures: editable Mermaid and native TikZ sources complete; all five compiled
  figures visually inspected.
- LaTeX PDF: compiled and audited (15 pages total; 12 before appendices).
- Full P0 dataset build: pending reviewed graph/program resources and a passing full-build receipt in the source project.

## Build

The LaTeX edition follows the repository's Tectonic V2 workspace convention and
imports the shared `tex/draggonlab.sty` package. From this directory, build with:

```sh
tectonic -X build --keep-logs
tectonic -X build --only-cached --keep-logs
```

The second command is the offline, cache-completeness validation. The pinned
bundle, shared-style search path, input file, output directory, SyncTeX setting,
and shell-escape policy are declared in `Tectonic.toml`.

Compiled artifact: [`build/paper/paper.pdf`](build/paper/paper.pdf).

Exact tool versions, reproducibility settings, artifact hash, and inspection
evidence are recorded in `source_notes/rendering.md`.
