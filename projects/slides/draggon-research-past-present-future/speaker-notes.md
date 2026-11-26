# Speaker notes

## 1. AI-aided biodesign platforms for programming biological systems

Welcome. My research connects biochemistry, synthetic biology and computer science. Today I will explain how my previous work led to the DRAGGON Lab programme, what we are developing now, and the experiments and collaborations needed to make the longer-term vision credible.

## 2. Engineering biology needs shared foundations

Engineering biology is still developing shared standards, interoperable software tools, comparable measurements and calibration. These foundations let a community exchange designs, compare results and build on one another’s work.

## 3. Four places shaped one research programme

Mention early work in mitochondrial biology and agricultural remote sensing, followed by synthetic biology and automation with Tim Rudge. At Newcastle the focus became genetic-network design and characterization. Work with Chris Myers at Colorado expanded this into distributed standards-enabled workflows. Bristol brings these strands together.

## 4. Standards turn drawings into reusable designs

Use Buecherl and colleagues’ SBOL Visual Figures 2 and 5, supplied by the presenter. Figure 2 demonstrates that core glyph geometry, rather than color or drawing style, carries meaning; handwritten and computer-generated diagrams can communicate the same genetic design. Figure 5 reports compliance and recommended-best-practice adherence among SBOL Visual-relevant genetic diagrams in ACS Synthetic Biology, 2012–2023. The denominator is eligible genetic-design figures, not every image in the journal. Both criteria were evaluated on the same relevant figure population; mandatory compliance and recommended best practices are distinct. The trend is descriptive and does not establish why adoption changed. Credit the community authors and avoid claiming ownership of the standard.

## 5. Colony growth can turn time into spatial patterns

Explain the distinction between intracellular oscillation and a pattern observed across a growing colony. Cells experience different growth contexts; dilution couples these contexts to circuit dynamics. This is a theoretical and computational result, not a new experimental validation. It motivates the need to connect molecular models with spatial environments. Mechanical constraints from cell contacts and substrate drag create spatial growth differences. Growth-dependent protein dilution changes oscillator periods and produces travelling waves in this model; the box does not claim that mechanical constraints alone universally create waves.

## 6. Inference recovers dynamics from noisy measurements

Raw fluorescence is not itself an expression rate. Biomass and fluorescence measurements are interpreted through a forward model and regularized inverse estimation. The paper compared reconstruction methods on simulated data and applied the method to a multi-reporter library. Avoid treating measured fluorescence, inferred expression and concentration as interchangeable. Both complete published figures are shown: Figure 2 growth-rate reconstruction and Figure 3 expression-rate reconstruction, including accurate and inaccurate examples. Layout: complete figures side by side across the top, Growth and Expression boxes underneath.

## 7. LOICA connects models, designs and experiments

Introduce LOICA, Logical Operators for Integrated Cell Algorithms. Its contribution was bringing a programmatic design abstraction together with models and experimental data. This is the published foundation for the newer Fenix direction; do not attribute new successor capabilities to the original paper. The aim is to code biological behaviours as composable genetic networks.

## 8. LOICA turns code into networks and simulations

Follow published LOICA Figure 2A–B (code), 2C–D (network graph and SBOL representation), and Figure 3A–B (deterministic ODE and stochastic SSA simulations). These are simulated results from the same genetic-network design, not biological validation.

## 9. Shared evidence makes experiments reusable

Flapjack established data management and analysis for genetic-circuit characterization. The Experimental Data Connector, XDC, addressed capture of measurements and context. Our later FAIR workflow connects representations across the cycle. FAIR means findable, accessible, interoperable and reusable. These are collaborative outputs; credit the teams.

## 10. EBUGS biosensors turn chemical signals into remote readouts

