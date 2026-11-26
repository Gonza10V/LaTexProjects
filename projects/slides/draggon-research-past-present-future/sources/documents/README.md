# Sources

Reviewed 2026-11-08. Presenter PDFs remain at their original paths and are not redistributed: Bristol_Research_GV.pdf; Academic CV 2026v3; Bristol research and teaching statements. Public publication identifiers and repository URLs are in references.bib. Current local READMEs supersede stale public repository descriptions for implementation scope. Numerical validation is archived prior evidence, not freshly rerun for this deck. See claim-evidence.md.

Aesthetic revision: lab website https://draggonlab.org/ reviewed; publications page discovery was supplemented by the local website publication catalog and presenter-owned manuscript/thesis figure assets. The local catalog is a discovery aid, not a claim of fresh citation counts. Citation identities remain the primary-paper DOIs. Artwork source paths and checksums are in sources/images/research-artwork.json.

2026-11-10 revision: complete DOI metadata is archived in `crossref-metadata.json`.
LOICA author names were checked against PMC9127962, which takes precedence over
the renamed author in current DOI metadata. Publication years use the issue year
where a journal issue exists (Flapjack: 2021). The challenges slide adds Bultelle,
Casas and Kitney (2024), DOI 10.1049/enb2.12035. All 21 cited records have complete
APA entries on the four Sources pages. Image origins, hashes and panel crops
are recorded in `../images/research-artwork.json`.

Biosensor revision (2026-11-10): the presenter supplied
`/Users/gonzalovidal/Downloads/s41587-025-02622-y.pdf`, Chemla et al.,
“Hyperspectral reporters for long-distance and wide-area detection of gene expression
in living bacteria,” Nature Biotechnology 44(2), 258–268 (2026),
DOI 10.1038/s41587-025-02622-y. First published online 11 April 2025;
APA entries use the February 2026 issue year shown in the PDF. Figure 4 and its
caption are on PDF page 7 (journal page 264); the experimental context is on PDF
pages 6 and 8. Copyright: the authors, exclusive licence to Springer Nature America,
2025. The original PDF is retained at the supplied local path, not redistributed.
Requested figure excerpts are vector crops, with provenance and source checksum in
`../images/ebugs-figure4.json`. The author-supplied FENIX roadmap (including native
Python and Julia as aims) is presenter evidence rather than a released capability.

SimBOL Figure 2 revision (2026-11-10): source supplied at
`/Users/gonzalovidal/Downloads/SimBOL.pdf`, titled *SimBOL: A Modular Architecture
for Converting Standardized Genetic Circuit Designs to Multiple Simulation
Environments*, by Catalina Lorca B., Fernanda Lorca B., Gonzalo Vidal and Martín
Gutiérrez P. Figure 2 and its caption are on PDF page 14. Its four panels show a
YES-gate design, SBOL3 RDF/XML, intermediate JSON and a gro spatial simulation.
No publication date, journal or DOI is displayed in the supplied manuscript;
file creation metadata is not used as a publication date. APA entries therefore
use n.d. and identify it as a presenter-supplied manuscript. The original PDF is
not redistributed. Vector crop coordinates, source checksum and modifications
are in `../images/simbol-figure2.json`; the extraction script is in figures/source.

SBOL Visual images on slide 9: presenter-supplied files `sb5c00417_0002.png`
and `sb5c00417_0006.png` correspond to Figures 2 and 5 of Buecherl et al. (2025),
DOI 10.1021/acssynbio.5c00417. Captions and the analysis population were checked
against the coauthor-hosted primary-paper PDF:
https://carolusvitalis.com/assets/papers/a-decade-of-sbol-visual.pdf
and the community's primary analysis record:
https://sbolstandard.org/sbolv-10-years/ . Figure 5 considers eligible genetic-design
figures, with mandatory compliance and recommended best practices assessed on
that population. No causal explanation of the adoption trend is claimed.
Both PNGs are displayed whole, without recoloring or redrawing.

GG Circuit slide (2026-11-10): repository documentation reviewed through the
connected GitHub source at commit `22330fc45a47d4f98c461e2b65323c09ed23d53b`.
The pinned README snapshot is `GG-README.md`; source URLs, blob identifier,
snapshot checksum and claim-to-section mapping are in `gg-provenance.json`.
The slide describes documented editing, Python execution, AI assistance and
review/recovery functions. Its workbench drawing is original conceptual TikZ,
not an application screenshot. No GG application build or scientific benchmark
was executed. The FENIX slide's Python/Julia line has been removed at the
presenter's request and replaced by the biomolecular/collective caption.

