# DRAGGON Lab LaTeX, Tectonic, and Beamer Engineering Guide

> Archived repository-design research used to establish the v0.1.0 template system.

## Executive summary

For DRAGGON Lab, I recommend treating LaTeX as a **versioned scientific-document build system**, not merely as a typesetting program. The lab should separate four concerns: scientific content, reusable lab conventions, the build environment, and publisher-specific submission formatting. That separation is the central design principle of the templates produced here.

As of this review, **Tectonic 0.17.0**, released July 27, 2026, is the current Tectonic release. Tectonic is a self-contained TeX/LaTeX engine derived from XeTeX and TeX Live; it automatically obtains required support files, automatically performs the required TeX/bibliography reruns, supports Unicode and OpenType fonts, and has an explicit bundle concept intended to make document builds reproducible. citeturn15view1turn19view0 Beamer remains the appropriate default for DRAGGON scientific presentations: its current manual is version 3.77 and it provides themes, overlays, handout generation, wide-screen aspect ratios, and integration with PGF/TikZ. citeturn16search2turn16search6

My recommended DRAGGON architecture is therefore:

**Tectonic + XeTeX semantics for routine lab authoring → Beamer for talks → biblatex/Biber for lab-controlled bibliographies → conventional publisher classes/toolchains for submission → LuaLaTeX as a parallel profile when formally tagged accessible PDF is required.**

That last qualification is important. The current LaTeX accessibility/tagging project supports pdfLaTeX and LuaLaTeX and explicitly recommends LuaLaTeX for new accessible documents, whereas Tectonic is XeTeX-derived. Therefore, **Tectonic should not be DRAGGON's only compilation target when PDF/UA or equivalent tagged-PDF compliance is a hard deliverable**. That conclusion is an inference from the two projects' current documented engine support. citeturn15view5turn15view1turn24search1

I created a first complete DRAGGON template kit, version **0.1.0**, containing four templates, shared style files, Tectonic manifests, GitHub Actions, GitLab CI, a Docker deployment pattern, build scripts, a release checklist, licensing, and versioning files:

**[Download the complete DRAGGON LaTeX template kit — ZIP](sandbox:/mnt/data/draggon-latex-template-kit-v0.1.0.zip)**  
**[Download the complete DRAGGON LaTeX template kit — tar.gz](sandbox:/mnt/data/draggon-latex-template-kit-v0.1.0.tar.gz)**

The four minimal examples were compiled successfully and warning-free with **XeLaTeX + Biber** in the available validation environment. That is a strong compatibility check because Tectonic inherits XeTeX semantics. I was **not able to execute Tectonic itself in this runtime** because the executable was not installed and the execution container had no outbound package-install network access. The `Tectonic.toml` manifests were instead checked structurally against the current official V2 specification and parsed successfully as TOML. Tectonic CI should therefore be considered the final runtime gate once this repository is pushed.

The most important engineering recommendations are:

| Decision | DRAGGON default | Reason |
|---|---|---|
| Routine manuscript engine | **Tectonic 0.17.x, pinned** | Small installation surface, automatic reruns/dependency acquisition, Unicode/OpenType, bundle-based reproducibility. citeturn15view1turn21search16 |
| Presentation class | **Beamer, 16:9** | Mature scientific presentation model, overlays, handouts, themes, PGF integration. citeturn16search2turn8view1 |
| Internal bibliography | **biblatex + Biber** | Full UTF-8 and much more configurable bibliography processing than legacy BibTeX. citeturn21search1turn21search5 |
| Publisher bibliography | **Whatever the journal requires** | APS/REVTeX, for example, requires natbib; publisher requirements override lab conventions. citeturn15view6 |
| Fonts | **Unicode stack; TeX-distributed/vendored fonts only** | Tectonic/XeTeX supports OpenType; avoiding arbitrary host fonts improves portability. citeturn16search11turn24search28 |
| Figures | **PDF/SVG-derived vector output + source; TikZ/PGFPlots where beneficial** | PGF/TikZ is source-controlled and PGFPlots directly generates publication-quality plots. citeturn21search2turn21search30 |
| Shell escape | **Off by default** | Tectonic explicitly documents shell escape as insecure, non-portable, and strongly discouraged. citeturn17view1 |
| Accessible PDF | **Parallel current LuaLaTeX profile** | The current LaTeX tagging implementation targets pdfLaTeX/LuaLaTeX and recommends LuaLaTeX for new documents. citeturn15view5turn24search1 |
| Submission | **Publisher template, clean build** | APS, IEEE, and Springer Nature distribute or require their own authoring formats; these should supersede lab formatting at submission. citeturn15view6turn9search2turn15view7 |

The lab style deliberately contains **configurable placeholders** for colors, URLs, logo and institutional identity. Nothing in the generated palette should be interpreted as an established DRAGGON brand guide.

## LaTeX stack and engine choice

A useful mental model is that **LaTeX, engine, build driver, bibliography processor, and document class are different layers**. A manuscript might use the LaTeX format, run on XeTeX, be orchestrated by `latexmk`, use Biber for bibliographies and use `article` as its document class. Tectonic combines several of those operational layers: it is a self-contained TeX/LaTeX system built around XeTeX-derived processing and TeX Live support files, while `latexmk` is instead an external build driver that invokes conventional engines and ancillary tools. citeturn15view0turn24search0

**Tectonic.** Tectonic's most important practical differentiator is not typographical quality—the underlying XeTeX ecosystem already provides that—but **build orchestration and dependency handling**. It automatically downloads support files as needed, uses bundles to define the support-file universe, reruns TeX and bibliography stages until necessary processing is complete, normally suppresses intermediate files, and supports a workspace-oriented V2 interface through `Tectonic.toml`. citeturn15view1turn16search21turn17view1

**XeLaTeX.** XeTeX natively uses Unicode and modern OpenType, TrueType, and AAT fonts, including OpenType mathematics fonts. `fontspec` provides the standard LaTeX font interface for XeLaTeX and LuaLaTeX. citeturn24search28turn16search11 Tectonic therefore fits naturally with a Unicode-first DRAGGON source policy.

**LuaLaTeX.** LuaTeX extends pdfTeX with embedded Lua, uses UTF-8 as its default input encoding, and supports modern OpenType/TrueType text and mathematics fonts. citeturn24search32 Its strategic importance for DRAGGON is increasing because the current LaTeX tagged-PDF work recommends LuaLaTeX for new accessible documents. citeturn15view5

**pdfLaTeX.** pdfTeX directly generates PDF and remains extensively supported by journal workflows and legacy classes. citeturn24search20 It remains valuable as a **submission-compatibility target**, even though it is not the best default for a new lab-wide Unicode/OpenType authoring system.

**latexmk.** `latexmk` is not an engine. It determines dependencies and issues the required LaTeX, bibliography, indexing and other commands, supports pdfLaTeX and other engine paths, and automatically recognizes Biber versus BibTeX in current versions. citeturn24search0turn24search4 It should remain in the DRAGGON toolbox as the conventional-TeX validator.

