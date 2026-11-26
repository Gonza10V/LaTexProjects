# SEMTM0003 — Innovation in Engineering Biology
## Sequence-to-Signal: programmable RNA biosensors for long viral RNA recognition

**Level 7 · 20 credits · Bristol genetic engineering group project · 2026/27**  
**Project lead:** Gonzalo Vidal. **Unit coordination:** Jessica Cross and Gonzalo Vidal.  
**Status:** draft for unit-director approval. Dates and the 2026/27 assessment and AI policies must be confirmed before release.

## The challenge

Potato virus Y (PVY) is a positive-sense RNA virus relevant to potato production and seed quality. RNA toehold switches offer a programmable way to link recognition of a chosen RNA sequence to translation of a reporter. A short complementary sequence may activate a switch in isolation yet perform differently when embedded in a longer, folded transcript. Prior work has already demonstrated PVY-directed toehold sensing in a cell-free system; this project asks a different question about **site context and dynamic behaviour** in an engineered circuit [1–4].

Your group will investigate a **non-infectious synthetic RNA fragment**, provisionally 500–1,000 nucleotides, representing a documented region of PVY. The sequence and biosafety assessment will be agreed before procurement. No infectious PVY, full infectious genome or plant-derived infected material is part of this project. In the core experiment the target RNA will be **transcribed inside approved laboratory *E. coli* DH5α**. Adding purified RNA to the culture medium is not a substitute for intracellular expression. Cell-free testing with supplied RNA is an optional extension toward point-of-use testing.

**Research question:** How do predicted target accessibility, sensor transcriptional strength and reporter identity influence sensitivity, dynamic range and temporal response when three sensors recognise distinct sites in the same long RNA?

**Modelling question:** Can a model informed by selected-sample RNA sequencing counts, promoter behaviour and reporter maturation predict fluorescence dynamics under conditions held back from fitting?

A starting hypothesis is that the three sites will show different activation dynamics because sequence context and RNA structure alter recognition. Predicted accessibility is a hypothesis, not an established property. You should state and refine your own testable predictions, including what observations would challenge them.

## What you will design

The proposed system has two connected modules:

1. **Target generator:** a separately inducible promoter transcribes one synthetic PVY-derived long RNA containing three spatially distinct recognition windows, provisionally labelled A (higher predicted accessibility), B (intermediate) and C (lower). Each window has a different cognate switch.
2. **Sensor:** `CIDAR constitutive promoter → complete toehold/RBS part → fluorescent reporter → B0015 terminator`. Use the CIDAR MoClo J23116, J23106 and J23100 promoters as lower, intermediate and higher **expected** expression choices. Three promoters × three target sites × sfGFP or mScarlet give **18 proposed sensor constructs**. These strength labels are hypotheses in DH5α. Reporter coding sequence can affect switch folding at the junction, so the reporter change is a design variable, not a simple colour substitution.

The full library is a design and prioritisation framework. Experimental work may focus on a justified subset if build or assay capacity is limiting. A minimum useful subset is all three sites at one promoter strength with both reporters: six sequence-verified sensors. Extra variation in intrinsic switch strength is future work. Staff will confirm DH5α expression, compatible sensor and trigger plasmids, IPTG control of the trigger, and transcription termination before DNA ordering.

## Design–Build–Test–Learn work

**Design.** Document the chosen reference and sequence provenance; compare relevant PVY variants and possible non-target similarities. Tile candidate recognition windows. Use Toehold-VISTA to prioritise long-target designs; ViennaRNA/RNAplfold to compare local seed and broader-site accessibility; IntaRNA to examine accessibility-aware RNA–RNA interactions; NUPACK to inspect complete sensor OFF-state and candidate complexes; Biopython to make sequence mapping reproducible; and SBOL3/pySBOL3, if available and approved, to represent parts and design provenance. Report where predictions disagree and why your final choices remain testable. Software predictions are not experimental evidence [3,5].

