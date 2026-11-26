# SynBioSuite and BOB revision — 2026-11-12

Standards now follows slide 3. Slides 5 and 7 add the requested mechanical-wave
and biological-behaviour text boxes. SynBioSuite is 14, the workflow overview
with matching downward integration arrows is 16, and FENIX includes chemicals
at 17. Dynamics examples follow directly at 18–19. BOB opens Learn at 33.
The main talk ends with applications at 52, recap at 53 and questions at 54.
Backups are 55–65, Sources 66–72. There are 38 numbered source records.

The complete supplied SynBioSuite image is copied unchanged and cited to the
unpublished draft. The draft stays external. BOB 1.0.0 evidence is pinned to
c3d0558d530cf925e4cd2626d8a585c9556a50e0; plate-reader capabilities are separated
from flow-cytometry/omics/microscopy roadmap work. Intended Flapjack succession
is attributed to the presenter. Source and image hashes are in
`sources/documents/synbiosuite-bob-provenance.json`.

All 72 frame/note titles align; exactly 54 frames precede the appendix.
Only four existing slide bodies changed, at new positions 5, 7, 16 and 17.
The other 65 existing bodies exactly match the mapped previous source and are
pixel-identical outside the bottom 35 pixels containing page numbering.
Notes, internal slide references, the evidence ledger and README were updated.

The pinned repository build and log checker passed with Tectonic 0.17.0,
tlextras-2022.0r0 and Biber 2.17. All 72 pages were rasterized at 130 dpi and
reviewed in nine contact sheets. Revised slides 5, 7, 16, 17 and new slides
14, 33, 72 were also inspected individually. Full image legends are retained;
no clipping or overlaps. There are 0 overfull boxes and 4 pre-existing underfull
paragraphs, with no unresolved citations or references. `git diff --check`
passed. No environment, dependency, lockfile or toolchain changes; no new
scientific experiments or software capability benchmarks were run.

PDF: `build/slides/slides.pdf` (72 pages: 54 main, 11 backups, seven Sources).
SHA-256: `199d66fda7d5875237f217786423725a806c8e0115863ae47e2d37486cfc7f15`.
Evidence: `build/review/synbiosuite-bob/`, including build output, all rendered
pages, contact sheets, page map, source checks and raster comparison report.
Git base remains `da663fc33ef435748efc9a63ec4a5ccff1a2d4e2`; worktree dirty before/after.
Earlier entries retain historical page numbering and PDF hashes.

# Tool progression revision — 2026-11-12

Slide 15 now maps Design → Model → Build → Test → Learn, with explicit tool
names and a separate planned-integration arrow to GG Circuit. Application
directions are SYNAPSE, agriculture and therapeutics. BOB is a presenter-requested
learning-tool label, without a new result or implementation claim. ATCG-FM
retains the established project/repository spelling. The tool sections follow
this progression: Design 16–19, Model 20–26, Build 27–30, Test 31, Learn 32–36,
Platforms 37–46, and application-related research 47–49. Historical slides 1–14
are retained. The recap remains 50, the previous health/agriculture backup is
now 51, and the close is 52 with “Questions / Discussion”. Backups start at 53.

All 69 frame/note titles align; 52 frames precede the appendix. All 67 other
frame bodies match the mapped previous source exactly. Notes, the evidence
ledger and README follow the new order, including internal slide references.
The deck contains 52 main slides, 11 research backups and six Sources pages.
No assets, scientific results or source records were added or changed.

The repository build and log checker passed using unchanged Tectonic 0.17.0,
tlextras-2022.0r0 and Biber 2.17. No overfull boxes or unresolved references;
four pre-existing underfull paragraphs remain. All 69 PDF pages were rasterized
at 130 dpi and reviewed via nine contact sheets. Slide 15 was inspected
individually after correcting inherited TikZ alignment and spacing. Its final
spacing change alters only page 15; the other 68 rasters exactly match the
reviewed intermediate build. Against the mapped previous release, 66 bodies
are pixel-identical outside the bottom 35 pixels; the content changes on
15/52 and a minor rendering difference on backup 59 were inspected individually.
There is no clipping or overlap in the final diagram or closing sequence.

