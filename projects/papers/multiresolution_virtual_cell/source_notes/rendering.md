# Rendering record

- Scientific source format: Markdown, with a publication-form LaTeX edition in
  `src/`.
- Figure formats: editable Mermaid design sources and native vector TikZ sources.
- LaTeX engine: Tectonic 0.17.0, official macOS x86_64 release; binary SHA-256
  `7c90ef5b6ddb1eb1937e4337add5237b79338e4b9676459fa91187d24d6cdf80`.
- Bundle: repository-pinned
  `https://data1.fullyjustified.net/tlextras-2022.0r0.tar`.
- Reproducibility epoch: `SOURCE_DATE_EPOCH=1786060800`.
- Cache directory used for this build: `/private/tmp/tectonic-vcc-cache`.
- Initial cache-populating command:
  `tectonic -X build --keep-logs`.
- Authoritative offline validation command:
  `tectonic -X build --only-cached --keep-logs`.
- PDF output: `build/paper/paper.pdf` (15 pages; 12 before appendices).
- PDF SHA-256:
  `b4b731f47acc53ce16a9a6126f4e12eacf06c6cdcabe7c6fad4e368ef78a1be6`.
- PDF structural validation: passed with Ghostscript 9.50 using the `nullpage`
  device.
- Visual inspection: all 15 pages rasterized with Ghostscript and inspected;
  titles, equations, tables, captions, and all five figures are legible with no
  clipping.
- Log audit: no overfull or underfull boxes, unresolved references, undefined
  citations, or compilation errors. Two informational `unicode-math` command
  override notices originate in the shared lab style stack.

All figure captions preserve their conceptual, proposed, or future-roadmap
status; the compiled document contains no claimed P0 results.