**Build.** Use the CIDAR MoClo kit to assemble sensor plasmids in DH5α. Design each ordered toehold as a complete RBS-position **BC part**, with the kit's verified RBS-flanking fusion sites; do not add a second ordinary RBS. Check the final assembled transcript, including fusion-site scars, the promoter–toehold boundary and the toehold–sfGFP or –mScarlet coding junction. Screen clones, purify plasmids and compare whole-plasmid sequencing reads or consensus with the intended design. Record a clear accept/rework decision for each sample. Selected Oxford Nanopore EPI2ME clone validation is a proposed partner-supported route, subject to facility access [6,8].

**Test.** Compare, for selected switches, no target, cognate short trigger, the longer RNA containing that site and non-cognate or unrelated RNA. Short and long triggers must be produced by compatible intracellular expression arrangements in DH5α. Measure optical density (OD) and sfGFP or mScarlet fluorescence over a **12–24-hour** time course after induction, using a documented sampling interval and reader settings. Include blanks, reporter and inducer controls, independent biological replicates, calibration where available and a stated normalisation method. Fluorescence in arbitrary units from the two reporters is not directly comparable as protein concentration: spectral response and maturation differ. For a **selected, matched subset** of conditions and time points, preserve bacterial RNA for Oxford Nanopore-compatible RNA sequencing. Analyse reads assigned to the long target and reporter transcripts, the coverage of all three recognition sites, and evidence of truncated molecules. State library preparation, depth, mapping, background, spike-in or other normalisation, biological replication and uncertainty. RNA sequencing measures harvested samples, not a continuous live-cell trace; normalised read counts are relative evidence of abundance, not unbiased absolute molecules per cell [7,10]. The staff team must confirm a bacterial-RNA library method and partner-lab capacity before this work is promised.

**Learn and iterate.** Analyse background leakage, ON/OFF ratio, response delay, dynamic range, apparent inducer sensitivity, growth effects and uncertainty. Fit a small dynamical model that connects inducer, RNA production and loss, RNA-dependent activation, translation, fluorescent-protein maturation and growth dilution. Use sparse, normalised RNA read counts to challenge the model at sampled times; do not interpret them as continuous or absolute RNA trajectories. Ask whether the model predicts held-out conditions or constructs. A fitted curve alone is not a molecular explanation. Identify one observed limitation, propose a second-generation change and, if time allows, test it. Negative outcomes can support a strong report when controls, uncertainty and alternatives are analysed carefully.

## Organisation and milestones

| When | Project decision and expected evidence |
|---|---|
| 26–27 October 2026 retreat | Meet the group, discuss the biological challenge, roles, initial reading and decision log. |
| 19 November 2026, 13:30–16:30 | Preparation session: propose sequence-selection criteria, assay controls and computational/experimental workstreams. |
| December 2026, session TBC | Design review and procurement decisions with staff. |
| Week commencing 11 January 2027 | Two reserved days for approved inductions and risk assessment before practical work. |
| Week 1, from 18 January | State hypotheses; document target, site and circuit designs; begin assembly; agree plate and data plans. |
| Week 2 | Verify clones and a reference sensor; decide full-library versus prioritised subset. |
| Week 3 | Run replicated 12–24-hour OD/fluorescence screens, preserve selected matched RNA samples for Nanopore sequencing and begin model fitting. |
| Week 4, ending 12 February | Test selected follow-up, compare predictions with data and prepare the assessed work. |
| 16 February 2027 | Provisional assessment submission deadline through Blackboard. |

The unit director will confirm all dates before publication. Laboratory access, supervision and facility bookings may require a revised daily sequence. Work should be organised so biological and computational contributors can make substantive contributions from the first week.

## Assessment and submission

The following structure and limits carry forward from the **2025 SEMTM0003 assessment**, pending 2026/27 sign-off. Submit through Blackboard as instructed by the unit team. The group produces one Part I report; Parts II and III are individual.