| System | Native Unicode / modern fonts | Build orchestration | Dependency model | Strongest DRAGGON use | Main limitation |
|---|---|---|---|---|---|
| **Tectonic** | Yes; XeTeX-derived, OpenType capable. citeturn15view1 | Integrated automatic TeX/bibliography reruns. citeturn15view1 | Downloads needed files from a pinned/selected bundle. citeturn15view1turn17view1 | Default lab authoring and CI | Bundle freshness, some external-tool workflows, XeTeX accessibility limitation |
| **pdfLaTeX** | Modern LaTeX accepts Unicode source, but pdfTeX itself is the traditional PDF engine rather than the `fontspec` OpenType path. citeturn24search20turn16search11 | External driver normally needed | TeX Live/MiKTeX installation | Publisher/legacy compatibility | Less natural modern-font workflow |
| **XeLaTeX** | Excellent; Unicode + OpenType/TrueType/AAT. citeturn24search28 | Normally `latexmk` or scripts | TeX installation | Direct compatibility/reference build for Tectonic documents | No Tectonic-style bundle/download orchestration |
| **LuaLaTeX** | Excellent; UTF-8 + OpenType/TrueType and programmable Lua layer. citeturn24search32 | Normally `latexmk` or scripts | TeX installation | Accessibility, advanced automation, future secondary DRAGGON target | Larger conventional TeX environment |
| **latexmk + engine** | Depends on engine | Excellent external orchestration. citeturn24search0 | Conventional TeX installation | Publisher validation and development fallback | Reproducibility depends on controlling the TeX distribution separately |
| **upTeX/upLaTeX** | Specialized Unicode pTeX path | Conventional | TeX distribution | Japanese/CJK-specialized workflows | Not justified as the general DRAGGON default |

The right conclusion is not that Tectonic “wins” every category. It is that **Tectonic is unusually well matched to DRAGGON's internal scientific-engineering workflow**, while conventional TeX Live engines should remain explicit secondary build profiles.

A particularly important limitation is Tectonic's bundle lifecycle. The official V2 specification makes the bundle URL part of `Tectonic.toml` and says `tectonic -X new` populates the current recommended default. citeturn17view1 However, an open Tectonic project issue reported that the default remained `tlextras-2022.0r0.tar` and asked for newer TeX Live bundles; the source repository contains newer bundle-related work, including a TeX Live 2024 bundle. citeturn22search5turn25search0 **This is the clearest current weakness in a Tectonic-first reproducibility strategy:** pinning an old bundle is reproducible, but reproducibility and currency are different properties.

The generated kit therefore pins the known stable bundle rather than pretending that an undocumented newer public URL exists. The maintenance policy below explicitly treats the **Tectonic binary, Tectonic bundle, and Biber version as one tested compatibility unit**.

For Beamer, DRAGGON should standardize on **16:9 (`aspectratio=169`)**. Beamer directly supports this aspect ratio, as well as handout and article modes. citeturn7view1turn7view3 The Beamer manual's presentation-design guidance is also valuable: it recommends thinking about global presentation structure and gives roughly one frame per minute as an initial planning heuristic rather than a rigid law. citeturn8view0

## Authoring standards for DRAGGON

The lab should standardize **semantics before appearance**. Authors should write “this is an equation,” “this is a vector,” “this is a quantity,” “this is a citation,” and “this is a cross-reference,” rather than manually encoding how those objects look. That approach is what permits a manuscript to migrate from a DRAGGON authoring template into REVTeX, Springer Nature, IEEE or another publisher class without rewriting the science.

**Project structure.** Keep text, figures, bibliography data, styles and generated output separate. A scientific repository should have one clear root document, one bibliography database per manuscript unless there is a compelling reason otherwise, source-controlled figure-generation inputs, and an ignored build directory. Tectonic's own document model uses a `src` subdirectory and a build directory and allows shared search paths through `Tectonic.toml`. citeturn16search9turn17view1

The supplied repository uses:

```text
draggon-latex/
├── VERSION
├── CHANGELOG.md
├── LICENSE
├── README.md
├── Makefile
├── .editorconfig
├── .gitignore
├── .gitlab-ci.yml
├── .github/
│   └── workflows/
│       └── latex.yml
├── docs/
│   └── CHECKLIST.md
├── docker/
│   └── Dockerfile
├── publisher-profiles/
│   └── README.md
├── scripts/
│   ├── build-all.sh
│   └── classic-validate.sh
├── tex/
│   ├── draggonlab.sty
│   └── beamerthemeDRAGGON.sty
└── templates/
    ├── journal-article/
    │   ├── Tectonic.toml
    │   └── src/
    │       ├── main.tex
    │       ├── references.bib
    │       └── figures/
    ├── short-paper/
    │   ├── Tectonic.toml
    │   └── src/...
    ├── lab-talk/
    │   ├── Tectonic.toml
    │   └── src/...
    └── conference-talk/
        ├── Tectonic.toml
        └── src/...
```

**Package selection.** A package should enter `draggonlab.sty` only when it satisfies at least two criteria: it is used across multiple document types, it expresses a lab-wide semantic convention, and its maintenance/engine compatibility is good. Document-specific layout packages belong in the document preamble. This avoids the classic “kitchen sink preamble” that becomes impossible to migrate into publisher classes.

The current shared layer therefore provides Unicode fonts, Unicode mathematics, `microtype`, `siunitx`, `booktabs`, graphics/color, `csquotes`, and `listings`, together with a small number of semantic mathematics macros.

**Fonts.** `fontspec` is the correct interface for advanced fonts under XeLaTeX and LuaLaTeX, while `unicode-math` provides the corresponding Unicode/OpenType mathematics layer. citeturn16search11turn16search7 The DRAGGON default should *not* silently choose “whatever font with this name happens to be installed on the author's laptop.” Either use fonts carried by the controlled TeX environment or vendor redistributable fonts and pin their versions. Host-dependent fallbacks defeat reproducible PDF output.

The current style intentionally leaves the TeX distribution's Unicode-compatible Latin Modern defaults in place instead of imposing an unverified DRAGGON corporate typeface. When DRAGGON has approved fonts, the appropriate customization point is:

```latex
% tex/draggonlab.sty

\RequirePackage{fontspec}
\defaultfontfeatures{
  Ligatures = TeX,
  Scale     = MatchLowercase
}

% Add only after the exact font files and licenses are controlled:
% \setmainfont{DRAGGON Serif}[Path=fonts/, ...]
% \setsansfont{DRAGGON Sans}[Path=fonts/, ...]
% \setmonofont{DRAGGON Mono}[Path=fonts/, ...]

\RequirePackage{unicode-math}
% \setmathfont{Approved OpenType Math Font}
```

**Bibliographies.** Internally, biblatex + Biber should be the default. Biblatex is a substantial reimplementation of LaTeX's bibliography facilities, and Biber is its preferred backend; Biber supports full UTF-8, sophisticated sorting and other advanced bibliography transformations. citeturn21search1turn21search5turn21search13 Tectonic's V2 interface can invoke external bibliography tools and specifically prefers a `tectonic-biber` executable over `biber` when available, which is intended to help avoid Biber/biblatex version mismatches. citeturn21search0

| Property | biblatex + Biber | natbib + BibTeX |
|---|---|---|
| Unicode bibliography processing | Strong; Biber supports full UTF-8. citeturn21search5 | Legacy BibTeX is much more limited for modern multilingual processing |
| Formatting control | Very high; formatting is largely handled in LaTeX with a highly configurable backend. citeturn21search13 | Mature but substantially style-file driven |
| Citation modes | Numeric, author-year and extensive custom schemes | Excellent traditional numeric/author-year support |
| Tectonic use | Supported through external Biber integration in V2. citeturn21search0 | Tectonic contains traditional bibliography-processing support. citeturn15view1 |
| Publisher acceptance | Mixed; verify journal | Extremely common in established publisher classes |
| DRAGGON policy | **Default for lab-controlled documents** | **Use whenever publisher template requires it** |

