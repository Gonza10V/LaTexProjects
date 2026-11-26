# Toward a Genome-Wide Multiresolution Virtual Cell: Context-Conditioned Mechanistic Graphs from Genetic Perturbation to Functional State

**Internal concept-and-methods paper — no experimental results are reported**

Alternative titles:

1. **Separating Mechanism, Transfer, and Emission in a Multiresolution Virtual Cell**
2. **From CRISPRi to Functional Programs: A Falsifiable Mechanistic Core for Context-Aware Virtual Cells**

## Abstract

Predicting the response of a previously unperturbed cellular context to a genetic intervention is a practical test for virtual-cell models. Existing work supplies several necessary ingredients: empirical transfer across experiments, graph priors for unobserved targets, representations of cellular context, multimodal descriptions of perturbation targets, and generative models of heterogeneous single-cell outcomes. These ingredients are often optimized together, which makes it difficult to determine whether a prediction is supported by observed total effects, a mechanistic prior, contextual adaptation, or an emission model. We propose a genome-wide multiresolution representation that separates five objects: curated mechanistic evidence, empirical perturbation total effects, functional biological programs, learned context dependence, and phenotype or single-cell emission models. The long-term representation spans DNA, RNA, protein, functional-module, and phenotype nodes with explicit relation types and cross-scale projections. Its first experiment, P0, is deliberately narrower: a persistent CRISPR-interference intervention is propagated through a signed causal-prior gene graph and read out through fixed PROGENy, CollecTRI, and Reactome program maps. A shared low-capacity gate may adjust relation strength by context but cannot change curated signs or learn gene- or edge-identity embeddings. P0 is compared with a reliability-weighted empirical cross-context transfer model under nested leave-one-canonical-context-out validation, target-level zero-shot removal, mechanistic-coverage strata, and biologically randomized graph controls. The paper establishes several properties by construction—including sign preservation, bounded scalar propagation, persistent intervention, and convex empirical and fused predictions—but makes no claim of predictive improvement. P0 tests whether restricted signed activity flow adds reproducible information beyond strong empirical transfer and defines evidence required before increasing mechanistic capacity.

## 1. Introduction

A useful virtual cell should answer an interventional question: given a cellular context and a perturbation that has not been measured in that context, what biological response should be expected? Genetic perturbation followed by transcriptomic profiling makes that question experimentally accessible at scale, while also exposing its difficulty. The same gene intervention can have different consequences across cell types and states, and destructive assays prevent paired observation of the same cell before and after intervention. The Virtual Cell Challenge 2026 therefore centers zero-shot prediction across cellular contexts, providing basal measurements of a target context while withholding its perturbational outcomes [@vcc2026]. This setting is not merely a harder benchmark. It approximates the scientific use case in which experiments are available in tractable systems but predictions are needed in rare, primary, diseased, or otherwise inaccessible contexts.

The 2025 challenge supplied a complementary lesson. Its official retrospective reported that sophisticated neural systems did not consistently dominate naive or statistical baselines across all metrics; leading entries included hybrid, pseudobulk, residual-delta, summary-statistical, and flow-matching strategies [@arc2025wrap]. The comparison is descriptive because entries used different data, architectures, and objectives. It nevertheless establishes a design requirement for subsequent studies: a proposed biological mechanism must be tested against a strong empirical transfer comparator on the same targets, contexts, outputs, and held-out folds. Engineering scale or generative realism cannot substitute for that matched scientific comparison.

We therefore begin with perturbational change rather than full absolute state. Let \(\delta x_{p,c}\) denote the transcriptomic difference associated with CRISPR interference (CRISPRi) of target gene \(p\) in target cellular context \(c\), relative to a context-matched non-targeting control. Modeling this delta does not make the effect causal by itself, nor does it eliminate confounding. It does, however, separate the intervention-associated estimand from the large basal-expression component that can dominate absolute-state metrics. GEARS predicts post-perturbation expression through learned gene and perturbation representations, while CellOracle propagates expression shifts through context-dependent regulatory networks [@roohani2023gears; @kamimoto2023celloracle]. Systema further shows that common reference-based metrics can reward systematic differences between perturbed and control cells rather than perturbation-specific structure [@vinastorne2025systema]. Together, these observations motivate effect-centered prediction and evaluation before reconstruction of full cell populations.