`git diff --check` passed. No environment, dependency, lockfile or toolchain
changed. No new experiment, simulation, training or Prodigal run was performed.
Git base remains `da663fc33ef435748efc9a63ec4a5ccff1a2d4e2`; worktree dirty before/after.
PDF: `build/slides/slides.pdf` (69 pages).
SHA-256: `fcc8362d535e27879c92c667433ce3cb05ba8cd8a7418d1eed28f064fc15bd10`.
Evidence: `build/review/tool-progression/` contains the old-to-new page map,
source checks, build output, final rendered pages, nine contact sheets and
raster comparison report. Earlier entries retain historical numbering/hashes.

# Closing sequence revision — 2026-11-11

Slides 1–49 are retained. Slide 50 repeats original slide 14, “Five research
directions share one platform”; slide 51 is the closing slide. The appendix
starts at slide 52. The five former future-work slides and seven existing
research backups occupy slides 52–63; Sources occupy slides 64–69.
Speaker notes and the claim/evidence ledger follow the new order.

All 69 frame/note titles align, and exactly 51 frames precede the appendix.
Every frame body exactly matches its previous source under the recorded page
map, including the duplicated overview. No scientific content or assets changed.
The pinned repository build and log checker passed (Tectonic 0.17.0,
tlextras-2022.0r0, Biber 2.17). Zero overfull boxes or unresolved references;
four pre-existing underfull paragraphs remain. No environment changes.

All 69 PDF pages were rasterized at 130 dpi with Ghostscript and reviewed in
nine contact sheets; pages 50–52 were also inspected individually. Each body
raster is pixel-identical to its mapped, previously reviewed page, excluding
only the bottom 35 pixels containing page numbering. No clipping or overlaps.
`git diff --check` passed. Worktree remains dirty as before.

PDF: `build/slides/slides.pdf` (69 pages: 51 main, 12 research backups, 6 Sources).
SHA-256: `dedda5098d86d3d7f5974e5e51e50e4944b0e201fbf04b55c770bfece5672796`.
Evidence: `build/review/closing-order/` contains the page map, build output,
all rendered pages, nine contact sheets, and the raster comparison report.
Earlier validation entries below retain historical page numbers and hashes.

# Neuromorphic, KAN and SYNAPSE revision — 2026-11-11

New slides 47–49 follow Quiver: the complete supplied neuromorphic-network
illustration, complete vector Figure 0.1 from the supplied KAN paper, and an
editable SYNAPSE comparison of the same reaction network distributed in cytosol
or localized inside a synthetic membraneless organelle. The dashed internal
boundary is not a lipid membrane. Its exchange arrow connects the organelle
to the cytosol. The hypothesis balances enrichment against mobility/exchange;
fidelity, responsiveness, robustness and burden are proposed evaluation axes.
Scaffold localization is retained as an intermediate control in speaker notes.
The proposal is not presented as funded work or demonstrated improvement.

Ecole slide 41 now compares global dense attention with bounded attention plus
neural memory: quadratic versus linear sequence-processing work, respectively,
at fixed window, model and memory dimensions. The table explicitly compares
sequence work and earlier-context representation, without claiming a new
long-context benchmark. The derivation and compression tradeoff are in notes.
Slide 42 uses the requested wording about its 1.9238 bits/base 500-step mean
and individual steps below 1.85. Slide 43 uses the requested optimistic ORF
title, retains all original calibration values and attributes coding-region
prediction to Prodigal in metagenomic mode. The compiled Ecoeus paper and its
methods source establish matched Prodigal policies on generated/reference
fragments; heuristic ORF metrics remain distinct from gene calls in the notes.

The deck now has 68 pages: 55 main slides, seven research backups and six
Sources pages containing 36 source records. All 68 frame/note titles and the
unique source entries were checked. Source paths, hashes and extraction bounds
are recorded in `sources/images/neuromorphic-synapse-provenance.json`,
`sources/documents/synapse-source.json` and `prodigal-stagec-evidence.json`.
The original proposal and papers remain external to the repository.

