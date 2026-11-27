# P4 final practical teaching notes

## Timing and purpose

Toolkit 20 min; toggle 55; repressilator 60; FitzHugh–Nagumo 40; Selkov 30;
coursework synthesis 15; two 10-minute breaks. Allow predictions and discussion,
then reveal complete worked reasoning. There is no independent-transfer exercise.
The Selkov investigation is split into short sections for navigation; its printed
subsection count does not imply additional time beyond the 30-minute allocation.

## Teaching contract

Connect each equation term to biology and each plot to its question. Distinguish
state perturbations, frozen sweeps, carried-state sweeps and sudden parameter
changes. Separate equilibrium existence, local recovery and basin selection.
Trace/determinant applies in two dimensions; use the full spectrum in three.
A local Hopf candidate is not a criticality or global-orbit classification.
Use corrected samples only where closure, nonzero amplitude and stability pass.
Do not bridge failed points. Explain why normalized arrows omit speed and why
projected trajectories can cross. Explain all states, not just the plotted peak.

The toggle uses a new, explicitly labelled parameter variant (Hill exponents 2,
alpha2=3), making both folds readable. It does not silently reuse P2 settings.
FitzHugh–Nagumo is phenomenological: no measured voltage/time calibration or
specific ion-channel identity is claimed. Selkov pools are effective variables.

## Assessment mapping

The lecturer-supplied Second coursework/Coursework.docx was inspected directly.
Biology/assumptions 10%, literature 15%, time dynamics 20%, phase planes 20%,
bifurcation analysis 25%, presentation 10%. Teach parameter justification,
comparison of like evidence, and observation/check/meaning/limitation paragraphs.
The current supplied brief limits AI use to spelling/grammar corrections of the
student's own work. Lecturer examples do not broaden that policy.
No assigned-model calculations or allocation records are included.

## Reproduction and provenance

Run assemble_p4.py, generate_p4_clinic.py and validate_p4_clinic.py with
scripts/python.sh. Notebook calculations are the source of figure exports;
assemble_p4.py writes only the added LaTeX teaching frames. The main deck remains
src/p4-coursework-skills-clinic.tex. All sources use the shared DRAGGON theme.
Primary model origins: Gardner et al. (2000), doi:10.1038/35002131;
Elowitz and Leibler (2000), doi:10.1038/35002125;
FitzHugh (1961), doi:10.1016/S0006-3495(61)86902-6;
Che Fru et al. (2015), doi:10.1088/0031-9155/60/24/9215, equation 3.
Teaching reductions and synthetic calculations are distinguished from experiments.
No external images are reused. No environment or lockfile changes are required.
Fresh execution evidence and render provenance belong to the validation reports;
old report checksums must not be interpreted as validating revised sources.
Remote Colab and actual classroom pacing remain not_run.

## Numerical choices after review

The toggle branch is parameterized exactly by u, including both folds and the
saddle segment, rather than numerically tracking roots through the folds.
Repressilator periodic samples are independently seeded from late event-located
maxima and corrected with high-accuracy shooting; variational integration checks
closure and Floquet multipliers. Coarse package continuation skipped three intended
samples, so it is not used to substantiate this figure. The displayed samples do
not establish a complete periodic branch or its connection to onset. Selkov retains
the validated teaching-package continuation example.

Separate native row figures preserve readable labels without cropping axes or
text. The full matrix figures remain available in the notebook. Neuronal portraits
share w limits -1 to 3.2, containing every displayed equilibrium.

Inspected brief SHA-256: `b084ce3a4bb91a00ee6300c7a2948ec0443432d582c56d037920b31365870ee5`.

Primary-source check: Elowitz and Leibler, Box 1 (p. 337), explicitly models three mRNAs and three proteins. The P4 reduction is distinguished from that six-state system. Full paper checked at https://www.dna.caltech.edu/cbsss/pdf/ElowitzM/Repressilator.pdf on 2026-11-27.

## Claim and evidence map

| Claim taught | Numerical evidence | Citation role and limit |
|---|---|---|
| Toggle memory and switching | Three low-residual balances, Jacobian signs, validated folds, warm-start sweeps and carried-state pulses | Gardner et al. supplies circuit provenance; our Hill-2 parameters and thresholds are synthetic calculations. |
| Repression-ring rhythms | Three-state traces, full state space, analytical eigenvalues, five corrected cycles and variational stability | Elowitz and Leibler supplies experimental circuit provenance; its six-state model is distinct. |
| Neuronal excitability and repetitive firing | Matched traces/portraits, unique balances, state kicks, current steps and longer/tighter integrations | FitzHugh supplies phenomenological excitation/recovery provenance; no ionic identity or measured voltage calibration is claimed. |
| Metabolic onset and cessation | Rate-balance derivation, matched pools/portraits, local stability and corrected periodic samples | Che Fru et al., equation 3, supplies the exact teaching equations; our calculations do not establish a causal hypoxia mechanism. |

Take breaks after the toggle block and after the repression-ring block. In each
worked block ask students to predict, inspect the result, then explain what the
calculation supports and what additional evidence would be needed. All numerical
answers are public; these pauses are discussion, not unfinished transfer tasks.