Graph priors are attractive when the perturbation target has no measured response in the training set. They allow a target to share statistical strength through known or inferred relationships rather than through a target-specific response parameter. GEARS demonstrated this principle with coexpression and Gene Ontology graphs, and CellOracle used multimodal and expression-derived regulatory networks for in silico transcription-factor perturbation [@roohani2023gears; @kamimoto2023celloracle]. These results do not imply that a curated graph is complete or quantitatively kinetic. They motivate a narrower question: does signed, explicitly typed prior structure contribute information beyond empirical cross-context transfer when both are evaluated on the same functional outputs?

Cellular context must be a first-class input rather than an incidental batch label. State models heterogeneity within and across experiments and explicitly targets context-dependent perturbation response [@adduri2026state]. X-Cell combines a large interventional atlas with multimodal biological priors and test-time adaptation to unlabeled control cells [@wang2026xcell]. These systems illustrate the value of context and rich perturbation representations, but their capacity makes it difficult to isolate which ingredient supports an individual prediction. P0 therefore restricts context dependence to a shared gate over evidence-derived relation features. The gate has no gene-ID or edge-ID trainable embeddings and no per-edge free parameters.

Generative models remain important because a mean transcriptomic effect does not describe cell-to-cell heterogeneity. PRiMeFlow models perturbed expression distributions with flow matching, and State and X-Cell also treat population structure as a central problem [@yan2026primeflow; @adduri2026state; @wang2026xcell]. In the present design, however, emission is downstream of biological-effect estimation. A model should first demonstrate that it predicts a held-out functional-program response, after which an emission model may map that effect into a heterogeneous single-cell population. This separation prevents a realistic-looking distribution from obscuring a weak or incorrect perturbational effect.

These considerations motivate an explicit multiresolution representation. We propose to keep curated mechanism, observed total effects, functional programs, learned context dependence, and phenotype/emission models as separate objects. The long-term graph spans molecular and functional scales, while P0 is specified to implement only the mechanistic core from CRISPRi through a signed causal-prior gene graph to named functional programs. “Genome-wide” refers to the gene universe on which inputs and outputs are indexed; it does not assert dense genome-wide mechanistic coverage.

### Prior-work synthesis

Each row below answers the same comparison question: what lesson is supported, what component is adopted, and what is deliberately changed or deferred? The rows compare architectural roles, not benchmark scores, because datasets and protocols differ.

| Prior work | Supported lesson | Component adopted in this proposal | Deliberately changed or deferred |
|---|---|---|---|
| VCC 2025 wrap-up | Strong statistical and hybrid comparators remain necessary. | Empirical cross-context transfer as primary comparator. | No inference that one winner architecture generalizes to P0 data. |
| GEARS | Graph structure can support unmeasured perturbation targets. | Shared structure across gene perturbations. | No learned gene-ID embeddings or gene-specific output heads in P0. |
| CellOracle | Context-specific networks and delta propagation can support interpretable perturbation analysis. | Propagation of an intervention-associated change. | P0 uses a curated signed causal-prior graph, not a reconstructed quantitative GRN or cell-fate vector field. |
| State | Context and cell-population heterogeneity should be modeled explicitly. | Target-context features as inputs. | P0 predicts program-level mean effects; population generation is deferred. |
| PRiMeFlow | Distributional generation can represent heterogeneous outcomes. | Future downstream emission layer. | Flow matching is not part of P0's biological-effect model. |
| X-Cell | Large interventional data and multimodal target priors can improve representational scope. | Long-term multimodal target interface. | Diffusion generation and unrestricted scaling are deferred; P0 tests low-capacity mechanism first. |
| AlphaGenome | DNA sequence can predict regulatory genomic outputs and variant effects. | Future DNA/regulatory compiler component. | Not used as a CRISPRi-effect predictor. |
| scGPT [@cui2024scgpt] | Foundation models can provide cellular representations across single-cell tasks. | Candidate future context encoder. | No foundation-model embedding is required for P0. |
| Systema | Evaluation can be inflated by systematic variation. | Perturbation-specific, stratified, baseline-aware evaluation. | No single metric is treated as sufficient evidence. |

## 2. Design principles for a mechanistically grounded virtual cell

### 2.1 Separate evidence types and estimands

Curated mechanistic relations, observed perturbation effects, and gene-to-program memberships answer different questions. A curated edge states that evidence supports an activating or inhibitory relation. An empirical total-effect vector reports what changed after a perturbation in a particular measured context, including direct, indirect, compensatory, and assay-specific effects. A program map defines how gene-level response is summarized into a functional coordinate. P0 never treats one of these as a substitute for another.

### 2.2 Separate effect prediction from emission

The effect model predicts \(\delta x\) or a fixed functional projection of it. The emission model would construct single-cell profiles consistent with a predicted effect and target-context controls. These stages can later be trained jointly, but they require separate diagnostics. P0 evaluates only the functional-program effect; it does not model single-cell heterogeneity.

