# Virtual Cell Challenge advances

DRAGGON Lab presentation describing the 2026 challenge, its validation and
final-test design, a data/teacher strategy, Gonzalo Vidal's seven implemented
model families, evidence status, and next experiments. Challenge facts were
checked against the Arc Institute 2026 announcement and official VCC CLI guide
on 11 September 2026; implementation claims were checked against the local
`VirtualCellChallenge/Gonzalo` source tree and documentation.

## Build

Build this 16:9 presentation from its directory with:

```bash
tectonic -X build --keep-logs
```

Tectonic's v2 workspace reads the document entry point from `src/main.tex`.
For a printable version, add the `handout` option to that document class,
rebuild, and inspect overlays that collapse onto one page. Keep one
primary claim per frame and move discussion-only detail into backup slides.

The shared theme uses an 8 mm content margin. The title rule is violet through
the right content boundary and green only across the no-content right margin.
To change both the content margins and this boundary for a deck, place the
following after `\usetheme{DRAGGON}`:

```tex
\DRAGGONSetSlideMargin{10mm}
```
