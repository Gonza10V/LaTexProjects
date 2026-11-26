# Source and decision log

## Source audit, 11 October 2026

The following originals were read in place from `/Users/gonzalovidal/Gonzalo/Lecturer Bristol/SEMTM0003/` using text extraction; none were changed or copied into this repository.

| Source | Status | Material extracted for design |
|---|---|---|
| `SEMTM0003 Assessment 2025.pdf` | Reviewed, 2 pages | 50/30/10/10 structure; ACS article and SI limits; appendix and reflections; spelling/grammar-only AI wording. |
| `SEMTM0003 Mark Sheet PART I – Group project report.pdf` | Reviewed | Ia 10/30/10/20/20/10 criteria; Ib 30/30/20 listed categories; grade descriptors. |
| `SEMTM0003 Mark Sheet PART II – Personal reflection on project management and execution.pdf` | Reviewed | 40/20/20/20 reflection criteria. |
| `SEMTM0003 Mark Sheet PART III – Individual contribution to the project and teamwork.pdf` | Reviewed | 40/20/20/20 reflection criteria. |
| `Unit hand over and reflections (1).docx` | Reviewed | Level 7, 20 credits; Bristol group size, four-week schedule, dates, shared £7,500 allowance, Life Sciences lab, safety, procurement, support and lessons. |
| `Previous Projects SEMEM0003.docx` | Reviewed | Historical project topics and balance of wet lab, computation and impact. |
| `2425 Bristol group 1 report.pdf`; `2425 Bristol group 2 report.pdf` | Reviewed | Computational protein designs linked to expression/binding work; one report explicitly treats unconfirmed binding as a limitation. |
| `2425 Oxford group 1 report.pdf`; `2425 Oxford group 2 report.pdf` | Reviewed | Applied delivery/biomaterials framing, multi-assay comparison and commercial appendix approaches. |
| `2526 Bristol group 1 report.pdf`; `2526 Bristol group 2 report.pdf` | Reviewed | Two-construct wet-lab studies with computational design, expression difficulties, stage-specific translational discussion. |
| `2526 Oxford Group 1 report.pdf`; `2526 Oxford Group 2 report.pdf` | Reviewed | Screening plus quantitative/omics evidence, explicit sample-size and translation limitations. |
| `SEMTM0003_RNA_Sensor_Staff_Project_Specification_2026-27.docx` | Absent (optional prior draft) | No content inferred. |

The reports illustrate attainable article-plus-appendix scope and the value of acknowledging failed or partial experiments. They are examples of prior student work, not evidence that a new PVY circuit will function or that their commercial claims are verified. No prior text or results have been reused.

## Evidence priority and current decisions

1. **Official rules:** preserve the 2025 assessment and marking sheets pending signed 2026/27 confirmation. Gonzalo Vidal selected the “2025 rules carry forward” option in this session. The handover says an assessment brief should already be fixed for 2026/27, while this folder contains no 2026/27 approved brief: the new project-specific text therefore remains a draft for unit-director sign-off.
2. **Dates and operations:** use the handover's 26–27 October retreat, 19 November 13:30–16:30 preparation, December TBC, two induction days in w/c 11 January, 18 January start and 16 February submission. The stated 12 February end is the end of the four-week block inferred from the start and user specification; confirm it with the unit director.
3. **Scientific design:** use the current task specification: one non-infectious PVY-derived 500–1,000 nt target with three distinct recognition sites; CIDAR J23116/J23106/J23100 AB promoters × three site-specific BC toehold/RBS parts × two reporters, assembled and measured in DH5α; IPTG-inducible intracellular target; 12–24-hour OD/fluorescence core; cell-free optional; selected-sample Oxford Nanopore-compatible RNA sequencing with normalised read counts as the RNA measurement, alongside selected partner-supported DNA clone validation.
4. **No invented values:** target accession/sequence, final part sequences, compatible trigger plasmid, LacI/IPTG range and assembled junctions, prices, supplier quotes and performance remain unresolved until selected and verified. Site labels high/intermediate/low are predictions. No facility or GMM approval is claimed.
5. **Assessment mapping:** Part Ib sheet prints “out of 100” but its three visible categories sum to 80. Staff must clarify scoring; this package preserves the printed categories and 30% component weight.
6. **AI policy:** restrictive 2025 text retained until 2026/27 policy confirmation. Scientific design software use requires unit guidance; no student authorship by generative AI is recommended.
7. **Toolchain:** repository Tectonic wrapper reports 0.17.0; Biber is unavailable. The separate paper-style handoff uses a manual LaTeX bibliography with a parallel verified BibTeX resource. No environment repair or installation was performed.