### 2.3 Constrain learned mechanism

Curated edge signs are immutable. Context may alter relationship strength through a positive gate, but it may not reverse activation into inhibition. A single shared multilayer perceptron (MLP) processes evidence and context features for every edge. Excluding trainable gene and edge identities prevents memorization from masquerading as context-conditioned mechanism.

### 2.4 Add capacity only after falsifiable tests

P0 asks whether scalar signed activity flow is useful at all. If it fails against empirical transfer, the first interpretation is not that an unrestricted network is needed. Coverage strata and randomized graph controls should distinguish missing edges, uninformative signs, inadequate scalar dynamics, and a weak context gate. Failure of M0 or M1 is scientific evidence about the proposed abstraction.

## 3. Genome-wide multiresolution graph representation

For cellular context \(c\), define the long-term representation

\[
\mathcal G_c^{MR}=(V,\{E_r\},\{W_c^{(r)}\},\Pi).
\]

The typed node set is

\[
V=V_{DNA}\cup V_{RNA}\cup V_{protein}\cup V_{module}\cup V_{phenotype}.
\]

Here \(V_{DNA}\) contains sequence intervals, alleles, and regulatory elements; \(V_{RNA}\) contains transcripts or gene-indexed RNA states; \(V_{protein}\) contains proteins and complexes; \(V_{module}\) contains named or learned functional programs; and \(V_{phenotype}\) contains cellular or multicellular readouts. Node type \(\tau(v)\) is distinct from program family \(f\): the former is a scale in the representation, whereas the latter identifies one fixed P0 program system such as PROGENy.

Each \(E_r\) is a relation-specific edge set. Relation types include regulatory influence, protein interaction, complex membership, biochemical conversion, program membership, empirical total effect, and phenotype association. In particular, mechanistic edges, empirical total-effect edges, and module-membership edges are never collapsed into one adjacency matrix. \(W_c^{(r)}\) stores context-conditioned relation weights, while \(\Pi\) denotes explicit projections or aggregation maps between scales.

A generic relation-aware message at node \(v\) is

\[
m_v^{(t)}=\sum_r\sum_{u\in N_r^-(v)}
\frac{w_{uv,c}^{(r)}}{Z_{v,r}}\phi_r(h_u^{(t)}),
\]

followed by

\[
h_v^{(t+1)}=F_{\tau(v)}(h_v^{(t)},m_v^{(t)},u_v,c).
\]

The relation transform \(\phi_r\), normalizer \(Z_{v,r}\), type-specific update \(F_{\tau(v)}\), and external intervention \(u_v\) are explicit. These equations are a long-term abstraction, not the implemented P0 equation. The full representation is an architectural hypothesis: most cross-scale relations and phenotype heads remain future work.

## 4. Mathematical formulation

### 4.1 General representation

The multiresolution form is designed to preserve provenance. A predicted phenotype may be decomposed into contributions from a DNA-to-RNA model, molecular interactions, program aggregation, and an emission head. The schema records whether an edge is curated, empirically estimated, or learned. Context conditioning changes \(W_c^{(r)}\), not relation identity. This makes unmatched protocols visible rather than silently pooled.

### 4.2 P0 reduction

P0 retains only gene nodes and fixed program outputs. Indices \(i,j\) denote genes, \(p\) is the perturbation target, \(c\) is the target cellular context, \(s\) is a source cellular context, \(f\) is a program family, \(m\) is a program within that family, and \(K\) is propagation depth.

#### Intervention and signed graph

For knockdown strength \(0\le\kappa\le1\), the intervention is

\[
u_{p,\kappa}=-\kappa e_p,\qquad h^{(0)}=u_{p,\kappa}.
\]

For a curated edge \(i\to j\),

\[
w_{ij,c}=s_{ij}m_{ij,c}a_{ij,c},
\]

where \(s_{ij}\in\{-1,+1\}\) is the immutable evidence sign, \(m_{ij,c}\ge0\) is a fixed evidence magnitude, and \(a_{ij,c}>0\) is a learned context-conditioned gate. Incoming-degree normalization is

\[
d_j^-=\max\!\left(1,\sum_i1[(i,j)\in E]\right),
\qquad P_{c,ji}=w_{ij,c}/d_j^-.
\]

Thus column \(i\) sends the state of source gene \(i\) into row \(j\), the target gene.

The exact update is

\[
\tilde h^{(k+1)}=(1-\beta)h^{(k)}+\beta\tanh(\gamma P_ch^{(k)}),
\]

followed by a persistent intervention clamp,

