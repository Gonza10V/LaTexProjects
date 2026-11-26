# Build evidence

Rebuilt 2026-10-20 with the repository-local wrapper after refocusing the Learn phase on a target-RNA Hill-function dose response, adding standards-enabled FAIR practice and the Vitalis et al. reference, and removing the closing course-note panel.

| Item | Evidence |
|---|---|
| Source of record | `src/main.tex` |
| Compiler | Tectonic 0.17.0 |
| Command | `./scripts/build-project.sh paper semtm0003-rna-sensor-student-handoff` |
| Log check | `./scripts/check-latex-log.sh projects/papers/semtm0003-rna-sensor-student-handoff` — pass |
| PDF | `build/paper/paper.pdf` |
| PDF SHA-256 | `df56eeafce547dacd3d62d66c8c0a8df798dc2ef98773ce337c720d24c50443f` |
| Page count | 2 (`paper.log`: `Output written on paper.xdv (2 pages, 81592 bytes)`) |
| Visual check | Both A4 pages rasterised at 160 dpi with Ghostscript and inspected: figure labels and all text legible, with no clipping or margin overflow. Page 2 has no closing course-note panel. |
| Revision | `da663fc33ef435748efc9a63ec4a5ccff1a2d4e2` |
| Worktree state | Pre-existing dirty worktree: 20 status lines; status digest `4a48c74db68e7d295aaa3b202b5c7ba9404a9668ea4146ca3d43ddb85fce0662`. |

The initial cache was unavailable to the sandbox, so the normal pinned build was allowed to populate only the declared `tlextras-2022.0r0` cache. No compiler, dependency, lockfile, or toolchain version was changed.
