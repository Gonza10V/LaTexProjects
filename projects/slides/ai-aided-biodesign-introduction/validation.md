# Build and visual verification

- Checked: 2026-10-20.
- Git base: `da663fc`; this new project is untracked in the existing dirty worktree.
- Compiler: repository wrapper, Tectonic 0.17.0, pinned `tlextras-2022.0r0` manifest.
- Build: `./scripts/build-project.sh slides ai-aided-biodesign-introduction` — pass.
- Log: `./scripts/check-latex-log.sh projects/slides/ai-aided-biodesign-introduction` — pass; no overfull or underfull boxes or missing characters in the final log.
- PDF: `build/slides/slides.pdf`, eight pages (Ghostscript rendering), SHA-256 `0112388207c8b03948fdcc1065d9f134fc5eb28bd4dab80dd012e0a6adc13258`.
- Visual check: all eight pages rasterized at 140 dpi with Ghostscript and inspected. The new slide 4 displays the presenter-supplied Nature Figure 1 as the main visual, with “Figure 1.” at the start of the mechanism caption and a linked source citation aligned to the lower-right content edge. Its labels are readable, and the caption, citation and standard footer do not overlap. Slide 5 carries the Figure 2 caption below its SBOL Visual diagram and now specifies an approved 125–500 bp safe viral sequence with PVY as an example. Slide 6 consistently specifies 18 planned circuits and states that cell-free porting is optional. Slides 1–3 and 7–8 retain their prior layouts; the footer now numbers interior slides against eight pages. No clipping or overlap was observed.
- Font portability: the local pinned cache lacks Latin Modern files used by small text. The deck specifies the already installed Arial family; Tectonic warns that another host needs the same font or a deliberate compatible substitution. No toolchain or cache was installed or changed.