\[
h^{(k+1)}=\mathcal C_{p,\kappa}(\tilde h^{(k+1)}),
\]

where \(\mathcal C_{p,\kappa}\) replaces the target coordinate with \(-\kappa\). This post-update clamp is essential. An initialization-only intervention could decay or be reversed during propagation and would not represent persistent CRISPRi.

#### Mechanistic gate

For edge/context features \(r_{ijc}\),

\[
a_{ij,c}=2\sigma(f_\theta(r_{ijc})).
\]

The shared MLP is

```text
input
→ 32
→ SiLU
→ 16
→ SiLU
→ 1
→ 2*sigmoid
```

All edges share \(f_\theta\). P0 has no gene-ID or edge-ID trainable embeddings and no per-edge free parameters. Zero output logits initialize \(a_{ij,c}=1\). The gate penalty is

\[
L_{gate}=\operatorname{mean}\left[(a-1)^2\right],
\qquad \lambda_{gate}=0.01.
\]

Candidate inputs include fixed evidence class, evidence multiplicity, source/target basal expression summaries, source/target differential accessibility if available without target-context perturbation labels, and global context features computed from non-targeting cells. Every feature must be obtainable at inference time without held-out perturbational outcomes.

#### Functional programs

The experimental target is

\[
y_{f,p,c}=\Psi_f(\delta x_{p,c}),
\]

where \(\Psi_f\) is a frozen scoring procedure. The mechanistic prediction is

\[
\hat y_{f,p,c}=\lambda_fB_fh_{p,c}^{(K)},
\qquad \lambda_f=\exp(\ell_f)>0.
\]

\(B_f\in\mathbb R^{M_f\times n}\) is fixed. There is one positive scale per program family, no bias, and no target-specific or context-specific calibration.

The three families have different semantics and remain separate:

- **PROGENy** represents inferred signaling footprints learned from perturbation-response genes [@schubert2018progeny].
- **CollecTRI** represents inferred transcription-factor activity from signed TF–target regulons [@mullerdott2023collectri]; decoupleR supplies compatible activity-inference methods [@badiamompel2022decoupler].
- **Reactome** represents transcriptional response associated with curated biological processes [@milacic2024reactome]. It is not treated as a direct measurement of pathway activation.

#### Training loss

For family-balanced mean squared error,

\[
L_{data}=\frac{1}{|\mathcal T|}\sum_{(p,c)\in\mathcal T}\sum_f
\frac{1}{M_f}\|\hat y_{f,p,c}-y_{f,p,c}\|_2^2,
\]

and

\[
L=L_{data}+0.01L_{gate}.
\]

Missing programs are masked before each family mean. All losses are scalar.

### 4.3 Mathematical properties

The full proofs appear in Appendix B and `math_audit.md`. In brief: positive gates preserve a nonzero curated edge sign; zero gate logits give identity scaling; convex mixing with bounded tanh and the replacement clamp keeps states coordinatewise bounded; clamping fixes \(h_p^{(k)}=-\kappa\) for every step; zero intervention yields zero response in the bias-free model; positive family scales cannot reverse signs; and both the empirical and fused estimators are convex combinations under their stated conditions.

For a local interpretation, define \(C_p=I-e_pe_p^\top\) and

\[
A_c=C_p[(1-\beta)I+\beta\gamma P_c].
\]

Using \(\tanh(z)\approx z\) near zero and writing the clamp as \(C_pz+u\),

\[
h^{(K)}\approx A_c^Ku+\sum_{t=0}^{K-1}A_c^tu.
\]

This is only a local linearization of the exact tanh dynamics. It gives \(K\) a repeated-walk or path-length interpretation but does not establish convergence to an equilibrium.

## 5. P0 experimental design

### 5.1 Data and perturbation signatures

Each observation unit is a matched tuple \((p,c)\) with CRISPRi target \(p\), canonical context \(c\), perturbed cells, and context-matched non-targeting controls. A frozen preprocessing pipeline constructs \(\delta x_{p,c}\) using only the training portion of the outer fold for any learned normalization, feature selection, nuisance model, or hyperparameter. The held-out target context may contribute non-targeting controls because those are inference-time inputs; none of its perturbational measurements may enter preprocessing.

Targets are partitioned by source-context support:

- **D1:** targets measured in at least three contexts. D1 is the primary training set.
- **D2:** targets measured in one or two contexts. D2 is evaluated before training augmentation, followed by a separately reported controlled D1+D2 augmentation experiment.
- **D3:** for a well-covered target, all perturbational outcomes are artificially removed from training. D3 measures target-level zero-shot behavior rather than context-only transfer.