The pinned build and log checks passed:

```sh
PATH="$PWD/.tools/biber-2.17:$PATH" ./scripts/build-project.sh slides draggon-research-past-present-future
./scripts/check-latex-log.sh projects/slides/draggon-research-past-present-future
```

Tectonic 0.17.0, tlextras-2022.0r0 and Biber 2.17 were used unchanged.
All 68 pages were rasterized at 130 dpi with Ghostscript 9.50 and reviewed
in nine contact sheets. New slides 47–49 and Sources page 68 were inspected
individually. The final Ecole slides 41–43, expanded Sources page 68 and
corrected SYNAPSE slide 49 were reinspected. The final upward movement of the
hypothesis and matched-task line changed only page 49; the other 67 delivery
rasters are pixel-identical to the reviewed release. The comparison report also
records the earlier insertion and title/context changes. The small pre-existing
Fenix slide raster difference was inspected and has unchanged content.
No clipping, source overlap, overfull boxes or unresolved citations/references
remain. Four pre-existing underfull paragraphs remain. `git diff --check` and
`graft build` passed. No environment, dependency, lockfile or toolchain changed.
No new experiment, simulation, trained model or Prodigal execution was performed.

PDF: `build/slides/slides.pdf` (68 pages).
SHA-256: `35c380a3d6b538419f504457a79df4b553dacdca5c8129602dc4a6a99fd86865`.
Evidence: `build/review/neuromorphic-synapse/`, including final `delivery-*.png`,
`delivery-contact-*.jpg`, build log and revision comparison report.
Git base: `da663fc33ef435748efc9a63ec4a5ccff1a2d4e2`; worktree dirty before/after.

# Ecole and Quiver additions — 2026-11-11

Six content slides follow ATCG-FM: Ecole architecture (41), historical training
bits per base (42), generation calibration (43), Quiver workflow (44), GFlowNet
sampling (45) and diverse circuit portfolios (46). A fifth Sources page (64)
covers the new evidence. The deck has 64 pages: 52 main slides, seven research
backups and five Sources pages with 31 records.

The presenter-selected Ecole research name replaces the earlier Stage C / Ecoeus
presentation label without attributing model implementation to the current
Ecole dataset repository. C16 architecture/generation and C19 training are
identified as distinct historical experiments. The learning panel is cropped
without changing scientific data or axes. Generation metrics remain exploratory.
Quiver diagrams are conceptual, not newly sampled or experimentally tested
circuits. The supplied 334-frame GIF is archived unchanged; frame 167 is used
in the PDF. Its generic construction-state graph is distinct from the gene
regulatory graph inside one candidate. No new training or simulation was run.

Both repositories were read at pinned commits with source hashes recorded in
`sources/documents/ecole-quiver-repositories.json`. Four source/figure hash
pairs, both README snapshots, 31 APA definitions and all 64 frame/note titles
were checked. Figure crops and GIF conversion are reproducible with
`figures/source/prepare_ecole_quiver.py`; provenance is recorded in
`sources/images/ecole-quiver-provenance.json`.

Build and log checks passed using the existing pinned toolchain:

```sh
PATH="$PWD/.tools/biber-2.17:$PATH" ./scripts/build-project.sh slides draggon-research-past-present-future
./scripts/check-latex-log.sh projects/slides/draggon-research-past-present-future
```

Tectonic 0.17.0, tlextras-2022.0r0 and Biber 2.17 were used unchanged.
All 64 pages were rasterized with Ghostscript 9.50 at 130 dpi and inspected in
eight contact sheets. All six new content pages and the new Sources page were
also inspected individually. After readability revisions, final pages 42, 44,
45 and 46 were reinspected; the other 60 pages are pixel-identical to the
reviewed render. All 57 preceding slide bodies are identical after accounting
for insertion and excluding the lower 70 pixels containing footers/source labels.
There are no overfull boxes or unresolved references/citations. Four existing
underfull paragraphs remain. `git diff --check` and `graft build` passed.
No dependency, environment, lockfile or compiler changed.

