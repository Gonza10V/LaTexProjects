# Canonical P1/P2 student notebooks — validation record

**Current release evidence:** see [P1/P2 canonical teaching release](p1-p2-current-release.md).
The counts and checksums below describe the earlier exercise-heavy checkpoint;
the current student notebooks retain the full worked core and leave only the
FHN/Brusselator transfer RHS as runnable placeholders.

Validated 2026-10-03 (America/Denver) in the existing project Python 3.12.13 environment. The new student notebooks are generated from the instructor cell IDs by `scripts/generate_canonical_students.py`. Each source notebook is unexecuted and uses inline figure display by default. Colab setup pins the reviewed `pySEMTM0009` commit `4e8ae8d47ad1e2b2b578b4ce6617ea5e604a4aee`.

| Artifact | SHA-256 |
|---|---|
| `notebooks/student/p1-reduced-neuron-foundation.ipynb` | `7056dcb5e5634ec2e8ed8fc770ae22dc816ae1024a2767894b6af64add1ce7a3` |
| `notebooks/student/p2-genetic-switches-oscillators-transfer.ipynb` | `ba6cc8efcd6a1be7025df514b63428a31ec02d7f753e19bbba2b7441380db866` |
| `build/p1-reduced-neuron-foundation/p1-reduced-neuron-foundation.pdf` | `9ceffb88c5c883774890ba92243981cfe68a64f9347b7d12098146015ec840cf` |
| `build/p2-genetic-switches-oscillators-transfer/p2-genetic-switches-oscillators-transfer.pdf` | `574c0986b7fcc1523798a4b3929eb85fd680c2328fa33eae4295f17f07c0128e` |

## Checks performed

- `./scripts/python.sh scripts/generate_p1_instructor.py`, `scripts/generate_p2_instructor.py`, and `scripts/generate_canonical_students.py`: passed.
- `./scripts/python.sh scripts/validate_canonical_students.py`: passed. Temporary copies of both untouched student notebooks executed top to bottom in clean kernels; P1 produced 12 explicit TODO messages and P2 produced 15. No execution errors, source mutation, duplicate IDs, instructor-only tags, or prefilled outputs were found.
- Filled-in fixtures created in memory by replacing exercise cells with their instructor counterparts: P1's 12 exercise cells and P2's 15 exercise cells executed end to end without errors. The P2 fixture supplied the package Brusselator as the reference RHS. These fixtures were not released.
- `./scripts/python.sh scripts/validate_p1.py` and `./scripts/python.sh scripts/validate_p2.py`: passed after instructor regeneration. P1 retained its 11 inline/export figure parity checks; P2 reported 42 cells and 21 figures. Separate validation evidence is in `p1-validation-evidence.json` and `p2-validation-evidence.json`.
- `./scripts/python.sh -m pytest -q`: 25 passed.
- `./scripts/export_student_release.sh`: passed. The allowlisted `build/student-release/` contains 22 files, including the canonical P1/P2 notebooks and decks plus legacy P3 material. The legacy P1/P2 source notebooks and decks remain in the repository but are absent from this bundle.

The deck PDFs were compiled and visually inspected in the preceding P1/P2 validation cycle; their source did not change during this student-notebook cycle. Fresh remote Colab execution remains `not_run`. No environment installation or dependency sync was performed.