APS provides the canonical example of why this distinction matters: REVTeX 4.2 is the supported submission package for several APS/AIP-family workflows and explicitly requires natbib 8.31a or later. citeturn15view6 A DRAGGON manuscript should therefore not fight REVTeX in order to preserve an internal biblatex preference.

**Cross-references.** Use labels with stable semantic names such as `fig:transfer-function`, `eq:kinetics`, `tab:screen-results`, and `sec:limitations`. `hyperref` turns document cross-references into hypertext links, while `cleveref` can infer and format the referenced object type. citeturn24search5turn16search3 The default manuscript sequence is therefore:

```latex
\usepackage{hyperref}
\usepackage[nameinlink,noabbrev]{cleveref}

...

\begin{equation}\label{eq:objective}
  J(\theta)=\sum_i r_i(\theta)^2
\end{equation}

As shown in \cref{eq:objective}, ...
```

Hard-coded prose such as “see Equation 3” should not appear in source.

**Mathematics and quantities.** DRAGGON should define recurring scientific concepts as macros—vectors, matrices, differential operators, expectation operators, biological construct names where appropriate—rather than repeatedly changing formatting in individual equations. `unicode-math` supplies Unicode mathematics for XeLaTeX/LuaLaTeX, and `siunitx` should be the house tool for physical quantities and units. citeturn16search7

For example:

```latex
\newcommand{\vect}[1]{\symbf{#1}}
\newcommand{\diff}{\mathop{}\!\mathrm{d}}
\DeclareMathOperator{\E}{\mathbb{E}}

\[
  \E[X]
  =
  \int x\,p(x)\,\diff x
\]

A concentration of \SI{10}{\micro\mole\per\liter}.
```

**Graphics.** TikZ/PGF and PGFPlots are excellent when the figure is fundamentally a schematic, graph, small mathematical plot or diagram that benefits from being version-controlled as text. PGF provides the graphics layer and TikZ syntax; PGFPlots builds plotting facilities on top of PGF/TikZ. citeturn21search30turn21search2

Do not, however, make the main manuscript compile ten minutes of dense PGFPlots every edit. Expensive figures should have a reproducible generation stage that produces stable PDF/SVG-derived assets. PGF/TikZ supports externalization mechanisms precisely to reuse separately generated graphics. citeturn13search1turn13search25

This matters especially for Tectonic because its workspace configuration disables shell escape by default and its documentation calls shell escape insecure, non-portable, and strongly discouraged. citeturn17view1 The DRAGGON policy should be:

```text
analysis code/data
      ↓
figure source
      ↓
controlled figure-generation job
      ↓
PDF/PNG artifact
      ↓
main LaTeX document
```

rather than allowing the manuscript compiler to invoke arbitrary external programs.

For code listings, `listings` is the safer default because it reads and typesets code directly in TeX without a front-end processor. citeturn25search29 Packages requiring external syntax highlighters should be opt-in and confined to trusted, explicitly shell-enabled build environments.

**Multilingual text.** Babel is now a multilingual framework covering pdfTeX, XeTeX and LuaTeX and is the best general DRAGGON default. citeturn21search27 Polyglossia remains a valid Unicode-engine alternative for XeLaTeX and LuaLaTeX and relies on `fontspec`. citeturn21search3 Pick one per document unless a publisher dictates otherwise.

**Accessibility.** The current LaTeX tagging workflow can automatically create much of a tagged document structure but still requires authors to provide semantic information such as alternative text for meaningful graphics and table-header identification. citeturn15view5 That is exactly the right model for DRAGGON: accessibility is a **source-level scientific metadata responsibility**, not a post-processing checkbox.

A tagged-graphics pattern in the current LaTeX accessibility workflow is conceptually:

```latex
\includegraphics[
  width=\linewidth,
  alt={Dose response showing a monotonic increase up to saturation}
]{figures/dose-response.pdf}
```

The precise accessible-PDF build should run through the current LuaLaTeX profile, not be assumed to work identically through Tectonic/XeTeX. citeturn15view5

**Version control.** Keep `.tex`, `.bib`, `.sty`, TikZ, plotting scripts and small data tables as text. Use short semantic commits; one scientific claim or one logical formatting change per commit is ideal. Review documents through pull requests and attach compiled PDFs to CI. For manuscript revision comparison, `latexdiff` is designed to mark significant differences between LaTeX documents visually. citeturn24search17 For style/package development, `l3build` provides a proper LaTeX regression-testing and packaging system across Linux, macOS and Windows. citeturn25search2 `ChkTeX` can additionally report typographic and other source-level LaTeX issues. citeturn25search23

## Reproducible builds and automation

Tectonic's architecture is unusually attractive for reproducibility because the required TeX support files are obtained from a defined bundle rather than from whichever arbitrary state a user's globally installed TeX distribution happens to be in. The first build may download and cache support files; subsequent builds can reuse the cache. Tectonic then repeats TeX/bibliography processing until the output is stabilized and normally avoids writing traditional intermediate files. citeturn15view3turn16search21

A DRAGGON reproducible-build identity should therefore be thought of as:

```text
source Git commit
+ DRAGGON template version
+ Tectonic binary version
+ Tectonic bundle URL/hash
+ Biber version
+ controlled font files
+ SOURCE_DATE_EPOCH
+ external figure artifacts/code
= reproducible document build
```

Pinning only `tectonic = 0.17.0` is not enough. A changed bundle can change package versions; a changed Biber can become incompatible with the bundle's biblatex; a changed font file can alter line breaks.

The supplied manifest follows Tectonic's current V2 document model, in which `Tectonic.toml` specifies the document, support-file bundle, additional paths, output, input source, shell-escape policy and SyncTeX setting. citeturn17view1

```toml
[doc]
name = "draggon-journal-article"

# Deliberately pinned; change only in a reviewed template release.
bundle = "https://data1.fullyjustified.net/tlextras-2022.0r0.tar"

# Shared DRAGGON package/theme.
extra_paths = ["../../tex"]

[[output]]
name = "article"
type = "pdf"
inputs = "main.tex"
shell_escape = false
synctex = true
```

The concerning part is obvious: **the pinned public bundle is old**. That is a Tectonic ecosystem limitation rather than something a template can honestly hide. The open project issue regarding bundles newer than 2023/2024 should be monitored. citeturn22search5 Once DRAGGON has a validated newer bundle, update the bundle, Biber and CI environment together, compare the generated PDFs, and release a new template version.

Tectonic exposes an `--only-cached` mode for builds that must not retrieve new resources, and its standalone compile interface also provides an `--untrusted` mode intended to disable known-dangerous capabilities when processing untrusted source. citeturn17view3 Those features are valuable for high-assurance CI.

Tectonic also provides deterministic-build controls. Its current documentation notes that `SOURCE_DATE_EPOCH` is generally sufficient for reproducible timestamps and describes a deterministic mode with trade-offs, including interactions with auxiliary metadata such as SyncTeX. citeturn15view4 The generated GitHub workflow therefore sets a fixed release epoch.

**GitHub Actions.** GitHub Actions runs workflows directly from the repository and supports hosted runners, caching and artifact publication. citeturn15view8 The Tectonic project itself points users to `setup-tectonic`, which supports installing Tectonic, caching and optional Biber. citeturn15view0turn17view0

The generated workflow is:

```yaml
name: LaTeX CI

on:
  push:
    branches: [main]
  pull_request:
  workflow_dispatch:

permissions:
  contents: read

jobs:
  build:
    runs-on: ubuntu-latest
    strategy:
      fail-fast: false
      matrix:
        template:
          - journal-article
          - short-paper
          - lab-talk
          - conference-talk

    env:
      # Release timestamp: 2026-08-08T00:00:00Z
      SOURCE_DATE_EPOCH: "1786147200"

    steps:
      - name: Checkout
        uses: actions/checkout@v7

      - name: Install pinned Tectonic
        uses: wtfjoke/setup-tectonic@v4
        with:
          tectonic-version: 0.17.0
          # Matches the deliberately old pinned bundle.
          biber-version: 2.18

      - name: Cache Tectonic support files
        uses: actions/cache@v4
        with:
          path: ~/.cache/Tectonic
          key: >-
            ${{ runner.os }}-tectonic-0.17.0-
            ${{ hashFiles(
              format(
                'templates/{0}/Tectonic.toml',
                matrix.template
              )
            ) }}
          restore-keys: |
            ${{ runner.os }}-tectonic-0.17.0-

      - name: Build
        working-directory: templates/${{ matrix.template }}
        run: tectonic -X build --keep-logs

      - name: Upload PDF and logs
        if: always()
        uses: actions/upload-artifact@v5
        with:
          name: ${{ matrix.template }}
          path: |
            templates/${{ matrix.template }}/build/**/*.pdf
            templates/${{ matrix.template }}/build/**/*.log
          if-no-files-found: error
```

`setup-tectonic@v4` currently supports selecting a specific Tectonic release and optionally a Biber version. citeturn17view0 GitHub's current checkout action has moved beyond earlier major versions, which is another reason CI action versions belong in routine template maintenance rather than being copied once and forgotten. citeturn18search0

The complete generated file is available separately as **[latex.yml](sandbox:/mnt/data/draggon-latex/.github/workflows/latex.yml)**.

For stricter reproducibility, I recommend adding a second post-warmup job:

```bash
tectonic -X build --only-cached --keep-logs
```

That converts “Tectonic happened to obtain everything from the network” into “the build is complete using only the declared/cached dependency universe.” The `--only-cached` capability is explicitly part of Tectonic's command interface. citeturn17view3

**GitLab CI.** GitLab's CI configuration is defined in `.gitlab-ci.yml`; it supports both caches for reusable dependencies and artifacts for outputs retained from jobs. citeturn18search11turn18search3turn18search15 A DRAGGON installation should ideally use a lab-controlled image:

```yaml
stages: [build]

variables:
  TECTONIC_VERSION: "0.17.0"
  TECTONIC_CACHE_DIR: "$CI_PROJECT_DIR/.tectonic-cache"
  SOURCE_DATE_EPOCH: "1786147200"

.latex_template:
  stage: build
  image: registry.example.org/draggon/tectonic:0.17.0

  cache:
    key: "tectonic-${TECTONIC_VERSION}"
    paths:
      - .tectonic-cache/

  artifacts:
    when: always
    paths:
      - templates/*/build/**/*.pdf
      - templates/*/build/**/*.log

build_all:
  extends: .latex_template
  script:
    - ./scripts/build-all.sh
```

**Docker.** Docker is useful when DRAGGON wants the local development environment, GitHub CI, GitLab CI and archival rebuild environment to share the same binary toolchain. Docker's own guidance recommends deliberate base-image selection, multi-stage builds where helpful, and—when immutable provenance matters—pinning external dependencies and image digests rather than trusting mutable tags. citeturn24search2turn24search26turn24search30

For Tectonic, however, Docker should **not** be used to undo one of Tectonic's chief advantages by building an enormous full TeX Live image unnecessarily. Tectonic's own installation documentation emphasizes that its functionality can be delivered as a single executable rather than the usual tree of TeX installation files. citeturn21search16turn25search18

A production pattern is therefore:

```dockerfile
# In production, replace the mutable tag with an approved digest.
FROM debian:stable-slim

ARG TECTONIC_VERSION=0.17.0

# In DRAGGON production CI:
#   1. obtain the official Tectonic release binary,
#   2. verify its recorded SHA-256,
#   3. COPY the verified executable here,
#   4. COPY the Biber binary matched to the pinned bundle.
#
# Do not make an opaque curl-to-shell step the reproducibility root.

COPY vendor/tectonic /usr/local/bin/tectonic
COPY vendor/biber    /usr/local/bin/biber

RUN useradd --create-home --uid 1000 latex

USER latex
WORKDIR /work

ENTRYPOINT ["tectonic"]
```

Tectonic's current install documentation states that Linux users can obtain release tarballs whose names follow the `tectonic-<VERSION>-x86_64-unknown-linux-gnu.tar.gz` pattern, and the official project also supplies an installation script. citeturn25search18turn25search22 For long-term scientific reproducibility, I prefer **verified binary artifacts committed to an internal artifact registry** over a live installation script during every build.

| CI strategy | Setup cost | Reproducibility | Build speed | Portability | Recommended use |
|---|---:|---:|---:|---:|---|
| GitHub Actions + native Tectonic | Low | High when versions/bundle pinned | Excellent after cache warm-up | High | **Default for GitHub-hosted DRAGGON repos** |
| GitLab + lab Tectonic image | Medium | Very high | Excellent | High | **Institutional GitLab** |
| Docker everywhere | Medium/high | Very high when images are digest-pinned | Good; image startup/pull cost | Excellent | Regulated/archival workflows |
| Local Tectonic only | Very low | High if manifest pinned | Excellent | Excellent | Everyday authoring |
| TeX Live + latexmk validator | Medium | Depends on TeX Live pinning | Good | Excellent | **Publisher compatibility secondary build** |

A useful performance policy is to avoid claiming that one engine is intrinsically “fastest.” Performance depends heavily on font loading, bibliography size, TikZ/PGFPlots complexity, cache state and document structure. Tectonic's current 0.17.0 release specifically added concurrent prefetching intended to improve first-build support-file acquisition, while its normal cache makes subsequent builds qualitatively different from cold builds. citeturn19view0turn15view3

DRAGGON should benchmark its *own* representative corpus using:

```text
cold Tectonic cache wall time
warm Tectonic cache wall time
XeLaTeX + latexmk wall time
LuaLaTeX + latexmk wall time
peak memory
PDF size
PDF checksum after repeated deterministic builds
time attributable to figure generation
```

That produces engineering evidence rather than folklore.

## DRAGGON templates

The four generated templates use a deliberately conservative visual language: ample whitespace, a dark primary heading color, a restrained accent, modern wide-screen Beamer, scientific rather than promotional slide structures, and no assumed institutional logo. The presentation architecture follows Beamer's native theme model and wide-screen support. citeturn16search2turn7view1

![Preview of the four generated DRAGGON templates](sandbox:/mnt/data/draggon-latex/previews/template-overview.png)

The first-page/first-slide previews above were generated from the actual source files. Individual validated PDFs are also available:

[Journal article PDF](sandbox:/mnt/data/draggon-latex/validated-pdfs/journal-article.pdf) · [Short paper PDF](sandbox:/mnt/data/draggon-latex/validated-pdfs/short-paper.pdf) · [Lab talk PDF](sandbox:/mnt/data/draggon-latex/validated-pdfs/lab-talk.pdf) · [Conference talk PDF](sandbox:/mnt/data/draggon-latex/validated-pdfs/conference-talk.pdf)

**Shared DRAGGON preamble.** The full source is available as **[draggonlab.sty](sandbox:/mnt/data/draggon-latex/tex/draggonlab.sty)**. Its core is:

