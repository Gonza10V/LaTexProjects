# Engineering biology from sequence to signal

Eight-slide, 16:9 DRAGGON Lab Beamer presentation introducing Gonzalo Vidal's research and the SEMTM0003 **Sequence-to-Signal** programmable RNA biosensor project. Source: `src/main.tex`; spoken script: `speaker-notes.md`. Slide 4 explains the toehold mechanism using a cited figure supplied by the presenter. Slide 5 embeds a rendered copy of the presenter-supplied project SVG archived in `sources/images/`; the other graphics are editable TikZ. Slide 7 gives sourced economic context for possible crop and public-health uses, with an evidence ledger in `sources/documents/impact-evidence.md`.

Build from the repository root with:

```sh
./scripts/build-project.sh slides ai-aided-biodesign-introduction
./scripts/check-latex-log.sh projects/slides/ai-aided-biodesign-introduction
```

The deliverable PDF is `build/slides/slides.pdf`. The project uses Arial, an existing system font, because the pinned local Tectonic cache lacks some Latin Modern optical-size files; builds on other hosts need an available Arial font or a compatible font substitution. This deck has no bibliography processor dependency; source links and claim status are in the speaker notes.