| Component | Weight | Official limit and purpose |
|---|---:|---|
| **Part Ia — scientific group report** | 50% | “maximum of 4 pages (+ up to 6 figures/display items + references)”; ACS *Synthetic Biology* research-article style, with title, abstract, introduction, material and methods, results and discussion. Optional Supporting Information: “maximum 2 pages (+ up to 6 figures/display items + references)” to document and support findings. |
| **Part Ib — impact and commercialisation appendix** | 30% | Maximum 3 pages. Explain objectives and outcomes, potential scientific, societal, environmental or technological impact, viable opportunities, applications, barriers and evidence-supported arguments. |
| **Part II — personal reflection on project management and execution** | 10% | Individual, maximum 1 page. Analyse time, tasks, resources, decisions, challenges, outcomes and lessons for future projects. |
| **Part III — personal reflection on individual contribution and teamwork** | 10% | Individual, maximum 1 page. Evaluate your responsibilities, milestones, collaboration, communication, challenges and learning. |

The scientific report should contain a critical literature review and hypothesis, reproducible methods for work actually performed, quantitative experimental **and** computational results, appropriate analysis and statistical treatment, and conclusions proportionate to the evidence. Methods and results can include controlled failures. Do not claim a full 18-construct experiment or RNA sequencing if these were not completed. The appendix should distinguish the **core intracellular synthetic-RNA demonstration** from an optional cell-free proof of principle, a plant-sample diagnostic prototype and eventual point-of-use deployment. Cell-free reactions have a substantial per-reaction cost, so evaluate whether they would materially advance translation before proposing them. Compare the proposed route critically with RT-PCR, ELISA and other nucleic-acid detection platforms on validation, specificity, sensitivity, sample preparation, cost, users, intellectual property and environmental implications. The project’s laboratory outputs and design records support the report; they are **not additional assessed submissions**.

## Safety, scientific integrity and reading

Practical work requires the current institutional biological safety assessment, COSHH review where appropriate, inductions, supervision and approved waste routes. Use only the approved non-pathogenic *E. coli* strains and non-infectious synthetic material specified by staff. Record actual sample identities, failed tests and deviations. Do not present predicted accessibility, sequencing status or commercial performance as measured fact.

The 2025 assignment states: “You may only use tools such as spelling and grammar checkers in this assignment, and their use should be limited to corrections of your own work rather than substantial re-writes or extended contributions.” This restriction is retained until staff confirm the 2026/27 policy. Do not use generative AI to write assessed reports, reflections, conclusions or analyses. Discipline-specific sequence analysis and modelling software must be used under the current unit policy and acknowledged as required.

**Initial reading:** Green et al. on toehold architecture [1]; Arce et al. on PVY cell-free sensing [2]; Robson and Green on long-target design [3]; Heo et al. on long mRNA accessibility [4]; Iverson et al. on CIDAR MoClo [9]; Guo et al. on bacterial direct RNA preparation [7]; the bacterial transcriptome study [10]. The annotated bibliography and software links are in `../resources/Annotated_Bibliography.md`.

**Selected references:** [1] Green et al., *Cell* (2014), doi:10.1016/j.cell.2014.10.002. [2] Arce et al., *Frontiers in Bioengineering and Biotechnology* (2021), doi:10.3389/fbioe.2021.727584. [3] Robson and Green, *Nucleic Acids Research* (2026), doi:10.1093/nar/gkag097. [4] Heo et al., *Life* (2021), doi:10.3390/life11111280. [5] Angenent-Mari et al., *Nature Communications* (2020), doi:10.1038/s41467-020-18677-1. [6] Oxford Nanopore Technologies, EPI2ME `wf-clone-validation` documentation. [7] Guo et al., *STAR Protocols* (2026), doi:10.1016/j.xpro.2025.104279. [8] Greco et al., *Nature Communications* (2026), doi:10.1038/s41467-026-77605-x. [9] Iverson et al., *ACS Synthetic Biology* (2016), doi:10.1021/acssynbio.5b00124. [10] Tan et al., “Analysis of bacterial transcriptome and epitranscriptome using nanopore direct RNA sequencing”, *Nucleic Acids Research* (2024), doi:10.1093/nar/gkae601.