These categories refer to perturbational measurement coverage, not mechanistic graph coverage.

The inspected repository contains a prototype builder that routes Replogle data to D1, Nadig data to D2, and VCC 2025 training data to D3. That routing is a current implementation proposal, not a completed scientific dataset. Its own status document reports that reviewed PROGENy, CollecTRI, Reactome, and graph tables are absent and that the full 392.9-GB build has not run. P0 model training must wait for pinned resource versions, hashes, provenance, and a passing full-build receipt.

### 5.2 Functional program layer

Program maps are versioned independently. The gene axis, identifier mapping, duplicate-resolution rule, missing-gene rule, and weight normalization are frozen before outer-fold evaluation. Program scores are computed from the same \(\delta x_{p,c}\) for every model. No model may choose its own program genes after seeing the held-out context.

The primary analysis reports each family separately and a prespecified family-balanced aggregate. This prevents the larger Reactome collection from supplying a hidden denominator advantage and respects the different constructs represented by signaling footprints, TF activity, and curated-process-associated transcriptional response.

### 5.3 Empirical comparator

For program \(m\), source context \(s\), perturbation \(p\), and target context \(c\), define

\[
w_{s,p,c,m}=Q_{s,p}
\frac{\exp(\rho S(c,s))}{\sigma_{s,p,m}^2+\tau_{p,m}^2+\epsilon}.
\]

Here:

- \(Q_{s,p}\in\{0,1\}\) is hard quality control for the source perturbation, including minimum cells, guide agreement where available, target knockdown evidence, and finite program estimates;
- \(S(c,s)\) is a frozen similarity between non-targeting control populations of target and source contexts;
- \(\sigma_{s,p,m}^2\) is measurement variance for the source-context program response;
- \(\tau_{p,m}^2\) is between-context heterogeneity estimated without the held-out target context;
- \(\rho\) is the empirical similarity temperature, distinct from the mechanistic propagation coefficient \(\beta\);
- \(\epsilon>0\) prevents division by zero.

Normalize over eligible sources:

\[
\pi_{s,p,c,m}=\frac{w_{s,p,c,m}}{\sum_{s'}w_{s',p,c,m}},
\qquad
\hat y^{EMP}_{p,c,m}=\sum_s\pi_{s,p,c,m}y_{p,s,m}.
\]

If no source passes hard QC, the prediction is missing and evaluated under a prespecified fallback analysis; it is not silently set to zero. EMP-E2-R2 is the primary comparator because it combines evidence eligibility, context similarity, measurement uncertainty, and cross-context heterogeneity.

### 5.4 Mechanistic graph hierarchy and model ladder

Signed causal-prior edges are drawn from versioned resources such as SIGNOR and the causal subsets exposed through OmniPath [@losurdo2022signor; @turei2025omnipath]. Database evidence is incomplete and may not transfer across contexts. Conflicting signs, duplicated provenance, complexes, and indirect relations require a frozen curation policy.

The complete P0 ladder is:

| Model | Comparison axis | Exact construct held fixed | Deliberate change |
|---|---|---|---|
| EMP-E0 | Empirical aggregation | Same source program effects | Equal weight across QC-passing sources. |
| EMP-E1 | Empirical context weighting | Same effects and QC | Adds frozen context similarity. |
| EMP-E2-R2 | Empirical reliability weighting | Same effects, contexts, programs | Adds measurement variance and between-context heterogeneity; primary comparator. |
| MECH-M0a | Topological signed mechanism | Same recurrence, clamp, readout, hyperparameters | Unit evidence magnitude, identity gate. |
| MECH-M0b-0 | Curated graph evidence | Same mechanistic architecture | SIGNOR-derived signed relations. |
| MECH-M0b-1 | Curated graph evidence | Same mechanistic architecture | OmniPath causal signed subset. |
| MECH-M0b-2 | Curated graph evidence | Same mechanistic architecture | Conservative provenance-resolved union; conflicts excluded. |
| MECH-M1 | Evidence-strength learning | Best prespecified M0b graph and same readout | Shared gate uses edge-evidence features but no context features. |
| MECH-M2 | Context dependence | M1 architecture, graph, loss, and capacity | Adds inference-time context features to the shared gate. |
| FUS-F0 | Model combination | Same EMP-E2-R2 and selected MECH prediction | Prespecified scalar convex fusion only. |

The M0b comparison is descriptive if the resource versions differ in coverage or curation protocol; it does not support a causal claim that one database is biologically superior. Architecture, loss, propagation depth, family maps, and evaluation folds remain identical when graph evidence changes.

### 5.5 Context conditioning

