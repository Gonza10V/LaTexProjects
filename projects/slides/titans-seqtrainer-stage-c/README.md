# Slide project

Build this 16:9 presentation from its directory with:

```bash
tectonic -X build --keep-logs
```

Tectonic's v2 workspace reads the document entry point from `src/main.tex`.
For a printable version, add the `handout` option to that document class,
rebuild, and inspect overlays that collapse onto one page. Keep one
primary claim per frame and move discussion-only detail into backup slides.