## External verification and remaining scientific gates

Primary publisher/PubMed records confirm the cited Green, Robson–Green, Heo, Morey, Angenent-Mari, Weber, Pollak, Piorino, Vidal, Yáñez Feliú, Bustin and other papers via DOI links in the bibliography. [Arce et al.](https://doi.org/10.3389/fbioe.2021.727584) already demonstrate PVY-directed cell-free sensing, so novelty is not described as first PVY recognition. [Robson and Green](https://doi.org/10.1093/nar/gkag097) motivate long-target site analysis. The [CIDAR kit inventory](https://www.addgene.org/kits/densmore-cidar-moclo/) lists the three AB promoter parts, BC RBS position and B0015 DE part. [Iverson et al.](https://doi.org/10.1021/acssynbio.5b00124) describe CIDAR MoClo. [Greco et al.](https://doi.org/10.1038/s41467-026-77605-x) demonstrate semi-automated liquid handling and multiplexed Nanopore DNA sequencing, not bacterial RNA sequencing. [EPI2ME documentation](https://epi2me.nanoporetech.com/epi2me-docs/workflows/wf-clone-validation/) supports clone analysis, not local access or performance.

**Approvals/gates before publication or order:** unit director signs assessment rules, dates and AI policy; staff resolve Part Ib arithmetic; Vidal approves target reference and biosafety scope; lab staff confirm DH5α reference performance, LacI/IPTG control, plasmid compatibility and CIDAR fusion-site junctions; teaching lab confirms capacity and demonstrator rota; procurement confirms the RNA project's share of shared funds and quotes; sequencing facility confirms DNA and RNA access, chemistry, sample needs and turnaround. If the RNA-sequencing gate fails, revise the student brief to a fluorescence-only project with narrower mechanistic claims; do not silently restore RT-qPCR.

## Revision decision, 12 October 2026

On 12 October, Gonzalo Vidal replaced RT-qPCR with Oxford Nanopore-compatible RNA sequencing and normalised read counts for a selected, matched subset. This requires a committed bacterial-RNA library pilot before publication, and counts must not be called absolute molecules per cell. Earlier, Gonzalo Vidal directed use of the CIDAR MoClo kit and DH5α for both construction and expression; lab-prepared competent DH5α; J23116/J23106/J23100 sensor promoters; ordered toehold/RBS BC parts; 12–24-hour OD/fluorescence measurements; optional cell-free translation work; and a partner-supported Oxford Nanopore module. This supersedes the earlier T7/BL21-AI and required cell-free assumptions. The Bristol automation paper provides a DNA sequencing precedent only. Staff must verify the exact kit overhangs and assembled RNA, compatible trigger origin/marker and LacI control, plus separate RNA library feasibility.

## Document build and inspection evidence

The revised LaTeX handoff built with `./scripts/build-project.sh paper semtm0003-rna-sensor-handoff` using pinned Tectonic 0.17.0; `./scripts/check-latex-log.sh` passed. The resulting three-page PDF was rasterised with Ghostscript and all pages were visually inspected for clipping and legibility. No TeX errors, unresolved references or overfull boxes were present. Final PDF SHA-256 after the RNA-sequencing revision: `7a62d81e0481d444c22abaf2acf055935890bed6a69312b440677bb4153e4e9f`. All three pages were rasterised and visually inspected again; the log checker passed. The attempted 10-point class build could not access uncached `size10.clo` under the network-restricted environment; the final PDF uses the cached 11-point class and required no installation or toolchain change.