Context features are derived only from non-targeting target-context cells and external, versioned covariates available at inference. Examples include pseudobulk expression, variance summaries, cell-cycle composition, and tissue or lineage descriptors when consistently defined. Features are reduced through a frozen transformation fitted within each outer training fold. The gate input \(r_{ijc}\) concatenates context features with fixed edge evidence and source/target basal summaries. The shared MLP produces one positive multiplicative gate per edge evaluation, but its parameters are global.

MECH-M1 and MECH-M2 answer a matched question: with the same graph, propagation, program targets, and parameterization, does adding target-context information to a shared relation-strength function improve held-out-context prediction? Status labels such as “experimental” or “pending” are not metrics.

### 5.6 Validation and negative controls

P0 uses nested leave-one-canonical-context-out (LOCO) validation. The outer loop holds out all perturbational outcomes in one canonical context. The target context's non-targeting controls are available because they are part of the inference problem. Inner context folds select \(K,\beta,\gamma,\rho\), regularization, graph policy, early stopping, and the FUS-F0 coefficient. No held-out perturbational context may fit normalization, feature selection, context transforms, graphs derived from response labels, hyperparameters, family scales, source weights, calibration, or fusion.

Mechanistic coverage is stratified before outcome inspection:

- **MC0:** target absent from the signed graph or no directed path to any scored program gene within \(K\).
- **MC1:** target present with one-step or sparse downstream coverage but no supported path to most programs.
- **MC2:** target has supported multi-step reach to at least one program family.
- **MC3:** target has supported reach across all three program families under the frozen mapping.

Thresholds for “sparse,” “most,” and “supported reach” are fixed numerically in the executable protocol before evaluation. These strata separate gene-universe coverage from usable mechanistic coverage.

Biologically randomized controls are mandatory. At minimum, they preserve in/out-degree, sign counts, and the expression/measurement eligibility of nodes while permuting biologically meaningful endpoints; a second control permutes signs within matched evidence classes. A mechanistic model that cannot beat these controls has not demonstrated use of curated biology, even if it matches an empirical baseline.

Primary uncertainty uses a hierarchical context→target bootstrap: sample outer contexts with replacement, then targets within each sampled context, preserving the program-family vector for a target. Promising learned models are refit with three seeds. Seed variation is reported separately from bootstrap uncertainty because it measures optimization variability rather than sampling variability.

Advancement requires improvement over EMP-E2-R2 in a majority of outer contexts and either (i) improvement in at least two of three program families or (ii) a strong, prespecified D3 benefit. The D3 threshold, primary error or similarity measures, multiplicity handling, and missing-prediction policy must be frozen before running outer-fold evaluation.

## 6. Interpretation criteria

A positive P0 result would not establish the true causal network. It would show that, under a fixed set of resources and splits, restricted signed propagation contains reproducible predictive information beyond a matched empirical transfer model. Stronger evidence would require benefit concentrated in MC2–MC3, degradation under biologically randomized graphs, sign-consistent program predictions, and replication across seeds and contexts.

Several negative patterns are informative. Failure in MC0–MC1 but not MC2–MC3 would implicate coverage. Failure of every mechanistic model, including M2, against randomized controls would challenge the relevance of the curated graph or scalar activity-flow abstraction. Improvement from M1 but not M2 would argue that context features or gating add no supported value. Improvement only after fusion, with neither component winning alone, would support complementarity but not mechanistic superiority. Improvement on a family-balanced aggregate driven by only one program family would fail the primary advancement rule unless the prespecified D3 exception is satisfied.

The main P0 hypothesis is falsified if the signed mechanistic ladder fails to improve on EMP-E2-R2 under the prespecified rule and does not distinguish curated from matched randomized graphs in adequately covered MC2–MC3 targets. This falsification is conditional on data quality, program-map validity, and resource versions, all of which remain explicit.

## 7. Development roadmap

The expansion is staged so that each phase adds a defined scientific construct:

```text
P0: scalar signed gene propagation → named programs
P1: discovered latent programs
P2: module feedback
P3: vector-valued molecular states
P4: regulatory/chromatin layer
P5: protein/complex/function layer
P6: signaling and temporal dynamics
P7: metabolism and phenotype heads
P8: genotype compiler
```

P1 tests whether learned latent programs add reproducible structure beyond the three named families. P2 permits feedback between modules and genes. P3 replaces the scalar activity at each molecular node with a vector-valued state. P4 introduces explicit regulatory and chromatin nodes. P5 adds proteins, complexes, and molecular function. P6 introduces time and signaling dynamics; only then would equilibrium or trajectory questions be appropriate. P7 adds metabolism and phenotype heads. P8 compiles genotype into the initialized multiscale state.