```latex
\NeedsTeXFormat{LaTeX2e}
\ProvidesPackage{draggonlab}
  [2026/08/08 v0.1.0 DRAGGON Lab shared scientific defaults]

\RequirePackage{iftex}
\ifPDFTeX
  \PackageError{draggonlab}
    {This lab style expects XeTeX/Tectonic or LuaTeX}
    {Use the publisher profile for pdfLaTeX-only submissions.}
\fi

\RequirePackage{fontspec}
\defaultfontfeatures{
  Ligatures=TeX,
  Scale=MatchLowercase
}

\RequirePackage{unicode-math}
\RequirePackage{microtype}
\RequirePackage{siunitx}
\sisetup{
  detect-all,
  per-mode=symbol
}

\RequirePackage{booktabs}
\RequirePackage{array}
\RequirePackage{graphicx}
\RequirePackage{xcolor}
\RequirePackage{csquotes}
\RequirePackage{listings}

% Placeholder palette — replace when the DRAGGON brand is formalized.
\definecolor{DRAGGONPrimary}{HTML}{16324F}
\definecolor{DRAGGONAccent}{HTML}{006D77}
\definecolor{DRAGGONHighlight}{HTML}{A64B00}
\definecolor{DRAGGONMuted}{HTML}{5B6573}

\newcommand{\DRAGGONLabName}{DRAGGON Lab}
\newcommand{\DRAGGONLabURL}{https://example.org/draggon-lab}
\newcommand{\DRAGGONCodeURL}{https://example.org/draggon-lab/code}
\newcommand{\DRAGGONDataURL}{https://example.org/draggon-lab/data}

% Semantic mathematics.
\newcommand{\vect}[1]{\symbf{#1}}
\newcommand{\mat}[1]{\symbf{#1}}
\newcommand{\diff}{\mathop{}\!\mathrm{d}}
\DeclareMathOperator{\E}{\mathbb{E}}
\DeclareMathOperator{\Var}{Var}

\lstset{
  basicstyle=\ttfamily\small,
  columns=fullflexible,
  keepspaces=true,
  showstringspaces=false,
  breaklines=true,
  frame=single
}
```

The shared Beamer layer is available as **[beamerthemeDRAGGON.sty](sandbox:/mnt/data/draggon-latex/tex/beamerthemeDRAGGON.sty)**. It owns palette, title-page layout, margins, blocks, frame headings and footer, while the scientific content remains independent.

**Journal article MWE.** This is the long-form internal authoring manuscript. It contains semantic cross-references, SI units, equations, bibliography, data/code availability, author contributions, competing interests and acknowledgments.

```latex
\documentclass[11pt]{article}

\usepackage[
  letterpaper,
  margin=1in
]{geometry}

\usepackage[english]{babel}
\usepackage{draggonlab}

\usepackage[
  colorlinks=true,
  linkcolor=DRAGGONPrimary,
  citecolor=DRAGGONAccent,
  urlcolor=DRAGGONAccent
]{hyperref}

\usepackage[
  nameinlink,
  noabbrev
]{cleveref}

\usepackage[
  backend=biber,
  style=authoryear,
  maxbibnames=99,
  doi=true,
  isbn=false,
  url=true
]{biblatex}

\addbibresource{references.bib}

\title{
  DRAGGON Lab Journal Article Template:
  A Reproducible Scientific Manuscript
}

\author{
  First Author%
  \thanks{
    Corresponding author:
    first.author@example.org
  }
  \and
  Second Author
}

\date{\today}

\begin{document}

\maketitle

\begin{abstract}
State the problem, approach, principal quantitative result,
and implication. Keep claims traceable to evidence and avoid
citations unless the target journal permits them in abstracts.
\end{abstract}

\noindent
\textbf{Keywords:}
reproducibility; synthetic biology; engineering; LaTeX

\section{Introduction}
\label{sec:introduction}

Define the question and the decision-relevant gap.
Cite primary literature with semantic citation commands,
for example \textcite{example2025}.

The workflow in \cref{sec:methods} is designed so that
source, data, code, and manuscript revisions can be
reviewed together.

\section{Methods}
\label{sec:methods}

Record enough information to reproduce the analysis.
Write quantities with \texttt{siunitx}: a concentration
of \SI{10}{\micro\mole\per\liter}.

Keep notation semantic; for example, let
$\vect{x}\in\mathbb{R}^{n}$ and

\begin{equation}
  \label{eq:objective}
  \hat{\vect{\theta}}
  =
  \arg\min_{\vect{\theta}}
  \sum_{i=1}^{n}
  \left(
    y_i-f(\vect{x}_i;\vect{\theta})
  \right)^2.
\end{equation}

Refer to equations as \cref{eq:objective},
not by hard-coded numbers.

\section{Results}
\label{sec:results}

Use tables for values readers may need to recover exactly
and figures for patterns. A compact example is shown in
\cref{tab:example}.

\begin{table}[htbp]
  \centering
  \caption{
    Example result table.
    Report units in headings and uncertainty explicitly.
  }
  \label{tab:example}

  \begin{tabular}{lrr}
    \toprule
    Condition & Mean & SD \\
    \midrule
    Control   & 1.00 & 0.08 \\
    Treatment & 1.42 & 0.11 \\
    \bottomrule
  \end{tabular}
\end{table}

\section{Discussion}

Separate what the data establish from interpretation,
limitations, and hypotheses.
State negative or inconclusive results without overclaiming.

\section*{Data and code availability}

Replace these placeholders with persistent identifiers:
\href{\DRAGGONDataURL}{data repository} and
\href{\DRAGGONCodeURL}{code repository}.

\section*{Author contributions}

Use the target journal's required contribution taxonomy.

\section*{Competing interests}

The authors declare no competing interests.
Replace as appropriate.

\section*{Acknowledgments}

List funding, facilities, and contributions that do not
meet authorship criteria.

\printbibliography

\end{document}
```

**Short-paper MWE.** This is intentionally not simply “the journal template with smaller margins.” It forces a tighter claim → method → result → implication structure.

```latex
\documentclass[10pt,twocolumn]{article}

\usepackage[
  letterpaper,
  margin=0.72in,
  columnsep=0.25in
]{geometry}

\usepackage[english]{babel}
\usepackage{draggonlab}

\usepackage[
  colorlinks=true,
  linkcolor=DRAGGONPrimary,
  citecolor=DRAGGONAccent,
  urlcolor=DRAGGONAccent
]{hyperref}

\usepackage[
  capitalise,
  nameinlink,
  noabbrev
]{cleveref}

\usepackage[
  backend=biber,
  style=numeric-comp,
  sorting=none,
  maxbibnames=20,
  doi=false
]{biblatex}

\addbibresource{references.bib}
\AtBeginBibliography{\raggedright}

\setlength{\parindent}{1em}
\setlength{\parskip}{0pt}

\title{
  DRAGGON Lab Short Paper Template:
  One Question, One Evidence Chain
}

\author{
  First Author
  \and
  Second Author
}

\date{}

\begin{document}

\maketitle

\begin{abstract}
Use a short paper to communicate one sharply bounded
question. Give the numerical headline result and the
principal limitation.
\end{abstract}

\section{Motivation}

A short format rewards a strict claim--evidence structure.
Cite only work needed to establish the gap
\cite{example2025}.

\section{Approach}

Define the design, sample or simulation scope,
and primary endpoint.

Example model:

\begin{equation}
  \label{eq:short-model}
  y
  =
  \beta_0
  +
  \beta_1x
  +
  \varepsilon,
  \qquad
  \varepsilon
  \sim
  \mathcal{N}(0,\sigma^2).
\end{equation}

\section{Result}

Report effect size and uncertainty before interpretation.
For example, the normalized response increased from
$1.00\pm0.08$ to $1.42\pm0.11$
(illustrative values only).

\section{Implication and limitation}

Explain what the result changes and what it does not
establish. Do not force a full journal narrative into a
short-paper page budget.

\section*{Availability}

Code and data:
\href{\DRAGGONCodeURL}{code repository};
\href{\DRAGGONDataURL}{data repository}.

\printbibliography

\end{document}
```