PDF: `build/slides/slides.pdf` (64 pages).
SHA-256: `1a803f5cf480dd3dd2a4badca2d1294e5a339f516ab20a113eac3e2a1b81941f`.
Evidence: `build/review/ecole-quiver/`, including pinned commit metadata, build
log, final page rasters, final contact sheets and comparison report.
Git base: `da663fc33ef435748efc9a63ec4a5ccff1a2d4e2`;
worktree dirty before and after.

# Caption removal and prediction figures — 2026-11-11

Slides 22–23 and 30–38 omit all eleven requested explanatory captions. Images
now use 6.9 cm body height rather than 6.05 cm, with aspect ratios preserved.
Slide 39 uses the supplied SeqTrainer figure; slide 40 shows all three panels
of Kaplan et al. (2020) Figure 1, explicitly labelled as published language-model
scaling context for ATCG-FM. Four Sources pages now contain 26 records. There
are still 57 pages: 46 main slides and seven backups plus the Sources pages.

The pinned build and log checker passed:

```sh
PATH="$PWD/.tools/biber-2.17:$PATH" ./scripts/build-project.sh slides draggon-research-past-present-future
./scripts/check-latex-log.sh projects/slides/draggon-research-past-present-future
```

Toolchain: Tectonic 0.17.0, tlextras-2022.0r0, existing Biber 2.17.
No environment or dependency changes. All 57 pages were rasterized at 130 dpi
with Ghostscript 9.50 and visually inspected in eight contact sheets. Slides
22, 23, 30, 39, 40 and 57 were inspected individually. The final citation-spacing
adjustment changes only slide 40, which was reinspected; the other 56 final
pages are pixel-identical to the reviewed render. Compared to the preceding
released PDF, only slides 22–23, 30–40 and 57 changed; 43 pages are identical.
No clipping, overfull boxes or unresolved references/citations were found.
Four existing underfull paragraphs remain. `git diff --check` passed.

All eleven screenshot calls are caption-free. Source hashes and both new
figure hashes were checked. Figure provenance and extraction parameters are
in `sources/images/image-expansion-provenance.json`; the versioned preparation
script is `figures/source/prepare_prediction_figures.py`. The downloaded paper
is retained only in ignored build review material. The scaling curves describe
published language-model experiments, not new genomic or ATCG-FM results.

PDF: `build/slides/slides.pdf` (57 pages).
SHA-256: `a6ac03455b3d35df510316b5bfffd9cced065de3b4c3cba1c926b4b1f0f1953d`.
Evidence: `build/review/image-expansion/` (final rasters, contact sheets, source
PDF, build log and comparison report). Git base:
`da663fc33ef435748efc9a63ec4a5ccff1a2d4e2`; worktree dirty before and after.
`graft build` passed after adding the figure-preparation script.

# Software walkthrough revision — 2026-11-11

The deck now has 57 pages: 46 main slides, seven research backups and four
Sources pages covering 25 records. Original slide 5 headings omit “(simulated)”;
its notes retain simulation context. Original slide 8 uses a larger image.
Slides 20–21 show complete Figures 1–2 from the CellModeller2 internal manuscript,
with CellModeller 2 → MicroSimulator lineage and separate treatment of measured
flow and illustrative colony effects. New slides 22–23 show the supplied colony
and device screenshots. Original slide 24 is now slide 26: its lower label reads
“Assembled plasmid” and its small callout arrow is removed. The GG overview is
slide 29; slides 30–38 show the nine screenshots in the agreed workflow order.

Build and log checks passed using the existing pinned toolchain:

```sh
PATH="$PWD/.tools/biber-2.17:$PATH" ./scripts/build-project.sh slides draggon-research-past-present-future
./scripts/check-latex-log.sh projects/slides/draggon-research-past-present-future
```