The eventual genotype compiler follows

```text
DNA variant
→ regulatory effect / splicing
→ RNA
→ altered protein sequence
→ structure/function
→ molecular network
→ functional programs
→ phenotype
```

AlphaGenome belongs primarily in the DNA/regulatory and splicing portion because it predicts genomic tracks and variant effects from sequence [@avsec2026alphagenome]. It is not a CRISPRi-response model. Protein language and structural models belong primarily at the RNA/protein transition, where altered sequence is mapped to molecular representation or function. These components require interfaces and uncertainty propagation; they are not interchangeable embeddings.

## 8. Discussion

The proposed representation is less a single model than a contract between models. It makes the source and semantic role of each relation explicit. Empirical transfer estimates observed total effects across contexts. The signed graph represents a restricted mechanistic hypothesis. Fixed program maps define functional readouts. The context gate changes relationship strength without changing identity or sign. A future emission model produces cell populations only after an effect has been specified. This decomposition permits ablation and falsification at interfaces that are otherwise hidden inside a large predictor.

The design also aligns with the inspected repository's existing separation between effect prediction, cell emission, and evaluation. That repository already contains empirical-transfer and experimental graph, flow, regulatory-state, context-set, and ensemble families. Those engineering components should not be presented as evidence for P0 biology. The current P0-specific repository work is a dataset-build prototype with local tests and audit gates; its status document explicitly blocks a full scientific build until program and graph resources are reviewed and pinned. The paper therefore describes the experiment to be implemented, not a result of the current code.

The low capacity of P0 is intentional. A positive result would justify expanding the state representation while retaining the evidence separation. A negative result would constrain the value of signed scalar propagation and may identify whether missing coverage, context dependence, or the program interface is responsible. In either case, P0 should narrow the space of defensible next models.

## 9. Limitations

Current causal databases are incomplete and biased toward well-studied proteins and processes. Causal evidence may be context-dependent even when a database supplies one sign. The positive gate cannot reverse an incorrect or context-reversing curated sign.

Signed activity flow is not quantitative biochemical kinetics. It lacks concentrations, stoichiometry, compartments, binding equilibria, delays, and conservation laws. Bounded scalar states are computational variables, not directly measured molecular activities.

Transcriptome-derived program scores are indirect proxies. PROGENy infers signaling footprints; CollecTRI infers TF activity; Reactome readouts summarize transcriptional response associated with curated processes. None is a direct measurement of biochemical pathway activity.

P0 does not model single-cell heterogeneity. It predicts program-level effects and deliberately defers population emission. P0 does not model time and makes no equilibrium-convergence claim. It cannot establish full genotype-to-phenotype causality.

Mechanistic coverage may be sparse despite a genome-wide gene universe. MC0–MC3 must therefore accompany aggregate performance. Program maps may omit relevant genes or mix responses with different temporal and experimental meanings.

Cross-context observational differences can confound both context similarity and program estimates. Nested LOCO prevents direct leakage but does not remove all dataset shift, batch effects, guide efficacy differences, or unmeasured covariates.

Failure of M0 or M1 is scientifically informative rather than an excuse to add unrestricted capacity. It may falsify the signed scalar activity-flow hypothesis for the tested resources and endpoints. Conversely, success would remain conditional on matched validation and would not prove that the graph captures the true causal network.

## 10. Conclusion

We propose a genome-wide gene universe organized by a multiresolution, relation-aware graph that explicitly separates curated mechanism, empirical perturbation effects, functional programs, context dependence, and emission. P0 reduces that vision to a falsifiable question: can persistent CRISPRi propagated through a sign-preserving, low-capacity causal-prior graph predict held-out functional-program responses beyond reliability-weighted empirical transfer? The mathematics guarantees boundedness, sign preservation, persistent intervention, and convex comparators; the experiment must establish whether those constraints are biologically useful. No predictive improvement has yet been evaluated.

## References

Bibliographic records are in `references.bib`. Required metadata were verified against DOI records or the official Arc Institute retrospective on 2026-09-29. Preprints are labeled as such.

## Appendix A: notation