Engineering Biology for Underwater and Ground Sensors (EBUGS): a partner biosensor output. Chemla and colleagues couple chemical sensors to hyperspectral reporters. Figure 4a–d shows Pseudomonas putida with a pC-HSL sensor and biliverdin reporter; e–g shows Rubrivivax gelatinosus with bacteriochlorophyll a and a 3OH-C14-HSL sensor. The UAV readout in f is from 54 m. This is the partner team’s publication; my CU role concerns workflow infrastructure, data integration and coordination.

## 11. Hyperspectral imaging reads biosensors outdoors

Figure 4h shows an outdoor, contained chemical-sensing proof of concept at 90 m over approximately 4,000 square metres, using a building-mounted camera. Panel i compares the mean classification scores in induced and control containers (reported 12-fold signal). Panel j compares the classification-score AUROC (0.99) to an 865-nm absorbance baseline (0.23) within the same scene. The bacterial cultures were sprayed onto sand after a signal-containing disk or control disk was buried; imaging followed 36 h later. Distinguish this contained experiment from unrestricted environmental deployment.

## 12. CHARMME extends engineering to unfamiliar microbes

Expand the acronym once, then focus on the scientific problem: engineering organisms outside familiar laboratory contexts. The platform has to connect strain information, designs, experiments and models across institutions. This experience motivates the lab’s broader interest in community and host-associated systems. Distinguish project ambitions from demonstrated outcomes. Presenter-supplied group photograph replaces the conceptual consortium diagram. No on-slide citation: the project-page and CV references were removed at the presenter’s request.

## 13. Mentoring strengthens the research infrastructure

Describe Google Summer of Code as Google-supported open-source mentoring through the community, not employment at Google. Connect these projects to the same research infrastructure. My approach is to introduce the technology stack, scope a useful question, and help students become independent contributors. Credit co-mentors; do not claim a completion outcome for the 2026 project without a final report. Harsh Sharma and Sai Wong share the 2025 marker.

## 14. SynBioSuite connects tools through a shared study

Introduce the draft manuscript’s SynBioSuite2 under the supplied SynBioSuite branding. Follow the complete workflow image, including all stage labels and the standards legend: resources via Excel-SBOL, design via SBOLCanvas, modelling via iBioSim, sequence annotation after build via SeqImprove, Test via XDC and Learn via Flapjack. SynBioHub connects the study artifacts. This is the supplied unpublished manuscript, not a newly accepted publication. The figure depicts its named workflow; do not substitute BOB or imply that every newer DRAGGON tool is integrated into SynBioSuite.

## 15. Five research directions share one platform

Introduce the five research areas as an architecture with dependencies, not five unrelated projects. Standards and experimental workflows provide evidence; models use that evidence; network engineering tests what those models allow us to design. The long-term aim is useful technologies for people and the planet.

## 16. Design, model, build, test and learn on one platform

Walk through Design, Model, Build, Test and Learn in that order. Design uses Fenix and Quiver; Model uses LOICA 2, SimBOL and MicroSimulator; Build links SBOLInventory to BuildCompiler; Test captures measurements with XDC and characterizes them with Flapjack; Learn groups BOB, SeqTrainer, ATCG-FM and Ecole. BOB is included as the presenter-requested learning tool without claiming new results or an implemented interface. The project spelling ATCG-FM follows the existing repository and evidence. GG Circuit is the intended platform for integrating many of these tools. The arrows express the planned programme, not completed end-to-end integration. SYNAPSE, agriculture and therapeutics are application directions, not validated products. The tool sections walk through this ecosystem, with the LOICA dynamics examples directly after its roadmap. The standards slide precedes the earlier research examples. The workflow overview has matching downward branches to Platforms and Applications, plus the Platforms-to-Applications arrow; these are planned integration and application directions.

## 17. From cellular circuits to distributed biomolecular computation