All 57 pages were rasterized with Ghostscript 9.50 at 130 dpi and inspected in
eight contact sheets. All 16 new or revised content pages were also inspected
individually. There are no overfull boxes or unresolved references/citations.
Four underfull paragraph diagnostics remain: three pre-existing and one in the
new manuscript note; rendering is readable. All 13 new source/asset SHA-256 pairs
were verified, and all 57 frame titles match the numbered speaker notes.

Comparison with the prior PDF, excluding the lower 70 pixels containing footers
and source numbering, found changes only on original content slides 5, 8, 20,
21 and 24 and the four Sources pages. All other existing slide bodies are
pixel-identical. The eleven screenshot files are copied unchanged. Vector crops
retain all figure panels, axes and legends. Source paths, crop coordinates and
checksums are in `sources/images/software-walkthrough-provenance.json`.
Speaker notes and the claim/evidence ledger are reconciled to the new sequence.

PDF: `build/slides/slides.pdf` (57 pages).
SHA-256: `ca5d3c08d83052325f864d513affe1f430117cfda4565e341e46e5f6d4b63d0e`.
Evidence: `build/review/software-walkthrough/` (build output, page rasters,
contact sheets, preceding PDF/source and revision comparisons).
Git base: `da663fc33ef435748efc9a63ec4a5ccff1a2d4e2`; worktree dirty before and after.
`git diff --check` and `graft build` passed. No environment, dependency, lockfile
or toolchain changed. No new simulator, GG Circuit session or numerical
experiment was executed for this deck; the supplied evidence is attributed.

# Design and inventory introduction — 2026-11-11

Slide 23 now introduces the genetic design and fridge inventory from slide 24,
with explanation boxes for design information, physical material lots and the
traceability chain. Slide 24 reuses the same editable input drawing and extends
it through OT-2 assembly to the plasmid product. Speaker notes and the
claim/evidence ledger reflect this progression. Both remain conceptual diagrams.
The shared input source is `figures/source/design-inventory-inputs.tex`.

Validation passed with the existing Tectonic 0.17.0, Biber 2.17 and pinned
`tlextras-2022.0r0` bundle, using:

```sh
PATH="$PWD/.tools/biber-2.17:$PATH" ./scripts/build-project.sh slides draggon-research-past-present-future
./scripts/check-latex-log.sh projects/slides/draggon-research-past-present-future
```

All 46 pages were rasterized with Ghostscript 9.50 at 130 dpi and visually
inspected in six contact sheets; slides 23 and 24 were also inspected
individually. Pixel comparison against the preceding PDF found changes only
on slides 23 and 24; the other 44 pages are identical. No overfull boxes or
unresolved citations/references were reported. Three existing underfull
paragraphs remain on other slides. `git diff --check` passed.
No environment, dependency, toolchain or lockfile changed.

PDF: `build/slides/slides.pdf` (46 pages).
SHA-256: `e4d95c78f2d68a2e0c8c86c00470d90407cc2f2771bcae8e0b261dad058c7ccd`.
Build log, page rasters, contact sheets and pixel-comparison results:
`build/review/design-inventory/`.
Git base: `da663fc33ef435748efc9a63ec4a5ccff1a2d4e2`;
worktree dirty before and after.

# Platform and narrative revision validation — 2026-11-10

The current deck has 46 pages: 35 main slides, seven research backups and four
Sources pages with 24 complete APA entries. Source frames, speaker notes,
storyboard entries and the claim/evidence ledger were reconciled.

Slide 16 replaces the Python/Julia line with “Biomolecular and collective
computation” in the same caption style as the LOICA columns. Slide 17 retains
the circuit/trajectory figure beside short design/growth explanations and adds
a bridge from intracellular regulation to intercellular communication. Its
simulation/validation note was removed at the presenter's request. Slide 18
places the wider paired trajectories above condition/outcome boxes. Both boxes
describe synthase dynamics in the same three-strain model over 0–60 minutes;
slides 17 and 18 are a conceptual progression between different models, not a
quantitative comparison of single-cell and community performance. The source
research images are unchanged.

