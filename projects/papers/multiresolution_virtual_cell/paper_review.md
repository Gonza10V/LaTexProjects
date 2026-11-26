# Paper review

## 1. What is the paper's single central claim?

A genome-wide virtual-cell representation becomes more scientifically testable when curated mechanism, empirical total effects, functional programs, learned context dependence, and phenotype/emission models are kept separate; P0 tests the narrow mechanistic core rather than claiming the full representation is already realized.

## 2. Which claims are established literature?

- Context-zero-shot perturbation prediction is the VCC 2026 task.
- VCC 2025 required serious statistical/hybrid comparators and did not establish consistent neural superiority across metrics.
- GEARS and CellOracle show that graph-structured priors can support perturbation modeling in their evaluated settings.
- State, PRiMeFlow, and X-Cell motivate context-aware and distributional modeling.
- SIGNOR, OmniPath, PROGENy, CollecTRI, decoupleR, and Reactome supply distinct prior or program resources.
- AlphaGenome predicts sequence-derived regulatory outputs and variant effects, not CRISPRi responses.
- Systema shows that systematic variation can inflate standard perturbation metrics.

## 3. Which claims are architectural hypotheses?

- The typed multiresolution graph is an appropriate long-term virtual-cell abstraction.
- Evidence-type separation improves interpretability and falsifiability.
- A shared positive context gate can capture useful relationship-strength variation without edge identities.
- Named programs form a useful intermediate scale between genes and phenotype.
- Effect estimation should precede population emission in this development sequence.

## 4. Which claims will P0 test?

- Whether signed scalar propagation predicts held-out functional-program responses.
- Whether curated graph evidence beats matched randomized graphs.
- Whether edge-evidence gating and then context conditioning add value.
- Whether the mechanistic arm beats EMP-E2-R2 or adds complementary information through FUS-F0.
- Whether benefit depends on D1–D3 support and MC0–MC3 mechanistic coverage.

## 5. Which mathematical properties are guaranteed by construction?

- Nonzero mechanistic-edge signs are preserved.
- Zero gate logits initialize identity gates.
- Scalar propagation is bounded in \([-1,1]\) under the stated parameter ranges.
- The CRISPRi target remains clamped at \(-\kappa\) for every step.
- Zero intervention produces zero mechanistic response.
- Positive family calibration cannot reverse signs.
- EMP-E2-R2 and FUS-F0 are convex combinations under their stated eligibility conditions.

## 6. Which biological assumptions remain unproven?

- That curated signs apply in each target context.
- That available graphs have sufficient coverage and correct directionality.
- That scalar activity flow represents the relevant biology.
- That transcriptome-derived program scores capture the functional state needed for prediction.
- That non-targeting control features contain enough information to condition cross-context effects.
- That the selected D1–D3 datasets and canonical contexts are comparable after frozen preprocessing.

## 7. What result would falsify the main P0 hypothesis?

The hypothesis is falsified if the signed mechanistic ladder fails the prespecified improvement rule against EMP-E2-R2 and does not distinguish curated from matched randomized graphs in adequately covered MC2–MC3 targets. This conclusion remains conditional on validated data and program resources.

## 8. What evidence would justify moving beyond P0?

Reproducible improvement in a majority of outer contexts, supported in at least two program families or by a strong prespecified D3 benefit; concentration of benefit in mechanistically covered strata; degradation under randomized graph controls; stability across three seeds; and a passing leakage audit. Those results would justify testing learned programs or richer molecular states while preserving the same evidence boundaries.
