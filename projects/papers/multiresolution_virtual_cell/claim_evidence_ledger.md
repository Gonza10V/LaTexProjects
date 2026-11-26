# Claim–evidence ledger

## Protocol

This ledger was written before the manuscript. Each entry is classified as established literature, repository observation, architectural hypothesis, proposed experiment, mathematical guarantee, or future work. “Supported” means that the cited source supports the narrow adjacent statement; it does not transfer support to the proposed architecture.

| ID | Material claim | Class | Evidence or test | Status / permitted wording |
|---|---|---|---|---|
| C01 | Cross-context, zero-shot perturbation prediction is a central 2026 Virtual Cell Challenge task. | Established literature | Arc Virtual Cell Initiative Team 2026; DOI 10.1016/j.cell.2026.08.004 | Supported. |
| C02 | The 2025 challenge did not establish uniform neural superiority over simple statistical baselines. | Official retrospective | Arc Institute 2025 wrap-up | Supported as a challenge-level observation; do not generalize to all datasets. |
| C03 | Predicting perturbational deltas can isolate intervention-associated change from basal state and systematic variation. | Literature-motivated design principle | GEARS; CellOracle; Systema | Supported as motivation, not proof that the proposed delta estimator is unbiased. |
| C04 | Graph priors can support prediction for experimentally unseen perturbations. | Established method result | GEARS; CellOracle | Supported for their evaluated settings only. |
| C05 | Cellular context must be represented explicitly for cross-context transfer. | Literature-motivated hypothesis | State; X-Cell; VCC 2026 task definition | Supported as a problem requirement; the best representation remains unproven. |
| C06 | Distributional generative models can represent single-cell heterogeneity. | Established method result | PRiMeFlow; State; X-Cell | Supported; predictive biological fidelity remains evaluation-dependent. |
| C07 | Mean biological-effect prediction should be evaluated separately from cell-level emission. | Architectural hypothesis | Repository architecture; Systema; this proposal | Proposed separation, not a published theorem. |
| C08 | SIGNOR and OmniPath provide curated causal/signaling relations suitable as signed priors. | Established resource description | SIGNOR 3.0; OmniPath 2026 | Supported, with incompleteness and context-dependence limitations. |
| C09 | PROGENy scores infer signaling footprints from transcriptional responses. | Established method result | Schubert et al. 2018 | Supported; scores are not direct biochemical measurements. |
| C10 | CollecTRI regulons support inference of transcription-factor activity. | Established resource/method result | Müller-Dott et al. 2023; decoupleR | Supported; literature and study bias remain. |
| C11 | Reactome provides curated biological process/pathway membership. | Established resource description | Reactome 2024 | Supported; P0 uses transcriptional response associated with curated processes, not direct pathway activation. |
| C12 | AlphaGenome maps DNA sequence to regulatory genomic outputs and variant effects. | Established method result | Avsec et al. 2026 | Supported. Never state that AlphaGenome predicts CRISPRi effects. |
| C13 | scGPT provides learned single-cell representations and reports perturbation-prediction tasks. | Established method result | Cui et al. 2024 | Supported within its reported evaluations. |
| C14 | Standard perturbation metrics can reward systematic variation rather than perturbation-specific effects. | Established evaluation result | Systema | Supported; motivates effect-centered and stratified validation. |
| C15 | The long-term object is a typed, relation-aware, context-conditioned multiresolution graph. | Architectural hypothesis | This proposal | Untested. Use “we propose.” |
| C16 | Mechanistic, empirical total-effect, and module-membership edges must remain distinct relation classes. | Design constraint | This proposal | Guaranteed by schema if implemented; biological adequacy untested. |
| C17 | P0 reduces the long-term object to CRISPRi → signed causal-prior gene graph → named programs. | Proposed experiment | This proposal | Not yet implemented as a model. |
| C18 | Multiplicative positive gates preserve the immutable curated sign of a nonzero edge. | Mathematical guarantee | Proof in `math_audit.md` | Guaranteed under stated nonnegative evidence magnitude and sigmoid gate. |
| C19 | Zero-initialized gate logits give identity gates. | Mathematical guarantee | Proof in `math_audit.md` | Guaranteed exactly in real arithmetic. |
| C20 | Propagation remains in [-1,1] coordinatewise for 0≤β≤1 and 0≤κ≤1. | Mathematical guarantee | Proof in `math_audit.md` | Guaranteed for the stated recurrence and clamp. |
| C21 | The CRISPRi target remains −κ after every propagation step. | Mathematical guarantee | Proof in `math_audit.md` | Guaranteed by replacement clamp, not learned behavior. |
| C22 | Zero intervention gives zero mechanistic response. | Mathematical guarantee | Proof in `math_audit.md` | Guaranteed when κ=0, there are no biases, and h⁽⁰⁾=0. |
| C23 | Positive family calibration cannot reverse a program-score sign. | Mathematical guarantee | Proof in `math_audit.md` | Guaranteed for λ_f=exp(ℓ_f)>0. |
| C24 | EMP-E2-R2 is a convex combination of observed source-context program effects. | Mathematical guarantee | Proof in `math_audit.md` | Guaranteed if at least one source passes hard QC and all variance terms are nonnegative. |
| C25 | FUS-F0 is a convex combination of mechanistic and empirical predictions. | Mathematical guarantee | Proof in `math_audit.md` | Guaranteed for a prespecified η∈[0,1]. |
| C26 | The local linearization yields a path-length interpretation of K. | Local mathematical interpretation | Derivation in `math_audit.md` | Approximate near zero; do not claim equilibrium convergence. |
| C27 | EMP-E2-R2 is the primary comparator for P0. | Proposed experiment | Prespecified P0 design | Pending evaluation. |
| C28 | Nested leave-one-canonical-context-out validation prevents target-context perturbations from entering training or preprocessing. | Proposed protocol property | Split audit and leakage checks | Guaranteed only after implementation and audit. |
| C29 | D1 is primary training; D2 is evaluation-first then controlled augmentation; D3 removes all outcomes for a well-covered target. | Proposed experiment | Prespecified P0 design | Pending. |
| C30 | Improvement requires a majority of contexts and either at least two of three program families or a strong prespecified D3 benefit. | Prespecified interpretation rule | P0 protocol | Decision rule, not a result. |
| C31 | Failure of low-capacity mechanistic models is informative about prior coverage or scalar activity-flow adequacy. | Falsification principle | P0 protocol | Interpretation must use coverage strata and randomized controls. |
| C32 | The inspected repository implements an empirical/learned transfer framework and a local P0 dataset prototype. | Repository observation | Commit 7c1c020… plus dirty working tree; README, architecture, model-family config, `p0_dataset_build.md` | Supported for inspected files. |
| C33 | The full P0 dataset build and reviewed graph/program resources are complete. | Repository claim candidate | `p0_dataset_build.md` | False at inspection: resource tables and full build are pending. Must not claim completion. |
| C34 | The proposed P0 mechanism improves prediction. | Experimental claim candidate | Requires nested LOCO results and controls | Not yet evaluated; prohibited in current manuscript. |
| C35 | The signed prior graph is the true causal network. | Overclaim candidate | No possible support from current evidence | Prohibited. Use “signed causal-prior graph.” |
| C36 | P1–P8 add latent programs, feedback, molecular layers, time, metabolism, phenotype, and genotype compilation. | Future work | Roadmap | Planned only; no implementation claim. |

## Repository evidence boundary

- Inspected Git checkout: `/Users/gonzalovidal/Gonzalo/DRAGGONLab/VirtualCellChallenge`.
- Base commit: `7c1c020bf7538e019817f9d252ea064ac12d93d5`.
- The working tree was dirty. The P0 dataset files were untracked and therefore are working-tree evidence, not evidence from that commit.
- Relevant observations: implemented shared data/evaluation framework; model-family registry labeling graph/flow/regulatory-state approaches experimental; leakage policy based on outer and inner context folds; P0 dataset prototype with a frozen source inventory; explicit pending program and graph resources; no completed full build.
- The three named deep-research reports were not found in the checkout or by local metadata search. Their framing was therefore not imported.