The concentric CDS arcs and radial tail on slide 24 are retained. New slide 27
introduces GG Circuit with an original editable conceptual workbench, backed by
the repository README at commit
`22330fc45a47d4f98c461e2b65323c09ed23d53b`. The README snapshot and claim mapping
are in `sources/documents/GG-README.md` and `gg-provenance.json`. The schematic
is not a screenshot or an executed scientific result; GG itself was not run.

Build command (passed with Tectonic 0.17.0, the pinned `tlextras-2022.0r0` bundle
and existing Biber 2.17):

```sh
PATH="$PWD/.tools/biber-2.17:$PATH" ./scripts/build-project.sh slides draggon-research-past-present-future
./scripts/check-latex-log.sh projects/slides/draggon-research-past-present-future
```

All 46 final pages were rasterized with Ghostscript 9.50 at 130 dpi and visually
inspected in six contact sheets. Slides 16–18, 24, 27 and 45–46 were also
inspected individually. The final slide-17 note removal changed only that page;
the other 45 pages are pixel-identical to the preceding reviewed render. The log
checker and `git diff --check` passed. No overfull boxes or unresolved citations
or references were reported. Three existing underfull paragraphs remain on
other slides. No toolchain, environment, dependency or lockfile changed.

Current PDF: `build/slides/slides.pdf` (46 pages).

Current SHA-256:
`747744092f6326de60f3da85e0e30e50cc5b3064eb98f051a3abd4e11422465b`.

Evidence: `build/review/platform-update/page-*.png`, `contact-*.jpg`,
`revision-checks.json`, `pre-note-removal-raster-hashes.json` and
`build-output.txt`. Git base: `da663fc33ef435748efc9a63ec4a5ccff1a2d4e2`;
worktree dirty before and after.

# Earlier circular CDS revision validation — 2026-11-10

Slide 24's assembled-plasmid CDS now uses polar geometry about the plasmid
centre. The body edges are circular arcs at radii 0.78 and 1.30 around the
1.04-radius backbone. Its straight tail joins points at the same angle
(93.56447 degrees), making it radial and perpendicular to the circle tangent.
Body and head arc lengths derive from the input glyph's 0.70 and 0.31 lengths.
The editable construction is in `figures/source/buildcompiler-workflow.tex`.

The repository build passed with Tectonic 0.17.0, `tlextras-2022.0r0` and
existing Biber 2.17, using:

```sh
PATH="$PWD/.tools/biber-2.17:$PATH" ./scripts/build-project.sh slides draggon-research-past-present-future
./scripts/check-latex-log.sh projects/slides/draggon-research-past-present-future
```

All 45 pages were rasterized at 130 dpi with Ghostscript 9.50 and visually
inspected in six contact sheets. Slide 24 was also inspected individually at
300 dpi. Only page 24 changed; the other 44 pages are pixel-identical to the
preceding FENIX revision. The log checker and `git diff --check` passed, with
no overfull boxes or unresolved references/citations. Five existing underfull
paragraphs remain on other slides. No tool or environment was changed.

PDF at the CDS revision: `build/slides/slides.pdf` (45 pages).

SHA-256 at the CDS revision:
`15bc5e4cfb59429223f165760083a8ffe7816e109640198885860bd392788057`.

Evidence is in `build/review/cds/`: `page-*.png`, `contact-*.jpg`,
`slide-24-detail.png`, `revision-checks.json` and `build-output.txt`.
Git base: `da663fc33ef435748efc9a63ec4a5ccff1a2d4e2`; worktree dirty before
and after this change.

# Earlier FENIX logo revision validation — 2026-11-10

Slide 16 now uses the supplied transparent `fenix-transparent-logotype.png`
unchanged (SHA-256
`484148b76c5797a6091580279f4ea81ecc47b5ab8e46a77dc48a23787cbd084d`).
The FENIX image is 1.94 cm high and the LOICA images remain 1.8 cm high,
compensating for their different transparent margins. All three images occupy
1.95 cm slots to keep the headings aligned. Original proportions are retained.

The repository build passed using Tectonic 0.17.0, the pinned
`tlextras-2022.0r0` bundle and existing Biber 2.17:

```sh
PATH="$PWD/.tools/biber-2.17:$PATH" ./scripts/build-project.sh slides draggon-research-past-present-future
./scripts/check-latex-log.sh projects/slides/draggon-research-past-present-future
```

All 45 pages were rasterized with Ghostscript 9.50 at 130 dpi and visually
inspected in six contact sheets; slide 16 was also inspected individually.
Only page 16 differs from the preceding PDF; the remaining 44 pages are
pixel-identical. The transparent background, matched bird heights and aligned
headings were confirmed. No overfull boxes or unresolved references/citations
were reported. The five existing underfull paragraphs remain on other slides.
The log checker and `git diff --check` passed. No tools or environments changed.

PDF at the FENIX revision: `build/slides/slides.pdf` (45 pages).

SHA-256 at the FENIX revision:
`f56b8b0f7f2dd0efdf2e793ea4ae90e3751eac615358a8a4e2b7bb8c2e30e3f4`.

Rendering and comparison evidence: `build/review/fenix/page-*.png`,
`contact-*.jpg`, `revision-checks.json` and `build-output.txt`.
Git base: `da663fc33ef435748efc9a63ec4a5ccff1a2d4e2`; worktree dirty before
and after this change.

# Earlier biosensor and platform revision validation — 2026-11-10

The final PDF has 45 pages: 34 main slides, seven research backups and four Sources
pages. The repository builder passed with Tectonic 0.17.0, the pinned
`tlextras-2022.0r0` bundle and existing Biber 2.17. No environment, compiler,
dependency, bundle or lockfile was installed or changed.

All 45 pages were rasterized with Ghostscript 9.50 at 130 dpi and inspected in six
contact sheets. Slides 10–13, 16 and 24 were also inspected individually. The final
layout pass changed slides 10, 11 and 16: those pages were reinspected and the
remaining 42 pages were verified pixel-identical to their reviewed versions.
Final images and contact sheets are in `build/review/ebugs/final-*.png` and
`final-contact-*.jpg`. The source/artifact audit is `revision-checks.json` there.

Executed checks confirm 45 frames and storyboard entries, 22 numbered APA source
entries, matching checksums for all 22 artwork assets, Figure 4a–g on
slide 10 with g on the left, Figure 4h–j on slide 11, bottom explanation boxes on
both EBUGS slides, no project-page/CV citation on CHARMME, a three-marker mentoring
timeline with Harsh Sharma and Sai Wong sharing 2025, supplied logos and explicit
FENIX aims, only the published LOICA citation on slide 16, and both SBOLInventory
slides before BuildCompiler. The editable native TikZ pipeline shows promoter,
RBS, CDS, terminator, fridge, OT-2 and plasmid backbone.

The final LaTeX log contains no overfull boxes or unresolved references/citations.
The repository log checker and `git diff --check` passed. Five underfull paragraph
diagnostics remain; the affected output was inspected. Host Arial, Unicode math,
JPEG metadata and ICC profile notices remain. The local context graph was refreshed
with `graft build` after the new figure scripts were added.

Chemla et al. figure crops retain vector plots and original labels. Crops use PDF
1.5 without annotations/bookmarks for compatibility with the pinned PDF inclusion
engine. The source DOI, page, crop coordinates and source PDF checksum are in
`sources/images/ebugs-figure4.json`. The original supplied PDF is not redistributed.
The paper's February 2026 issue year is used in the complete APA entry; it was first
published online in April 2025. FENIX's biomolecular/community scope and native Python
and Julia are presenter-supplied aims, not claims of implemented release capabilities.
The robot pipeline is a conceptual schematic, not a newly executed experiment.

PDF: `build/slides/slides.pdf`

SHA-256: `93bbfba85ce57de2bfec07a0c65d2484d9fdfbd840a675372016eedb0266cbfb`

Git base: `da663fc33ef435748efc9a63ec4a5ccff1a2d4e2`; worktree dirty before and after.
No biological experiments or numerical-model benchmarks were rerun.