**Lab-talk Beamer MWE.** Internal talks should optimize for scientific decisions rather than polished storytelling. The supplied version deliberately opens with the question for the lab and ends with the discriminating next experiment.

```latex
\documentclass[
  aspectratio=169,
  10pt
]{beamer}

\usepackage[english]{babel}
\usefonttheme{professionalfonts}

\usepackage{draggonlab}
\usetheme{DRAGGON}

\usepackage[
  backend=biber,
  style=authoryear,
  maxbibnames=8,
  doi=false
]{biblatex}

\addbibresource{references.bib}

\title[Project update]{
  Project update:
  from hypothesis to decision
}

\subtitle{
  DRAGGON Lab internal talk template
}

\author[First Author]{First Author}
\institute{\DRAGGONLabName}
\date{\today}

\begin{document}

\begin{frame}[plain]
  \titlepage
\end{frame}

\begin{frame}{Decision first}

  \begin{block}{Question for the lab}
    Given the current evidence, should we continue,
    redesign, or stop the experiment?
  \end{block}

  \begin{itemize}
    \item Current signal:
      illustrative effect of $+42\%$.

    \item Main uncertainty:
      biological variance dominates technical variance.

    \item Requested outcome today:
      agree on the next discriminating experiment.
  \end{itemize}

\end{frame}

\begin{frame}{Why this experiment exists}

  \begin{columns}[T,onlytextwidth]

    \column{0.55\textwidth}

    \textbf{Hypothesis.}
    A controlled perturbation changes the measurable
    output through a specified mechanism.

    \vspace{0.8em}

    Prior work motivates the mechanism
    \parencite{example2025}.

    \column{0.41\textwidth}

    \begin{block}{Falsifier}
      Predefine the observation that would make us
      reject or materially revise the hypothesis.
    \end{block}

  \end{columns}

\end{frame}

\begin{frame}{Evidence at a glance}

  \begin{table}
    \centering

    \begin{tabular}{lrr}
      \toprule
      Condition & Mean & SD \\
      \midrule
      Control   & 1.00 & 0.08 \\
      Treatment & 1.42 & 0.11 \\
      \bottomrule
    \end{tabular}
  \end{table}

  \vspace{0.5em}

  \alert{Takeaway:}
  the direction is promising;
  this example alone is not evidence of
  generalizability or mechanism.

\end{frame}

\begin{frame}{Next experiment}

  \begin{enumerate}
    \item Add a mechanistic negative control.

    \item Increase biological replication based on
      a power/sensitivity analysis.

    \item Lock the primary endpoint before inspecting
      the next batch.
  \end{enumerate}

\end{frame}

\begin{frame}[allowframebreaks]{References}
  \printbibliography
\end{frame}

\end{document}
```

**Conference-talk Beamer MWE.** Conference talks should be substantially more selective. The template's unit of organization is not “section of the paper” but **audience takeaway**.

```latex
\documentclass[
  aspectratio=169,
  10pt
]{beamer}

\usepackage[english]{babel}
\usefonttheme{professionalfonts}

\usepackage{draggonlab}
\usetheme{DRAGGON}

\usepackage[
  backend=biber,
  style=authoryear,
  maxbibnames=6,
  doi=false
]{biblatex}

\addbibresource{references.bib}

\title[Conference title]{
  A single-message scientific conference talk
}

\subtitle{
  Replace with the biological or engineering result
}

\author[First Author]{
  First Author
  \and
  DRAGGON Lab collaborators
}

\institute{\DRAGGONLabName}
\date{Conference name --- Month Year}

\begin{document}

\begin{frame}[plain]
  \titlepage
\end{frame}

\begin{frame}{
  The problem is a measurable bottleneck
}

  \Large

  Current designs cannot reliably achieve
  the target phenotype under the conditions
  that matter.

  \vfill

  \normalsize

  \alert{Talk promise:}
  one design principle that changes that decision.

\end{frame}

\begin{frame}{
  One experiment isolates the effect
}

  \begin{columns}[T,onlytextwidth]

    \column{0.48\textwidth}

    \textbf{Design}

    \begin{itemize}
      \item Controlled perturbation
      \item Prespecified endpoint
      \item Biological replicates
    \end{itemize}

    \column{0.48\textwidth}

    \textbf{Analysis}

    \begin{equation*}
      \Delta
      =
      \bar y_{\mathrm{treat}}
      -
      \bar y_{\mathrm{ctrl}}.
    \end{equation*}

    Literature context:
    \textcite{example2025}.

  \end{columns}

\end{frame}

\begin{frame}{
  The result changes the engineering decision
}

  \begin{block}{Headline result}
    Illustrative normalized response:
    $1.42\pm0.11$
    versus
    $1.00\pm0.08$.
  \end{block}

  \vspace{1em}

  \alert{Interpretation:}
  prioritize the treatment architecture for
  the next validation stage,
  while testing mechanism separately.

\end{frame}

\begin{frame}{Take-home message}

  \Large

  A controlled perturbation produced
  a reproducible directional improvement
  in this example.

  \vfill

  \normalsize

  \textbf{What remains:}
  mechanism, transfer across contexts,
  and prospective validation.

  \vspace{1em}

  Code/data:
  \url{\DRAGGONCodeURL}

\end{frame}

\begin{frame}{Acknowledgments}

  Collaborators, core facilities,
  funding, and the DRAGGON Lab.

\end{frame}

\begin{frame}[allowframebreaks]{References}
  \printbibliography
\end{frame}

\end{document}
```

Beamer's handout mechanism should also be standardized. A deck can be converted to a non-overlay handout by using the `handout` class option, while Beamer's article mode can generate a more economical text-oriented representation for appropriate content. citeturn7view3turn8view2 Thus a future DRAGGON theme release should expose:

```latex
% Presentation
\documentclass[aspectratio=169]{beamer}

% Handout
% \documentclass[aspectratio=169,handout]{beamer}
```

The main customization surfaces are intentionally few:

| File | What DRAGGON should customize | What should stay out |
|---|---|---|
| `draggonlab.sty` | Approved fonts, semantic scientific macros, palette constants, institutional URLs | Journal geometry and publisher-specific title layouts |
| `beamerthemeDRAGGON.sty` | Logo placement, frame-title system, title slide, footer, final brand colors | Project-specific content |
| Article `main.tex` | Authors, metadata, manuscript sections, bibliography style for internal use | Global lab package implementation |
| Talk `main.tex` | Scientific narrative, timing, figures, acknowledgments | Theme internals |
| `Tectonic.toml` | Bundle, build output, shell security, search paths | Scientific content |

## Collaboration and submission workflow

The desired workflow is a closed scientific-engineering loop: every meaningful source revision should be compileable, reviewable and tied to the evidence that supports it.

```mermaid
flowchart LR
    A[Scientific question or manuscript brief]
      --> B[Create issue and branch]

    B --> C[Author source, figures and bibliography]

    C --> D[Local format and lint checks]

    D --> E[Tectonic clean build]

    E --> F{Build and references clean?}

    F -- No --> C
    F -- Yes --> G[Pull request / scientific review]

    G --> H[CI PDF + logs + optional latexdiff]

    H --> I{Scientific review approved?}

    I -- No --> C
    I -- Yes --> J[Merge and version/tag]

    J --> K{External submission?}

    K -- No --> L[Archive DRAGGON PDF]
    K -- Yes --> M[Create publisher profile]

    M --> N[Official journal class and toolchain]

    N --> O[Clean submission build]

    O --> P[Archive exact submitted source,
             PDF and metadata]
```

