# Authoring guide

## Project structure

Paper and slide projects share the same evidence layout:

```text
project/
├── Tectonic.toml
├── src/
│   ├── main.tex
│   ├── metadata.tex
│   ├── sections/
│   └── bib/references.bib
├── figures/
│   ├── source/
│   └── generated/
├── data/
│   ├── raw/
│   └── processed/
└── sources/
    ├── documents/
    └── images/
```

Tectonic's v2 interface resolves inputs from `src/`. Keep `src/main.tex`
small. Put authorship and document metadata in `src/metadata.tex`,
and split prose by scientific responsibility rather than page count. Use
semantic labels such as `fig:model-validation`, `eq:objective`, and
`sec:methods`; never hard-code reference numbers.

### Paper narrative and mathematical contract

New papers use this default order:

1. Introduction
2. Mathematical concepts and mental model
3. Results
4. Reproducibility methods
5. Discussion
6. Conclusions

Before presenting Results, inventory every function used by the model,
training objective, state update, analysis, and reported metric. For each
function, specify its input domain, output codomain, parameters versus dynamic
state, units or normalization, and composition with the rest of the system.
After each equation, define every term in prose, give the simplest useful
mental model, and state an evaluation rule with a meaningful failure
condition. Include limiting cases, deterministic worked examples, causal or
leakage tests, held-out comparisons, uncertainty, and matched ablations where
they are relevant. Remove illustrative functions that do not apply; no symbol
should first appear in Results.

## Evidence and provenance

- `data/raw/` contains immutable input data or a README describing where
  restricted or large data can be retrieved.
- `data/processed/` contains analysis-ready products and enough metadata to
  connect them to raw inputs and generation code.
- `sources/documents/` contains papers, protocols, specifications, or notes
  directly used as evidence. Record title, origin, license, retrieval date,
  and persistent identifier in the directory README.
- `sources/images/` contains externally sourced visual material. Record its
  creator, origin, license, and any modifications before using it.
- `figures/source/` contains TikZ, Python, R, notebook, or other reproducible
  figure inputs. `figures/generated/` contains the stable PDF or PNG consumed
  by LaTeX.

Do not commit secrets, personal data, confidential manuscripts, controlled
research data, or source material the lab lacks permission to redistribute.
Use a persistent repository and record a checksum or identifier instead.

## Scientific conventions

- Write Unicode source and use the shared semantic commands from
  `draggonlab.sty`.
- Use `siunitx` commands for quantities and units, `booktabs` for tables, and
  `biblatex`/Biber for native lab bibliographies.
- Prefer vector PDF figures. Use PNG for raster imagery; avoid JPEG for plots,
  diagrams, and text-heavy figures.
- Keep shell escape disabled. Figure-generation scripts are explicit build
  steps, not commands hidden inside the manuscript compiler.
- Use color as reinforcement, never as the only way to distinguish results.

## Presentations

The slide template is 16:9. Give each frame one primary claim, make the
supporting evidence readable at presentation distance, and put detail needed
only for discussion into backup frames. Generate a handout with the handout
switch documented in the slide template README.

### Scientific comparison contract

Comparison slides and tables must ask the same question in every row. Use an
explicit axis column and report like-for-like values with the same units,
denominator, data split, checkpoint stage, and evidence type wherever those
are available. For example, compare architecture with architecture, held-out
evaluation with held-out evaluation, and generation diagnostics with
generation diagnostics. Do not pair a scientific result with an operational
achievement such as resumability or hardware execution.

Report exact values on both sides when known; never pair a parameter count with
a label such as “medium scale.” Expand internal labels on first use (for
example, E25 means a 25-million-base exposure target). Treat status words such
as active, complete, blocked, and pending as qualifiers—not substitute metrics.
If protocols differ, label the comparison descriptive or unmatched and do not
imply a causal improvement. If one side has not been evaluated, state that
directly rather than filling the cell with an unrelated proxy.