LOICA included computation within a single cell across different experimental contexts. LOICA 2 aimed to distribute computation across interacting cells and microbial communities. FENIX now aims to support biomolecular computation with DNA, RNA, proteins and chemicals, both within cells and distributed across communities. Its caption is “Biomolecular and collective computation,” matching the explanatory captions beneath the LOICA columns. These FENIX capabilities are intended directions, not a claim of a completed release. This roadmap description was supplied by the presenter; current historical artifacts retain their LOICA 2 identity. The presenter-supplied transparent FENIX logotype is scaled to match the LOICA birds.

## 18. One circuit can be reused across growth conditions

Start with feedback within one cell: LacI, TetR and CI form the repressilator in one strain. The same circuit definition is reused in independent simulations with no growth (mu = 0) and specific growth mu = 0.6 per minute. Both plotted conditions oscillate; the figure reports expected counts per cell over 10 minutes. Keep the diagram and trajectories together on the left, with the fixed design and changed growth condition explained on the right. Each run owns its initial state; do not treat implementation state ownership as a biological finding. Close with the full-width bridge: from regulation within one cell to communication between cells. The following slide introduces a different community model, not a matched comparison against this intracellular repressilator.

## 19. In a community model, disabling one link stops oscillations

Now ask what happens when feedback depends on signals between strains. Read the full-width plots from left to right, then the explanation boxes immediately below the corresponding panels. The comparison axis is synthase count per cell over the same 0–60 minute window in a three-strain community model. With all three communication links active, the displayed trajectories sustain oscillations; with strain 1 secretion disabled, the trajectories approach a steady state after a transient. These conditions and outcomes have the same roles in both boxes. The three channels are abstract and assumed orthogonal. These are illustrative simulations, not biological validation, proof of synchronization or an established limit cycle. The different models, species and time windows on slides 18 and 19 make their relationship a conceptual progression, not a quantitative comparison between single-cell and community performance.

## 20. Quiver turns a target response into candidate circuits

Quiver documentation at 5398290b2b191ba573ec9cbe255641680036a4c6 describes a constructive GFlowNet for circuit portfolios. The diagram is conceptual: specify behavior, build permitted circuits, evaluate simulation reward and sample distinct candidates. Characterized parts can preserve component identity; the current Cello examples are repressor cascades. We did not execute Quiver or establish experimental success for this deck.

## 21. GFlowNets learn how to sample many rewarding designs

Generative Flow Network is expanded on the slide. The supplied GIF is a generic state-space illustration: a circle represents a partial construction state, an edge an action and a square a finished object. This graph is the space of possible designs, not the gene-regulatory graph inside one candidate. A trained policy aims to sample terminal objects approximately in proportion to a positive reward. Finite training does not guarantee exact proportionality or full coverage. Frame 167 is used in the PDF; all 334 GIF frames remain in the archived original. The matching illustration is credited to Yoshua Bengio’s 2022 explanation; the linked image endpoint now returns 404, so the user-supplied bytes are the direct source. The JMLR foundations paper supports the mechanism.

## 22. Quiver carries a diverse portfolio into build and test

Quiver’s documented score combines behavioral robustness under parameter perturbations with an expression-burden discount. The drawing uses illustrative one-, two- and three-gate cascades to show structural diversity, not generated or experimentally tested circuits. The target is a portfolio suitable for further evaluation. LOICA and SBOL preserve the connection to build and measurement; wet-lab success needs its own evidence.

## 23. Explicit translation connects simulation contexts

Figure 2 of the supplied SimBOL manuscript demonstrates a YES-gate example. Panel 1 shows LacI/IPTG regulation and RFP expression; panel 2 shows the SBOL3 RDF/XML representation; panel 3 shows the intermediate JSON bridge; panel 4 shows a gro agent-based spatial simulation of RFP expression in a bacterial colony. These are design representations and simulation outputs, not experimental biological validation or proof of numerical equivalence across all simulators. The authors are Catalina Lorca B., Fernanda Lorca B., Gonzalo Vidal and Martín Gutiérrez P. No publication date/journal/DOI is shown in the supplied manuscript, so the citation is undated and explicitly labelled as a manuscript. Credit the Lorca and Gutiérrez collaborators.