The workflow should operate as follows.

| Phase | Author action | Automated gate | Human gate |
|---|---|---|---|
| Scientific setup | Define question, target document and evidence chain | Repository/template version recorded | PI/project lead agrees scope |
| Authoring | Write source and analysis; regenerate figures from source | Continuous or explicit Tectonic build | Author verifies output |
| Pre-review | Resolve labels, citations, missing files, box problems and build warnings | CI build from clean checkout | Author checks scientific consistency |
| Review | Open PR with PDF artifact | Build matrix + optional lint + `latexdiff` | Scientific review, not merely grammar review |
| Release | Merge and tag exact source | Rebuild tag | Corresponding author approves frozen PDF |
| Submission | Migrate to publisher class | Publisher-engine validation | Final author approval |
| Archive | Preserve source, bibliography, figures, metadata and build identity | Check archive can rebuild | Project owner signs off |

For day-to-day local authoring:

```bash
cd templates/journal-article

tectonic -X build --keep-logs
```

Tectonic's V2 build interface uses the workspace's `Tectonic.toml`, writes build products into the workspace build hierarchy, and automatically handles the necessary processing passes. citeturn16search9turn16search21

During intensive writing, authors may use Tectonic's watch support or editor integration; the essential requirement is that **the same authoritative command used by CI remains easy to run manually**.

For a conventional compatibility test:

```bash
./scripts/classic-validate.sh
```

The supplied script uses XeLaTeX + Biber through `latexmk`. This is valuable because `latexmk` automatically manages the multi-pass LaTeX/bibliography workflow in conventional TeX installations. citeturn24search0

For review, manuscripts should have an optional diff artifact:

```bash
latexdiff \
  old/main.tex \
  new/main.tex \
  > review-diff.tex
```

`latexdiff` is specifically intended to mark significant LaTeX document changes visually. citeturn24search17 For complex multi-file manuscripts, use an appropriate flattening or Git-aware wrapper rather than manually concatenating content.

A PR should be rejected when it contains unresolved references, missing citations, a failed clean build, unexplained changes to shared lab styles, or generated scientific figures with no traceable source. A warning policy should distinguish meaningful warnings from known harmless ones, rather than either ignoring the log completely or blindly treating every package notification as fatal.

For journal submission, **do not submit the DRAGGON article class merely because it looks good**. Publishers routinely provide their own LaTeX conventions. APS explicitly instructs TeX authors in its journal family to use REVTeX 4.2 and requires natbib. citeturn15view6 Scientific Reports encourages the Springer Nature LaTeX template and explicitly asks authors to ensure the complete `.tex` source compiles successfully without errors or warnings. citeturn15view7 IEEE similarly provides official authoring templates rather than expecting laboratories to impose arbitrary house classes. citeturn9search2

The migration procedure should therefore be:

```text
DRAGGON authoring branch
        ↓
freeze scientific content
        ↓
submission/<journal>/<date> branch
        ↓
official publisher template/class
        ↓
copy semantic content and only necessary macros
        ↓
replace bibliography stack if required
        ↓
remove DRAGGON geometry/fonts/theme
        ↓
build using publisher-supported engine
        ↓
inspect PDF + log
        ↓
archive exact submitted source + PDF + Git tag
```

The goal of a lab template is therefore **not to replace publisher templates**. Its job is to give researchers a superior environment *before* submission and to make migration predictable.

For presentations, the review loop should be different from article review. A conference slide should pass three questions: *what is the claim, what evidence is visible, and what should the audience remember after this frame?* Beamer's own design guidance emphasizes presentation structure and restrained pacing. citeturn8view0 Internal lab talks can be denser because discussion is the objective, but the conference template should aggressively remove manuscript-level detail.

The repository ships the operational checklist as **[CHECKLIST.md](sandbox:/mnt/data/draggon-latex/docs/CHECKLIST.md)**.

The minimum pre-submission checklist is:

| Area | Required state |
|---|---|
| Build | Clean checkout compiles with the **target publisher's** engine/class |
| References | No unresolved citations/labels; bibliographic metadata spot-checked |
| Mathematics | Symbols defined consistently; units use a single convention |
| Figures | All figure files present; source/provenance recorded; axes/units legible |
| Accessibility | Meaningful figures have descriptions in accessibility-targeted output; color is not the only information channel |
| Authorship | Names, affiliations, corresponding author and contribution statements current |
| Reproducibility | Data/code identifiers resolve; exact source commit/tag recorded |
| Submission | Publisher-specific class, bibliography and supplementary-file rules satisfied |
| Archive | Submitted PDF, source bundle, bibliography, figures and metadata frozen together |

## Maintenance and governance

The templates should be maintained like a small software product.

**Versioning.** The initial release is `v0.1.0`. I recommend a lab policy analogous to semantic versioning but focused on document interfaces:

```text
MAJOR
  Breaking macro/interface changes,
  engine-policy changes,
  major visual identity changes.

MINOR
  Backward-compatible features,
  new layouts,
  additional environments,
  expanded publisher profiles.

PATCH
  Bug fixes,
  typo corrections,
  CI corrections that do not intentionally alter
  document semantics.
```

Because typography itself is part of the output, even a package update that does not change source APIs may alter line breaks or pagination. Therefore, every package/bundle upgrade requires visual regression review before release.

The template repository should tag releases:

```text
v0.1.0
v0.2.0
v1.0.0
```

and manuscripts should record which release they began from, preferably in metadata or the repository history.

**Dependency updates.** Never auto-merge a Tectonic bundle update. The update unit is:

```text
Tectonic version
+ bundle
+ Biber
+ shared .sty files
+ CI actions
+ font set
```

A maintenance PR should build all four canonical MWEs on Linux and ideally one of macOS or Windows, compare PDFs, test bibliography generation, inspect logs, and test at least one publisher migration.

The Tectonic project is actively changing; the 0.17.0 release included engine fixes, cache behavior changes and first-build performance work. citeturn19view0 That makes pinning important, but it also means DRAGGON should not freeze indefinitely on an old binary because “reproducibility.”

**Testing the style itself.** Once `draggonlab.sty` and `beamerthemeDRAGGON.sty` grow beyond a small internal package, use `l3build`. It provides unit/regression testing, documentation builds and CTAN packaging support and works across major desktop platforms. citeturn25search2turn25search17 Tests should cover at least equations, references, tables, Unicode text, citations, frames, blocks, title pages and expected package interaction.

A future test layout could be:

```text
tex/
├── draggonlab.dtx
├── draggonlab.ins
├── beamerthemeDRAGGON.sty
├── build.lua
└── testfiles/
    ├── article-basic.lvt
    ├── article-math.lvt
    ├── bibliography.lvt
    ├── unicode.lvt
    ├── beamer-title.lvt
    └── beamer-blocks.lvt
```

**Formatting and linting.** `latexindent` provides structural indentation of LaTeX source, while ChkTeX reports many typographical and source-level errors. citeturn24search9turn25search23 These should initially be advisory rather than hard gates; once a lab configuration is stable, selected checks can become mandatory.

**Licensing.** The generated DRAGGON source is presently licensed under **MIT**, which keeps internal and external reuse simple. Tectonic itself is MIT-licensed, although its surrounding TeX ecosystem includes components under other licenses. citeturn15view1

