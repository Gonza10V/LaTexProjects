# Figure plan

All five figures are conceptual diagrams, not measured results. Editable Mermaid
design sources and native vector TikZ sources are in `figures/`. No decorative
imagery is used.

| Figure | Scientific question | Matched comparison / structure | Status | Source |
|---|---|---|---|---|
| 1 | Which prior-work ingredients motivate the separation? | Each lane reports the same axis: evidence source → adopted component → changed/deferred component. | Conceptual synthesis | `fig1_landscape.mmd` |
| 2 | What is the complete multiresolution abstraction? | Node scales and typed relations are shown separately; empirical and mechanistic edges never merge. | Long-term hypothesis | `fig2_multiresolution_graph.mmd` |
| 3 | What exactly does P0 compare? | Same CRISPRi target/context and same program outputs feed mechanistic, empirical, and convex-fusion arms. | Proposed experiment | `fig3_p0_architecture.mmd` |
| 4 | How is leakage-resistant evidence produced? | Outer target context, inner selection folds, D1–D3, MC0–MC3, bootstrap, seeds, and graph controls. | Proposed validation | `fig4_validation.mmd` |
| 5 | Which capability is added at each stage? | P0–P8 ordered by added construct; genotype compiler shown as a separate future chain. | Future roadmap | `fig5_roadmap.mmd` |

## Rendering notes

- Use consistent colors by evidence type: curated mechanism, empirical effect, learned context, program/readout, future-only.
- Captions must state “conceptual,” “proposed,” or “future roadmap.”
- The PDF uses native TikZ figure sources; the Mermaid design sources remain as
  editable companions.
- Rendering is complete. Exact engine, bundle, commands, artifact hash, and the
  15-page visual-inspection record are in `source_notes/rendering.md`.
