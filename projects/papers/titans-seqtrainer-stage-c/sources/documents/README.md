# Source documents

Evidence was read from the internal SeqTrainer Stage C Google Drive folder on
2026-08-08. The report paraphrases these artifacts; no raw checkpoint or large
training-history file is duplicated in Git.

The scientific foundation is the local frozen C16 package:

- Article: `/Users/gonzalovidal/Gonzalo/DRAGGONLab/SeqTrainer/artifacts/stage_c_c16_scientific_package/C16_Titans_DNA_Generation_Research_Article.pdf`
- Package: `/Users/gonzalovidal/Gonzalo/DRAGGONLab/SeqTrainer/artifacts/stage_c_c16_scientific_package`
- Article SHA-256: `1facc61faf0e294586d64a0839fc6eb88a18b7a761f080dd19ca24e0cfb7ce36`
- Dataset fingerprint: `2fbdb870606e6fb1ce0f6750524726d041474be5081da2cb2316948bc12a2ee9`
- C16 checkpoint SHA-256: `21898362291f4fd1e6aafcfbe47e8b05dbe69e5c8036e6ae7927a6ac24ac4541`

The seven package figures were copied byte-for-byte to
`figures/generated/`; the decoding-ablation CSV was copied to
`data/processed/c16-decoding-ablation.csv`. Their upstream provenance remains
the package `BUILD_MANIFEST.txt` and `DATA_PROVENANCE.md`.

| Evidence | Drive artifact | Role |
|---|---|---|
| Stage C v3 protocol | `1yqKEuOl9CGxEuUmyQk7b6-tufdaZOKxj` | hypotheses, run matrix, claim limits |
| C16 run folder | `1vT7b0AHRD9kOetICBkrAtkCyTyYFw6L_` | completed run and validation |
| C16 memory probe | `1LRPiLxHwBys3h4pUr71Kr7MFkaGd1YdN` | immediate and delayed memory metrics |
| C16 generation evaluation | `1XUGIljAT3UzHI6NyH8ALjWTcQs8nlo8k` | generation diagnostics and limits |
| C16 decoding report | `1Karou0agt3U_U0_e74nlaVOAFukhZUiD` | exploratory decoding ranking |
| C19 run folder | `1fQcTBXERBQCbhYD-i3YHK8_IlalM3Ec7` | training history and configuration |
| C19 evaluation registry | `13gOpNcXbMv3rBbO6iN7yeXzl8n_64Pxt` | staged checkpoint and first smoke attempt |
| C19 generation review | local artifact `stage_c_c19_generation_review_20260807` | step-26,250 generation smoke and Prodigal calibration |
| C19 cumulative review | local artifact `stage_c_c19_review_20260808_cumulative` | step-36,979 learning, memory, evaluation, and generation synthesis |

The cumulative review was read from
`/Users/gonzalovidal/Gonzalo/DRAGGONLab/SeqTrainer/artifacts/stage_c_c19_review_20260808_cumulative`.
Its briefing SHA-256 is
`f0930419e248c0f1ca97936a83bc13c384e31643a2b9840e1abf194e7aae78da`.
The learning- and memory-dynamics figures were copied byte-for-byte into
`figures/generated/`; their SHA-256 values are
`4fa3501b41e252fbf8004ca844efe8708c3e511fcc6866eeb1ea1369df2432f8`
and `25a51120283d02bd5de442a745ca9e06c000f379d09ddd696866be7d2557821e`.

Root folder: <https://drive.google.com/drive/folders/1vygqdWpiV7KDkTZLz4H_Gzc4tnz333GR>