## CellModeller2 internal manuscript

Michael Arpaia and Gonzalo Vidal. *CellModeller2: GPU-Accelerated Modeling of
Microbial Colonies and Fluid Flow in Microfluidic Device Geometries*. Undated
internal manuscript supplied by the presenter on 2026-11-11. Source:
`/Users/gonzalovidal/Downloads/internalpaper_cellmodeller2.pdf`. SHA-256:
`73bb7e2b0bfc9822cf0cb12a9df1b2408e9352bc991bdb6eaa7c52ba09330d6a`.
Figures 1 and 2 are on PDF pages 4 and 6. Original manuscript remains external;
figure reproduction is presenter-requested, with no broader license asserted.
The CellModeller 2 → MicroSimulator lineage is presenter-confirmed.

## Published scaling context

Kaplan, J., McCandlish, S., Henighan, T., Brown, T. B., Chess, B., Child, R.,
Gray, S., Radford, A., Wu, J., and Amodei, D. (2020). *Scaling laws for neural
language models*. arXiv:2001.08361v1. https://doi.org/10.48550/arXiv.2001.08361
Retrieved 2026-11-11 from https://arxiv.org/pdf/2001.08361. Figure 1 (PDF page 3)
is used as external language-model context, not ATCG-FM evaluation. Source PDF
is retained only in ignored build review material. License: arXiv non-exclusive
distribution license, https://arxiv.org/licenses/nonexclusive-distrib/1.0/; no
open reuse license is asserted. Exact source and figure checksums are recorded
in `../images/image-expansion-provenance.json`.

## Ecole and Quiver sources

Pinned README snapshots and SHA-256 hashes are recorded in
`ecole-quiver-repositories.json`. Ecole’s research name follows the presenter;
its current repository contract is dataset production, not neural-model
implementation. The historical Stage C evidence comes from the sibling
`titans-seqtrainer-stage-c` deck (C16 package and C19 review dated 2026-08-08).
GFlowNet mechanism: Bengio et al. (2023), JMLR 24(210), 1–55,
https://jmlr.org/papers/v24/22-0364.html. Animation attribution: Yoshua Bengio
(2022-03-05), https://yoshuabengio.org/en/blog/generative-flow-networks.
The image endpoint on that page is unavailable; the supplied GIF is retained
as the exact image source. No new training, simulation or generation was run.

## KAN and SYNAPSE sources

KAN: Liu et al. (2025), *KAN: Kolmogorov–Arnold Networks*, ICLR,
arXiv:2404.19756v5 (2025-02-09). Figure 0.1 is on PDF page 1; its complete
comparison table is extracted from the presenter-supplied local PDF.
SYNAPSE: *Engineering synthetic computing organelles in bacteria*, undated
BBSRC NIA five-year research concept supplied by the presenter. The original
DOCX stays external; its path, SHA-256 and task-relevant claims are recorded
in `synapse-source.json`. No funding award or demonstrated organelle benefit
is inferred. The schematic is original editable TikZ, not experimental data.

## Neural-memory context scaling

Behrouz, Zhong and Mirrokni (2025), *Titans: Learning to Memorize at Test Time*,
NeurIPS 38; primary publication and arXiv:2501.00663v1 Section 4.1 reviewed
2026-11-11. The local Stage C mathematical contract uses fixed 32-token segments
and four persistent tokens. Linear processing work in total sequence length
follows only while segment, model and neural-memory dimensions remain fixed.
The comparison is with global dense attention; the ability to carry compressed
history is an architectural mechanism, not a new long-context benchmark.

Prodigal attribution was checked against the supplied compiled Ecoeus paper
(snapshot 2026-08-08) and its methods source. Exact path and SHA-256 are in
`prodigal-stagec-evidence.json`. The method uses the same metagenomic policy
on reference and generated fragments. Heuristic ORF metrics remain distinct
from predicted gene calls; neither establishes biological function.

2026-11-12: BOB README and CITATION.cff are pinned to c3d0558d530cf925e4cd2626d8a585c9556a50e0. SynBioSuite uses the presenter-supplied unpublished draft and complete workflow image. File hashes, figure attribution and intended-successor boundary are recorded in synbiosuite-bob-provenance.json. The original draft remains external.