If DRAGGON eventually publishes its LaTeX package/theme as a formally maintained TeX package, LPPL 1.3c deserves serious consideration. The LaTeX Project states that version 1.3c should be used for new LPPL works, and LPPL was specifically designed with TeX/LaTeX package maintenance and modification behavior in mind. citeturn24search7turn24search19

Do not copy a publisher's `.cls` or `.sty` into the DRAGGON package and assume the lab's MIT license can be applied to it. Publisher classes and third-party LaTeX packages retain their own licenses. Keep publisher files in submission-specific directories or obtain them through their normal distributions.

**Ownership.** I recommend assigning three explicit roles even if one person initially fills all of them:

```text
Template maintainer
    owns .sty/.cls/theme/CI technical integrity

Scientific style owner
    owns DRAGGON conventions:
    notation, figure practices, metadata,
    presentation philosophy

Release reviewer
    approves dependency/version upgrades
    after cross-template validation
```

That prevents the template from evolving through unreviewed copy-paste modifications in individual manuscripts.

The release checklist already included in the archive requires review of the engine version, bundle, Biber compatibility, all four MWEs, CI action versions, Docker environment, changelog and license before a template release.

The relevant generated governance files are:

[VERSION](sandbox:/mnt/data/draggon-latex/VERSION) · [CHANGELOG.md](sandbox:/mnt/data/draggon-latex/CHANGELOG.md) · [LICENSE](sandbox:/mnt/data/draggon-latex/LICENSE) · [publisher migration policy](sandbox:/mnt/data/draggon-latex/publisher-profiles/README.md)

## Evaluation and recommendations

The core question is whether Tectonic should be a convenience alternative or the **primary DRAGGON authoring engine**. The evidence supports making it primary—with explicit escape hatches.

Tectonic materially simplifies installation: its documented design is a single executable rather than a traditional tree of thousands of TeX files and programs. citeturn21search16 It automatically obtains required resources, automatically performs necessary compilation iterations, suppresses unnecessary intermediate files, has Unicode/OpenType capabilities inherited from XeTeX, and can be used easily in CI. citeturn15view1turn15view0 These properties are very well aligned with a research lab where Linux, macOS and Windows users should all be able to turn the same repository into the same scientific document.

Its weaknesses are equally clear.

| Dimension | Tectonic assessment | DRAGGON response |
|---|---|---|
| Installation | **Excellent** — single executable design. citeturn21search16 | Make it default |
| Unicode/fonts | **Excellent** — XeTeX-derived modern-font support. citeturn15view1turn24search28 | Unicode-first sources |
| Automatic builds | **Excellent** — iterative TeX/bibliography processing built in. citeturn15view1 | Replace ad hoc multi-command scripts |
| Dependency reproducibility | **Strong in concept** — explicit bundles. citeturn17view1 | Pin bundle |
| Dependency freshness | **Current weakness** — public bundle lifecycle is lagging/unclear. citeturn22search5 | Controlled upgrade tests; consider internal mirror/bundle later |
| Shell-dependent packages | **Intentionally constrained** — shell escape off and discouraged. citeturn17view1 | Keep shell escape off; pre-build figures |
| biblatex/Biber | **Good but external-version-sensitive** | Pin compatible Biber; use `tectonic-biber` where appropriate. citeturn21search0 |
| Publisher compatibility | **Good but not universal** | Maintain `latexmk` + publisher engine validation |
| Tagged accessibility | **Insufficient as sole engine today** | Parallel LuaLaTeX accessibility target. citeturn15view5turn15view1 |
| Performance | **Promising, especially warm-cache; document-dependent** | Benchmark actual DRAGGON corpus; do not rely on generic engine folklore |
| Portability | **Excellent** | Strong reason to adopt |
| Long-term archival reproducibility | **Strong if binary + bundle + fonts + external tools are frozen** | Record full build identity with every release |

For presentations, Beamer remains an excellent fit because its model is fundamentally semantic: frames, blocks, overlays, themes, handout mode and article mode are all independent of the scientific content. citeturn16search2turn7view3 The failure mode to guard against is not technical—it is using LaTeX's ability to fit content as an excuse to produce unreadably dense slides. The DRAGGON conference theme should enforce restraint through practice, not ever-smaller font sizes.

The recommended DRAGGON technical policy is therefore:

**Primary authoring profile**

```text
Tectonic 0.17.x
XeTeX/Unicode semantics
Tectonic V2 workspace
pinned support bundle
fontspec + unicode-math
babel
biblatex + pinned Biber
hyperref + cleveref
siunitx
booktabs
TikZ/PGFPlots where source-controlled graphics add value
listings for default code display
shell_escape = false
Git + CI PDF artifacts
```

**Presentation profile**

```text
Beamer
aspectratio=169
DRAGGON shared theme
one dominant scientific message per conference frame
lab-talk variant optimized for discussion and decision making
handout option available
```

**Publisher profile**

```text
official publisher class
publisher-required bibliography tool
publisher-supported engine
minimal DRAGGON semantic macros only
clean conventional validation with latexmk
exact submission archive
```

**Accessibility profile**

```text
current LaTeX release
LuaLaTeX
\DocumentMetadata{... tagging=on ...}
semantic alt text
tagged table headers
formal PDF/UA validation
```

The accessible-PDF profile follows the current LaTeX Project guidance, which enables tagging through `\DocumentMetadata`, requires author-provided semantics for objects such as graphics and tables, and recommends LuaLaTeX for new accessible documents. citeturn15view5

The single most important organizational principle is to preserve **two layers rather than one giant template**:

```text
DRAGGON semantic layer
    notation
    metadata conventions
    figure conventions
    common scientific packages
    reusable commands
            +
Document/output layer
    article
    short paper
    lab Beamer
    conference Beamer
    APS REVTeX
    Springer Nature
    IEEE
    accessible LuaLaTeX
```

That architecture makes the lab's scientific conventions durable even when publishers, TeX engines or visual branding change.

The second most important principle is that **the build environment is part of the scientific record**. A Git commit containing `main.tex` is not a complete reproducibility artifact if the paper depends on a mutable TeX installation, undocumented local fonts, an unknown Biber version and figures manually exported from a workstation. Tectonic substantially improves this situation through bundles and automatic dependency management, but DRAGGON should complete the job by pinning the rest of the toolchain. citeturn15view1turn17view1

The third is to remain pragmatic about journals. The DRAGGON template should make writing the paper **better**, but it should never become a reason a submission is harder. APS's REVTeX/natbib requirements and Springer Nature's official template guidance demonstrate why a laboratory authoring layer and a publisher submission layer must remain separable. citeturn15view6turn15view7

Finally, the generated kit should be treated as **DRAGGON LaTeX v0.1.0**, not as a finished visual identity. Technically, the architecture is ready to use and the four source examples have passed warning-free XeLaTeX/Biber compilation. The next substantive template release should follow real laboratory use: replace placeholder branding, decide on institutional fonts/logo, benchmark representative manuscripts, establish the first current Tectonic bundle policy, execute the full Tectonic CI matrix, and then promote the package to `v1.0.0`.

**Primary deliverable:** [DRAGGON LaTeX Template Kit v0.1.0 — ZIP](sandbox:/mnt/data/draggon-latex-template-kit-v0.1.0.zip)  
**Reproducible archive:** [DRAGGON LaTeX Template Kit v0.1.0 — tar.gz](sandbox:/mnt/data/draggon-latex-template-kit-v0.1.0.tar.gz)