| Symbol | Meaning | Dimension / domain |
|---|---|---|
| \(i,j\) | Source and target gene indices | \(1,\ldots,n\) |
| \(p\) | Perturbation target gene | gene index |
| \(c\) | Target cellular context | context label |
| \(s\) | Source cellular context | context label |
| \(f\) | Program family | PROGENy, CollecTRI, Reactome |
| \(m\) | Program index within a family | \(1,\ldots,M_f\) |
| \(K\) | Propagation depth | nonnegative integer |
| \(\kappa\) | CRISPRi intervention strength | \([0,1]\) |
| \(\beta\) | Mechanistic update mixing coefficient | \([0,1]\) |
| \(\gamma\) | Mechanistic propagation gain | \(\mathbb R_{\ge0}\) |
| \(\rho\) | Empirical similarity temperature | \(\mathbb R_{\ge0}\) |
| \(h^{(k)}\) | Gene activity-flow state at step \(k\) | \(\mathbb R^n\) |
| \(s_{ij}\) | Immutable curated edge sign | \(\{-1,+1\}\) |
| \(m_{ij,c}\) | Fixed evidence magnitude | \(\mathbb R_{\ge0}\) |
| \(a_{ij,c}\) | Learned positive gate | \((0,2)\) |
| \(P_c\) | Incoming-normalized signed propagation matrix | \(\mathbb R^{n\times n}\) |
| \(B_f\) | Fixed gene-to-program map | \(\mathbb R^{M_f\times n}\) |
| \(\lambda_f\) | Positive family scale | \(\mathbb R_{>0}\) |
| \(Q_{s,p}\) | Hard source/perturbation QC indicator | \(\{0,1\}\) |
| \(S(c,s)\) | Frozen context similarity | scalar |
| \(\sigma_{s,p,m}^2\) | Source measurement variance | \(\mathbb R_{\ge0}\) |
| \(\tau_{p,m}^2\) | Between-context heterogeneity | \(\mathbb R_{\ge0}\) |

## Appendix B: mathematical derivations

Let \(C_p=I-e_pe_p^\top\). The clamp is \(\mathcal C_{p,\kappa}(z)=C_pz-\kappa e_p\). It follows immediately that the target coordinate is \(-\kappa\). With \(0\le\beta,\kappa\le1\), induction over the convex combination of a bounded state and coordinatewise tanh proves \(h^{(k)}\in[-1,1]^n\). Since \(a=2\sigma(\cdot)>0\) and \(m\ge0\), every nonzero \(w=sma\) has sign \(s\). Since \(\lambda_f=\exp(\ell_f)>0\), family calibration preserves every nonzero program sign.

For local linearization, substitute \(\tanh(\gamma P_ch)\approx\gamma P_ch\) into the update and apply the affine clamp:

\[
h^{(k+1)}\approx C_p[(1-\beta)I+\beta\gamma P_c]h^{(k)}+u=A_ch^{(k)}+u.
\]

Starting with \(h^{(0)}=u\), induction gives

\[
h^{(K)}\approx A_c^Ku+\sum_{t=0}^{K-1}A_c^tu.
\]

For EMP-E2-R2, all unnormalized weights are nonnegative and at least one is positive after QC, so normalization yields nonnegative coefficients summing to one. For FUS-F0, \(\eta\in[0,1]\) gives coefficients \(\eta\) and \(1-\eta\). These are convexity statements, not accuracy guarantees. Full proofs and assumptions are recorded in `math_audit.md`.

## Appendix C: P0 experiment matrix

| Axis | Levels | Primary role | Held fixed for comparison |
|---|---|---|---|
| Data support | D1, D2, D3 | D1 training; D2 evaluation then augmentation; D3 target zero-shot | Program scoring, outer folds, metrics |
| Mechanistic coverage | MC0, MC1, MC2, MC3 | Stratified interpretation | Coverage rules frozen before outcomes |
| Empirical ladder | E0, E1, E2-R2 | E2-R2 primary comparator | Source outcomes and program axis |
| Mechanistic evidence | M0a, M0b-0, M0b-1, M0b-2 | Test topology and resource evidence | Architecture, propagation, readout |
| Learned mechanism | M1, M2 | Test evidence gate then context gate | Graph and model capacity except added feature class |
| Fusion | FUS-F0 | Test prespecified complementarity | Same component predictions; scalar \(\eta\) only |
| Graph controls | endpoint permutation, sign permutation | Test biological specificity | Degree, sign count, eligibility, splits |
| Uncertainty | context→target bootstrap | Sampling uncertainty | Full target program vector retained |
| Optimization | 3 seeds | Learned-model stability | Data folds and hyperparameters |

### Advancement record

For every outer context, record matched values for EMP-E2-R2, each mechanistic model, randomized controls, and FUS-F0 on the same program family and target set. Report unavailable cells as “not yet evaluated” rather than substituting an engineering status, parameter count, or unrelated metric. No row may compare held-out performance on one side with training fit, runtime, or qualitative scale on the other.
