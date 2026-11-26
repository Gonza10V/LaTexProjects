# Changelog

All notable changes to the DRAGGON Lab LaTeX infrastructure are recorded here.

## [0.1.4] - 2026-08-10

### Changed

- Made list markers inherit their containing block accent: violet in standard
  blocks, green in alert blocks, and orange in example blocks.
- Kept standalone list markers on the dark-purple `#5549B7` accent.

## [0.1.3] - 2026-08-10

### Changed

- Set standard slide block headers to EVA violet `#995CD0`.
- Set itemize and enumerate markers to the dedicated bullet accent `#5549B7`.

## [0.1.2] - 2026-08-09

### Changed

- Recast the shared color system around an EVA-01-inspired palette: violet
  `#995CD0`, biological green `#8EDF5F`, orange `#EC7744`, deep violet
  `#554987`, and near-black purple `#201D30`.
- Kept violet and green as the main structural pair while reserving orange for
  sparse secondary and example accents.

## [0.1.1] - 2026-08-08

### Changed

- Made the frame-title accent boundary follow the shared slide margin: violet
  now spans the usable content region and green marks only the right-side
  no-content margin.
- Added `\DRAGGONSetSlideMargin{<length>}` to keep slide content margins and
  the title-rule boundary synchronized.

## [0.1.0] - 2026-08-07

### Added

- Tectonic-first paper and 16:9 Beamer templates.
- Shared scientific style and DRAGGON Beamer theme.
- Safe Make-based project scaffolding and build commands.
- Project-local data, figure, and source-provenance structure.
- GitHub Actions builds with PDF and log artifacts.
- Authoring, release, and submission guidance.
