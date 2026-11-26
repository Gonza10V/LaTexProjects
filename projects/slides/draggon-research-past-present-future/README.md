# AI-aided biodesign platforms for programming biological systems

54 main slides, eleven research backup slides, and seven Sources pages (72 pages total).
English research seminar, 45 minutes plus discussion.

Build from the repository root:

```sh
PATH="$PWD/.tools/biber-2.17:$PATH" ./scripts/build-project.sh slides draggon-research-past-present-future
```

The deliverable is `build/slides/slides.pdf`. LaTeX sources are in `src/`.
Content slides from slide 4 generally use visuals on the left and explanations on the right.
Slide 7 presents LOICA code, networks and simulations in three columns.
Slide 5 shows both complete growth and expression comparison figures across the top,
with Growth and Expression text boxes beneath them.
APA slide citations end at the journal name and align above the footer at the right.
Blocks longer than three lines use numbered pointers to the full APA entries.
Seven Sources pages contain complete APA references for all cited records.

See `validation.md` for executed rendering checks and `speaker-notes.md` for the narrative.

## Biosensor and platform revision

Slides 10–11 show Chemla et al. Figure 4a–g and 4h–j, respectively: engineered
chemical-sensor reporters followed by a contained outdoor demonstration. The
mentoring timeline uses 2024, 2025 (Harsh Sharma and Sai Wong together) and 2026,
with explanation boxes underneath. CHARMME’s requested project-page/CV citations
are omitted. The LOICA → LOICA 2 → FENIX slide uses presenter-supplied logos and
states FENIX’s DNA/RNA/protein, community, Python and Julia ambitions as aims.
Slide 23 introduces the genetic design and fridge inventory in the SBOLInventory
traceability explanation. Slide 24 reuses those inputs and extends them through
OT-2 assembly to an assembled plasmid; both drawings share editable TikZ source. Complete APA entries cover 24 source records.

Slide 19 uses the complete four-panel Figure 2 from the presenter-supplied SimBOL
manuscript, with a matching manuscript citation and full APA entry.

Slides 17–18 progress from a reusable intracellular repressilator to a separate
community communication model. Slide 17 keeps the circuit and trajectories beside
short explanation boxes, with a transition below. Slide 18 places the paired
plots above matched condition/outcome boxes. The FENIX column on slide 16 carries
the caption “Biomolecular and collective computation.” Slide 27 introduces
GG Circuit with an editable conceptual workbench grounded in its pinned README;
the following slides shift by one. The four Sources pages cover 24 records.

## Software walkthrough — 2026-11-11

Slides 20–21 use complete Figures 1–2 from the presenter-supplied CellModeller2
internal manuscript. Slides 22–23 show the MicroSimulator lineage in the supplied
colony and device screenshots. The retained GG overview is slide 29; slides 30–38
show circuit, code, simulation, trajectories, characterization, data, Python and AI
interfaces, one screenshot per slide. The four Sources pages cover 25 records.
Earlier slide numbers in the revision history above refer to preceding deck editions.

## Image expansion — 2026-11-11

Slides 22–23 and 30–38 now omit explanatory captions and use the enlarged
6.9 cm screenshot body. Slide 39 uses the supplied SeqTrainer workflow; slide 40
uses Figure 1 from Kaplan et al. (2020) as published language-model scaling
context for ATCG-FM. The deck retains 57 pages and now cites 26 source records.

## Ecole and Quiver — 2026-11-11

Slides 41–43 introduce Ecole using the architecture, cropped training-loss panel
and generation-calibration figure from the historical Stage C / Ecoeus work.
Slides 44–46 explain Quiver, GFlowNet sampling and circuit portfolios. The deck
has 64 pages and 31 source records. A fifth Sources page keeps the references
readable. Ecole is the presenter-selected research name; the linked public
repository currently documents dataset production, while model code is owned
by ATCG-FM. All later slide numbers in earlier revision notes are historical.

## Neuromorphic and spatial computation — 2026-11-11

Slides 47–49 follow Quiver: the supplied neuromorphic-network artwork, KAN
Figure 0.1 and the SYNAPSE spatial-computation hypothesis. Slide 42 includes
the requested note about individual training steps below 1.85 bits per base.
There are 68 pages and 34 source records; a sixth Sources page documents the
new material. The SYNAPSE diagram compares matched networks in cytosol and a
synthetic membraneless organelle, with scaffold localization discussed in notes.

Ecole slide 41 now explains context carried across bounded attention windows,
contrasting linear stream-processing work at fixed dimensions with quadratic
global dense attention. Slide 43 uses the presenter’s optimistic ORF title.
The final source count is 35; the deck remains 68 pages.

Slide 43 now attributes coding-region prediction to Prodigal in metagenomic
mode, checked against the supplied Ecoeus paper. There are 36 source records.

Final slide 49 moves the hypothesis and matched-task text upward so both clear
the source citation. See the latest validation entry for the reviewed PDF hash.

## Closing sequence — 2026-11-11

After SYNAPSE (49), slide 50 repeats the platform pyramid from slide 14.
Slide 51 is the closing slide. The appendix starts immediately afterward:
slides 52–63 contain discussion backups, including the five former future-work
slides; slides 64–69 contain Sources. The earlier pyramid on slide 14 is retained.
Earlier revision notes retain historical slide numbers.

## Tool progression revision — 2026-11-12

Slide 15 maps Design → Model → Build → Test → Learn, with GG Circuit as a
planned integration platform and SYNAPSE, agriculture and therapeutics as
application directions. Tools follow that progression: Design (16–19),
Model (20–26), Build (27–30), Test (31), Learn (32–36), Platforms (37–46),
and applications (47–49). BOB appears in the learning overview; no new
implementation or result is claimed. ATCG-FM uses the existing project spelling.
The platform recap stays at 50, the former health/agriculture backup moves to
51, and the closing slide at 52 reads “Questions / Discussion”. Backups begin
at 53; Sources stay at 64–69. Earlier revision notes retain historical numbering.

## SynBioSuite and BOB revision — 2026-11-12

Standards is now slide 4. The colony-pattern and LOICA text boxes are on 5 and 7. SynBioSuite is 14, the revised workflow overview 16, and FENIX with chemicals 17. Dynamics slides follow at 18–19, before Quiver. BOB opens Learn at 33. Applications at 52 precede the recap at 53 and Questions / Discussion at 54. Backups begin at 55; Sources occupy 66–72, with 38 records. Earlier revision notes retain historical numbering.