## 24. Physical context shapes cellular behaviour

Figure 1 from the Arpaia and Vidal internal manuscript shows how one device specification supplies cell-confining surfaces, molecular-transport voxels and flow boundaries. Explain the presenter-confirmed evolution from CellModeller 2 to MicroSimulator. The manuscript evaluates CellModeller2 version 0.1.0; CPU and Metal have numerical evidence, while CUDA was compiled but not numerically evaluated. No speed comparison is established.

## 25. Measured flow and simulated colony effects

Figure 2a compares a calculation with digitized published micro-PIV directions: median angular difference 5.9 degrees over 467 vectors in the central 100 × 100 micrometre region. This tests flow direction, not biological calibration. Panels b and c show empty-device flow and a simulated change due to cell resistance; they are not experimental before/after measurements. The colony example uses tutorial parameters, seed 7 and 250 steps of 0.02. Units for the colony flow panels use model time.

## 26. MicroSimulator: inspect a growing colony

Colony viewer; the screenshot retains the earlier CellModeller2 name. Presenter-supplied screenshot (Image #1); displayed unchanged and enlarged, with the on-slide explanatory caption removed at the presenter’s request. Treat the visible interface as demonstration evidence, not a performance or biological validation result.

## 27. MicroSimulator: place cells in a device

Device geometry and colony view from the CellModeller 2 → MicroSimulator lineage. Presenter-supplied screenshot (Image #2); displayed unchanged and enlarged, with the on-slide explanatory caption removed at the presenter’s request. Treat the visible interface as demonstration evidence, not a performance or biological validation result.

## 28. A facility catalog makes laboratory context explicit

This is broader than an inventory spreadsheet. A facility profile can describe where equipment and materials are, what operations equipment offers, and how qualified those capabilities are. A public equipment listing is a described capability, not proof that a particular automation system can operate it. Scheduling and constraint solving remain consumer responsibilities.

## 29. Traceability links designs, materials and evidence

Introduce the genetic design and fridge inventory before discussing build planning. The shared illustration shows promoter, ribosome-binding site (RBS), coding sequence (CDS) and terminator identities on both the design and the physical DNA stocks. A design is information; a material lot is a physical instance; a run records an activity. Recording a relationship does not execute a protocol. SBOLInventory provides a profile for this evidence graph, while workflow systems must preserve reviewed asset bindings and record actual use.

## 30. BuildCompiler turns a design into a build strategy

Follow a conceptual build from an input gene containing promoter, ribosome-binding site (RBS), coding sequence (CDS) and terminator, through identified DNA stocks in the fridge, a reviewed OT-2 assembly plan, and an assembled plasmid containing the insert and a backbone. Start with the same genetic design and fridge inventory introduced on slide 29, then extend the diagram to OT-2 assembly and the plasmid product. The shared input drawing keeps the available-parts context visually continuous. All objects are editable vector Beamer/TikZ schematics; this is not a report of a newly executed robot run. BuildCompiler compiles design and inventory information into reviewed artifacts; physical execution and experimental success are separate evidence levels. Component identity is consistent across input DNA, fridge stocks and product: promoter purple, RBS orange, CDS green, terminator dark purple. The plasmid uses matching promoter, RBS, CDS and terminator glyphs along its upper curve, rather than plain colored arcs. The product CDS retains the input block-arrow silhouette with a curved body and an unflared arrowhead. The final CDS retains the input arrow’s straight tail, pointed head and proportions; only the top and bottom body edges are curved.

## 31. Build planning resolves material dependencies

Follow a conceptual multi-part assembly through inventory reuse, missing dependencies and a reviewed plan. Native protocol compilation supports assembly, transformation and plating. A generated protocol, a simulated protocol and a physically successful assembly are three distinct evidence levels. This slide illustrates the workflow rather than reporting a new robot run.

## 32. Interpretable measurements guide the next design

Return to the characterization work. The new infrastructure should preserve the context needed to interpret measurements, not merely upload a data table. A learning loop must retain calibration, units, strain, protocol and conditions. This is where reproducible data infrastructure becomes a scientific enabler.

## 33. BOB links characterization data to biological designs

BOB expands to Biological Omnimodal Bank and is intended to succeed Flapjack in this research programme, as specified by the presenter. The pinned repository README and CITATION.cff document BOB 1.0.0: plate-reader import, unchanged raw files identified by SHA-256, sample context and SBOL designs linked through SynBioHub, five analysis workflows with selected control wells, versioned publication and export as SBOL 2.3, ISA-JSON and RO-Crate. Flow cytometry, omics and microscopy are roadmap work. This is a conceptual diagram of documented capabilities, not a newly executed BOB analysis; no SBOL 3 interoperability or performance improvement is asserted.

## 34. Standardized designs support learnable datasets

Explain SeqTrainer as a domain toolkit complementary to PyTorch and Keras. Dataset construction defines which biological question can be answered. The presenter-supplied workflow figure links transcription start site (TSS) selection, barcoded expression measurements, SBOL, SynBioHub and SeqTrainer. Explain how graph structure and sequence can provide different information. The illustration is workflow context, not a newly executed experiment. Do not imply that all optional framework integrations are complete or that a toolkit feature establishes improved prediction.

## 35. Biological models need evidence for a defined task

Figure 1 from Kaplan et al. (2020), Scaling Laws for Neural Language Models, shows published test-loss scaling with training compute, dataset tokens and non-embedding parameters. These are language-model experiments, not ATCG-FM measurements or a fitted genomic scaling law. The figure retains all axes and the PF-days compute unit. Distinguish ATCG-FM’s research infrastructure from a validated foundation-model result. The older TITANS deck contains training and generation diagnostics with different evidence types; do not compare training loss with held-out predictive scores. Ouroboros and KaiTen provide related emerging prediction directions, rather than a claim of completed universal models.

## 36. Ecole combines attention with adaptive neural memory

Ecole is the presenter-selected final research name for the Stage C / Ecoeus line. The public Ecole repository at 09aecc9a189c8ec185cf596dc0402e7ebae33beb owns dataset production, while ATCG-FM owns model code and training. This historical compact-model (C16) schematic has width 128, four blocks and four attention heads. Larger-model C19 has width 256, twelve blocks and eight heads; the dimensions in this illustration do not describe it. Persistent parameters are shared learned knowledge; fast memory adapts locally to a stream. The drawing describes architecture, not evidence that memory beats a matched no-memory model. The context comparison on this slide is architectural: for total sequence length L, full dense self-attention performs quadratic pairwise work, O(L²). Ecole’s bounded attention segments and fixed-size neural memory perform O(L) total stream-processing work when segment length, persistent/retrieved context sizes, model width and memory-update dimensions are fixed. In the compact configuration C=32 and p=4, attention acts on p+2C context vectors per segment; with L/C segments its attention work is O((L/C)(p+2C)²), plus linear fixed-size retrieval/update work. Earlier DNA can influence later predictions through compressed fast state beyond the local attention window. This is not an expanded all-token attention matrix, a claim of lossless recall, or a new Ecole long-context benchmark. Compare against global dense attention, since some Transformer variants already have linear or sparse attention. Training-memory usage and wall-clock speed are separate questions. The Titans primary paper supports the architecture; the scaling statement is a deduction for the fixed-dimension Stage C contract.

## 37. Ecole learns structure in a bacterial training stream

Only panel a from the historical C19 cumulative learning-dynamics figure is shown; axes, units and legend are retained. C19 denotes the larger 12-block model extension. E25 is the nominal approximately 25-million-base exposure target; the source protocol target is 26.06 million bases. The 2026-08-08 snapshot contains 21,299,904 processed bases and 36,979 steps. The latest 500-step mean is 1.92380 bits per base, compared with the 2.0000 uniform four-base reference. The presenter-requested slide text also notes individual steps below 1.85 bits per base, visible in the per-step scatter; those minima are not rolling means. The plotted dark curve is a 1,000-step rolling mean, not the reported 500-step statistic. This is historical training telemetry, not a current status report or held-out generalization result.

## 38. Ecole generates ORFs with some genome organization

ORFs means open reading frames. The supplied compiled Ecoeus paper states that Prodigal was applied with the same metagenomic policy to generated and reference fragments. The new slide annotation attributes coding-region candidates to Prodigal; coding density, predicted-gene length and intergenic spacing are gene-caller diagnostics. The paper distinguishes heuristic ORF metrics from Prodigal gene calls, so the figure’s ORF count should not be treated as a functional-gene count or automatically attributed to one caller. The presenter-selected title highlights the observed coding-like features while the displayed ratios retain the organization limitations. This is the compact-model (C16) generation-calibration figure, separate from the larger-model C19 training plot. It reports generated/reference ratios; the dashed line is the held-out reference at one. The exploratory policy uses temperature 0.8, unrestricted top-k and top-p 1.0. Aligned 6-mer diversity is 0.988 times reference, coding density 0.668 times, and median intergenic distance 7.03 times. More diverse output has not established genome organization, functional genes or viable genomes. The policy was selected and evaluated in the same ablation, so it is exploratory. No causal C16 versus C19 improvement is implied.

## 39. GG Circuit brings code, simulation and AI into one workbench

Introduce GG Circuit as a desktop workbench for biological engineers. The repository documents scientific code editing, local Python execution with captured figures, AI assistance with project context and tools, data inspection, workspace history and backups. The editable drawing is a conceptual arrangement of these documented functions, not a screenshot of a running application. The code lines and plot trace are schematic, not an executed circuit or a measured result. The README was reviewed at commit 22330fc45a47d4f98c461e2b65323c09ed23d53b; no application build, performance benchmark or biological validation was executed for this talk. Position the workbench between interpreting measurements and building datasets for learning.

## 40. GG Circuit: design a biological network

Connect species and operators; inspect the selected node and its parameters. Presenter-supplied screenshot (Image #3); displayed unchanged and enlarged, with the on-slide explanatory caption removed at the presenter’s request. Treat the visible interface as demonstration evidence, not a performance or biological validation result.

## 41. GG Circuit: inspect the generated Python

The code view connects the circuit representation to Python model definitions. Presenter-supplied screenshot (Image #4); displayed unchanged and enlarged, with the on-slide explanatory caption removed at the presenter’s request. Treat the visible interface as demonstration evidence, not a performance or biological validation result.

## 42. GG Circuit: configure a simulation

Choose simulation settings, dose points and the measurement interval. Presenter-supplied screenshot (Image #11); displayed unchanged and enlarged, with the on-slide explanatory caption removed at the presenter’s request. Treat the visible interface as demonstration evidence, not a performance or biological validation result.

## 43. GG Circuit: inspect reporter trajectories

The Measurements view displays time-series readings for the selected study. Presenter-supplied screenshot (Image #10); displayed unchanged and enlarged, with the on-slide explanatory caption removed at the presenter’s request. Treat the visible interface as demonstration evidence, not a performance or biological validation result.

## 44. GG Circuit: inspect oscillatory trajectories

Browse multiple time-series channels in the Measurements view. Presenter-supplied screenshot (Image #9); displayed unchanged and enlarged, with the on-slide explanatory caption removed at the presenter’s request. Treat the visible interface as demonstration evidence, not a performance or biological validation result.

## 45. GG Circuit: characterize time-series data

Select an analysis and inspect the stored characterization rows. Presenter-supplied screenshot (Image #8); displayed unchanged and enlarged, with the on-slide explanatory caption removed at the presenter’s request. Treat the visible interface as demonstration evidence, not a performance or biological validation result.

## 46. GG Circuit: browse standardized biological data

Inspect imported graphs, SBOL objects, sequences and their classes. Presenter-supplied screenshot (Image #7); displayed unchanged and enlarged, with the on-slide explanatory caption removed at the presenter’s request. Treat the visible interface as demonstration evidence, not a performance or biological validation result.

## 47. GG Circuit: work in a Python session

Python workspace shown in its ready state; no executed output is displayed. Presenter-supplied screenshot (Image #6); displayed unchanged and enlarged, with the on-slide explanatory caption removed at the presenter’s request. Treat the visible interface as demonstration evidence, not a performance or biological validation result.

## 48. GG Circuit: open the AI workspace

AI workspace shown before a conversation is started. Presenter-supplied screenshot (Image #5); displayed unchanged and enlarged, with the on-slide explanatory caption removed at the presenter’s request. Treat the visible interface as demonstration evidence, not a performance or biological validation result.

## 49. Neuromorphic genetic networks connect sensing and response

The supplied illustration connects environmental sensing to a perceptron-like processing layer and gene-regulatory outputs. Explain the input–interaction–output mapping at a high level. The lower panels show an illustrative progression from a user specification to circuit logic, DNA and a weights matrix. Do not infer that all panels are measurements or that they demonstrate SYNAPSE organelle computation. Original authorship was not supplied; the image is credited as presenter-supplied material and retained in full.

## 50. Kolmogorov–Arnold networks learn nonlinear functions on edges

Figure 0.1 from Liu et al., arXiv:2404.19756v5 (9 February 2025), accepted ICLR 2025, contrasts multi-layer perceptrons (MLPs) with Kolmogorov–Arnold networks (KANs). The explicit comparison axis is where the learnable nonlinearity resides: MLPs combine learned linear weights with fixed node activation functions; KANs learn univariate edge functions, parameterized by splines, and sum incoming outputs at nodes. The source comparison table and all four panels are retained. For this seminar, nonlinear biochemical response curves motivate a possible computational analogy. The paper does not demonstrate a bacterial KAN implementation or a universal biological advantage; engineering one is a proposed research direction.

## 51. SYNAPSE asks where molecular computation should occur

Expand SYNAPSE as Synthetic Neural Architectures through Programmable Spatial Engineering. The presenter-supplied one-pager is a five-year BBSRC New Investigator Award research concept, not evidence of an award or completed experiments. Compare equivalent networks performing the same multi-input sensing and response task, first distributed in the cytosol and then localized within synthetic membraneless organelles. The one-pager also proposes molecular-scaffold localization as an intermediate control; include that in discussion. The dashed organelle boundary in the schematic denotes a condensate, not a lipid membrane. The three numbered reaction steps and input conditions are matched across both cartoons. The hypothesis balances enrichment against restricted molecular mobility and exchange, allowing too much confinement to impair processing. Evaluation axes are fidelity, responsiveness, robustness and cellular burden; none is claimed to have improved yet. The first model organism is E. coli; subsequent portability demonstrations remain proposed.

## 52. One platform could serve health and agriculture

Connect health and agriculture through the shared platform rather than listing diseases the lab can cure. Early applications should pose tractable sensing or community-control tasks. My earlier agricultural remote-sensing experience offers a link to future bidirectional communication between crops and external instruments. Invite collaborators to help define and test these tasks.

## 53. Five research directions share one platform

Return to the five research directions after the concrete projects and SYNAPSE proposal. Reconnect the examples to the shared platform after the applications overview and before the closing slide. Introduce the five research areas as an architecture with dependencies, not five unrelated projects. Standards and experimental workflows provide evidence; models use that evidence; network engineering tests what those models allow us to design. The long-term aim is useful technologies for people and the planet.

## 54. Shared tools can enable programmable biology

Thank the teams behind the work, including Tim Rudge, Chris Myers, collaborators at participating institutions, students and open-source contributors. Close by restating the three takeaways and invite questions about both the technical programme and opportunities to collaborate. Leave the lab and repository links visible. The closing label reads “Questions / Discussion”.

## 55. Three questions connect the research programme

Backup / discussion material. A collection of repositories is not yet an integrated scientific platform. State the hypotheses that would justify the integration. BuildCompiler’s SBOL 2 core and SBOLInventory’s SBOL 3 profile require an explicit interface. Fenix-to-spatial-model transfer requires semantic validation. Predictive improvement requires held-out and prospective experiments.

## 56. A genetic oscillator can test the complete loop

Backup / discussion material. Use oscillators because they connect my previous dynamics work to the current toolchain. Define the prospective question before collecting the test data. Assess period, amplitude and growth context using consistent protocols and units. Track whether the next design improves a prespecified target. This is a proposed study, not a completed result.

## 57. Hybrid model transfer needs prospective testing

Backup / discussion material. Explain why hybrid modelling is attractive without claiming it always wins. Compare against simpler mechanistic and learned baselines on the same question. Use splits that prevent related sequences or experimental replicates leaking into evaluation. Prospective measurements are needed to test whether a predicted improvement becomes a useful design decision.

## 58. Biological dynamics could support computation

Backup / discussion material. Distinguish a dynamic genetic circuit from an intelligent system. The latter needs a defined computational task and a measurable response. Phase-based logic and reservoir computing provide research directions grounded in dynamics. Host-associated digital twins remain longer-term model-development and validation goals, not deployed medical systems.

## 59. Publications establish complementary foundations

Backup / discussion material. Use this map to direct questions to the relevant paper. The CV also includes mitochondrial-biology work and methods chapters. These establish broader experience but are not the main seminar narrative.

## 60. SBOL contributions connect standards, tools and service

Backup / discussion material. Refer to the supplied CV and papers for dates and roles. Avoid attributing ownership of a community standard to any one contributor.

## 61. Collaboration depends on shared interfaces

Backup / discussion material. Refer to the public consortium descriptions and the application statement. Do not infer industrial membership of CHARMME from EBUGS partner lists.

## 62. Fenix development has explicit implementation limits

Backup / discussion material. Explain the difference between the current alpha implementation, numerical checking and the intended successor. No compatibility guarantee is made.

## 63. Numerical checks establish numerical agreement

Backup / discussion material. The local manuscript evidence reports analytical errors and conservation checks. Refer to the archived protocol and source digest rather than presenting them as fresh execution in this deck.

## 64. Build planning and inventory serve distinct roles

Backup / discussion material. A qualified asset candidate is not itself a feasible scheduled plan. Integration needs checked mappings and preservation of identities.

## 65. AI evidence must match the claim

Backup / discussion material. The local VCC deck documents model implementation, not a final challenge ranking. TITANS training and generation diagnostics should not be interpreted as validated biological function. More detailed source decks are available in this repository.

## 66. Sources — modelling and characterization

Backup / discussion material. Full APA entries, including publication locators and DOI or URL where available.

## 67. Sources — standards and experimental data

Backup / discussion material. Full APA entries, including publication locators and DOI or URL where available.

## 68. Sources — community and software

Backup / discussion material. Full APA entries, including publication locators and DOI or URL where available.

## 69. Sources — research artifacts

Backup / discussion material. Full APA entries, including publication locators and DOI or URL where available.

## 70. Sources — memory and circuit generation

Backup / discussion material. Full APA references for the Ecole repository, historical Stage C collection, Quiver repository, GFlowNet foundations paper and animation attribution.

## 71. Sources — neuromorphic and spatial computation

Backup / discussion material. Full APA references for the supplied neuromorphic illustration, KAN paper, SYNAPSE research concept, Titans paper and Prodigal methods paper.

## 72. Sources — workflow platforms

Full references for BOB 1.0.0 and the presenter-supplied SynBioSuite2 draft manuscript. The draft and figure hashes and BOB source revision are recorded in provenance.

