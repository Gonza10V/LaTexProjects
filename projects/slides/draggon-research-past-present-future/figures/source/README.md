# Editable figure sources

Original vector diagrams are in src/sections/story.tex (TikZ). They are conceptual, not empirical results. Reused LOICA 2 gallery and numerical-check panels are linked by hashes in sources/documents/source-manifest.json. No biological results were generated or fitted for this seminar.

The November 2026 layout revision adds editable conceptual diagrams for standards translation, consortium scope, simulation adapters, device context, build dependencies, laboratory inventory, measurement reuse, model evaluation and future research. The pyramid uses linked side boxes so labels remain outside its narrow upper tiers. Device and application diagrams are labelled conceptual and remain the fallback when the optional source PNGs are absent. Research PNGs are displayed unchanged, without cropping, at their original aspect ratio; their provenance remains in `sources/images/research-artwork.json`.

`design-inventory-inputs.tex` supplies the shared genetic design, fridge stocks
and connecting arrow introduced on slide 23 and reused on slide 24.
`buildcompiler-workflow.tex` extends these inputs with OT-2 assembly and the
plasmid product on slide 24. Its
circular CDS maps longitudinal distance to angle (`theta = 55 deg - s/R`)
and transverse offset to radius (`r = R+n`), with `R = 1.04` diagram units.
The body uses concentric circular arcs at radii 0.78 and 1.30, joined by a
radial tail perpendicular to the backbone. The input arrow's body length
(0.70), head length (0.31) and half-width (0.26) determine the curved glyph.

`gg-workbench.tex` is an original conceptual diagram of GG Circuit functions
documented in the pinned `sources/documents/GG-README.md`. It is not a screenshot;
the code lines and plot trace are schematic, not executed code or measured data.

`prepare_software_walkthrough.py` copies the eleven presenter screenshots without
modification and extracts complete Figures 1–2 from the internal CellModeller2
manuscript using recorded vector crop coordinates. Run it with the manuscript
path, then run `export_apa_references.py`, using the existing workshop wrapper.

`prepare_prediction_figures.py` converts the archived SeqTrainer WebP to PNG
and extracts Kaplan et al. Figure 1 as a vector PDF. Pass the downloaded paper
PDF as its only argument using the existing workshop Python wrapper. Crop
coordinates and source hashes are in `sources/images/image-expansion-provenance.json`.

`prepare_ecole_quiver.py` copies the two complete Stage C images, crops the
training-loss panel and exports a representative frame from the supplied GIF.
Use the existing workshop Python wrapper. Exact source paths, SHA-256 checksums,
crop coordinates and GIF frame number are recorded in figure provenance.

`prepare_neuromorphic_synapse.py` converts the supplied neuromorphic artwork
and crops the complete KAN Figure 0.1 as a vector PDF. Use the existing
workshop Python wrapper. `synapse-spatial-comparison.tex` is the editable
matched-network cartoon used for the proposed spatial-computation comparison.
