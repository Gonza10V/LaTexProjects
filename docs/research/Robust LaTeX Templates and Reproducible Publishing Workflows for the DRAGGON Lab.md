# Robust LaTeX Templates and Reproducible Publishing Workflows for the DRAGGON Lab

> Archived repository-design research used to establish the v0.1.0 template system.

## Executive summary

The strongest architecture for the DRAGGON Lab is **not one giant custom LaTeX class**. It is a layered system:

**content → small DRAGGON semantic/style package → document-specific class → build automation → pinned CI environment → publisher adapter when needed.**

That separation is especially important for a lab publishing across journals, conferences, presentations, theses, technical reports, and software documentation. The LaTeX project's own class/package guidance gives essentially the same design rule: functionality that can work with many document classes belongs in a package; class-specific document structure and layout belongs in a class. Modern LaTeX also provides the LaTeX3 programming layer for maintainable package development. citeturn12search5turn12search8

For new **DRAGGON-native documents**, I recommend **TeX Live 2026 + LuaLaTeX + latexmk + Biber/biblatex + Git + GitHub Actions**, with VS Code/LaTeX Workshop as the engineering-oriented default editor and TeXstudio as the standalone alternative. TeX Live 2026 is the current annual TeX Live release; LuaLaTeX is now explicitly preferred by the LaTeX accessibility project for new documents, and the June 2026 LaTeX release supports the modern tagged-PDF/PDF/UA-2 path, including STEM mathematics. citeturn0search17turn20view1turn5search6

At the same time, every DRAGGON template should maintain a **publisher-compatibility profile based on pdfLaTeX and conservative packages**. That matters because publisher infrastructure is heterogeneous. Springer Nature's current author guidance, for example, says that some of its submission systems still compile with TeX Live 2017, 2018, or 2021, and some workflows explicitly require pdfLaTeX. citeturn20view4

The baseline bibliography choice should therefore be:

**DRAGGON-native documents:** `biblatex` + Biber.  
**Publisher-controlled manuscripts:** whatever the publisher template specifies, commonly BibTeX/natbib-compatible machinery.

`biblatex` is substantially more powerful for Unicode, sorting, data models, disambiguation, multiple bibliographies, and bibliography customization; Biber is its recommended backend. `natbib` remains valuable mainly because publisher classes and older workflows often depend upon it. citeturn20view2turn2search1

The baseline package set should remain deliberately small:

```text
iftex
graphicx
xcolor
microtype
mathtools
amssymb
siunitx
booktabs
hyperref
fontspec + unicode-math      [LuaLaTeX profile]
libertinus                   [pdfLaTeX fallback]
biblatex + csquotes          [DRAGGON-native bibliography profile]
tikz + pgfplots              [when reproducible diagrams/plots are needed]
listings                     [default source-code typesetting]
```

`microtype` provides typographic protrusion and font expansion; `siunitx` standardizes quantities and units; `booktabs` targets publication-quality tables; PGFPlots provides reproducible plots using PGF/TikZ; and `fontspec`/`unicode-math` expose modern OpenType text and mathematics under Unicode engines. citeturn4search0turn2search2turn3search2turn4search3turn10search0turn10search1

I would **not** place `geometry`, bibliography configuration, title formatting, `caption`, `cleveref`, `minted`, or publisher-specific packages inside the core `draggonlab.sty`. Those are document- or workflow-dependent. This is particularly important now that tagged-PDF compatibility varies across the package ecosystem: for example, CTAN currently marks `cleveref` only partially compatible with tagged PDF, while `minted` is currently marked incompatible. citeturn3search1turn4search2

The lab's existing visual identity translates cleanly to LaTeX. The website design specification defines a light background `#F8FAFC`, dark text `#0F172A`, primary violet `#7C3AED`, deep violet `#4C1D95`, fluorescent green `#39FF14`, and computational cyan `#06B6D4`; violet is the primary action color and fluorescent green is intended as a high-signal accent rather than a dominant color. fileciteturn2file0L2-L2 The website identifies the laboratory as the University of Bristol DRAGGON Lab—“Developing, Researching, and Architecting Genetic and GenOmic Networks”—with the research message centered on AI-aided biodesign platforms and reproducible software/data/automation workflows. citeturn17view0

The recommended architecture is therefore:

```mermaid
flowchart LR
    C[Scientific content] --> S[DRAGGON semantic/style package]
    S --> N[Native article / report / Beamer]
    S --> P[Publisher adapter]
    N --> B[latexmk]
    P --> B
    B --> T[Pinned TeX Live environment]
    T --> Q[CI quality checks]
    Q --> A[PDF artifact]
    Q --> R[Tagged-PDF validation where applicable]
```

The most important policy decision is this:

> **Keep the scientific source portable; treat typography, publisher formatting, branding, and compilation as replaceable layers.**

That will save substantially more effort over the lifetime of the lab than attempting to make one class emulate Elsevier, IEEE, Springer, ACM, Beamer, and thesis conventions.

## Toolchain and reproducibility architecture

### Recommended distributions

The DRAGGON reference environment should be **TeX Live 2026**. Mac users can install the corresponding MacTeX distribution; Windows users who strongly prefer MiKTeX can use it locally, but CI should still compile against the lab's TeX Live reference environment. MiKTeX runs on Windows, Linux, and macOS and can automatically install missing packages, which is convenient interactively but is precisely why I would not make its dynamic package state the reproducibility baseline. citeturn22view2

| Environment | DRAGGON role | Strength | Reproducibility position |
|---|---|---|---|
| **TeX Live 2026** | **Reference installation** | Broad cross-platform TeX ecosystem; matches container/CI workflows well | **Recommended** |
| **MacTeX 2026** | macOS developer installation | Native macOS packaging of the TeX Live ecosystem | Recommended on macOS |
| **MiKTeX** | Optional workstation alternative | Lightweight installation; missing packages can be installed automatically | Acceptable locally; do not make it the CI reference |
| **Overleaf TeX Live environment** | Collaboration/review | Zero-install collaborative editing and centrally managed TeX environment | Useful secondary environment; pin the available TeX Live/compiler setting |

Overleaf uses TeX Live and lets projects select the compiler and available TeX Live version; its supported compilers include pdfLaTeX, XeLaTeX, and LuaLaTeX. Its Git/GitHub integration is useful but should not replace a real Git repository as the authoritative history, particularly because Git integration features depend on the Overleaf service/tier and Overleaf's internal project history is not equivalent to normal Git workflow semantics. citeturn14search5turn14search15turn14search0turn14search8

A useful lab policy is:

```text
Reference environment: TeX Live 2026
Native engine:         LuaLaTeX
Publisher engine:      Defined by publisher, usually pdfLaTeX unless documented otherwise
Local dependency rule: No package auto-installation during a release build
CI dependency rule:    Pin TeX Live year; pin container/action version
Release rule:          Record compiler and template versions
```

### Editors and IDEs

| Editor | Best use | Advantages | Limitations | DRAGGON recommendation |
|---|---|---|---|---|
| **VS Code + LaTeX Workshop** | Software-heavy research, Git, scripts, multi-language projects | Build recipes, SyncTeX, PDF viewer, bibliography/reference completion, linting, multi-file support, Docker support | More configuration than a dedicated TeX editor | **Default for lab engineering workflows** |
| **TeXstudio** | Researchers wanting a dedicated desktop LaTeX application | Cross-platform; integrated viewer; TeX distribution autodetection; conventional LaTeX UI | Less integrated with general software/data tooling | **Best standalone alternative** |
| **Overleaf** | Multi-author drafting and external collaboration | Browser-based collaboration, comments/review, managed compiler | Less control over exact host environment; Git workflow is secondary | **Collaboration endpoint, not canonical repository** |

LaTeX Workshop currently provides automated PDF building, direct/reverse SyncTeX, citation and reference completion, diagnostics, linting, document structure navigation, multi-file support, and Docker integration; its current release line requires VS Code 1.114 or newer. citeturn22view3 TeXstudio is cross-platform and automatically detects common TeX distributions such as MiKTeX and TeX Live. citeturn22view4

For DRAGGON, VS Code is particularly sensible because a manuscript repository will frequently contain more than `.tex`: Python/R plotting scripts, SBOL or JSON metadata, CSV files, notebooks, CI YAML, Docker definitions, and possibly software snapshots. The manuscript should therefore be treated as a software/data product rather than an isolated word-processing file.

### Build tools

`latexmk` should be the standard build engine. Its explicit purpose is to determine and execute the sequence of LaTeX, bibliography, indexing, and repeated compilation operations necessary to bring a document up to date; it also supports continuous preview mode. The current CTAN release is 4.88 from March 2026. citeturn22view6

| Tool | Model | Best role | DRAGGON position |
|---|---|---|---|
| **latexmk** | Dependency-driven automatic build | Normal manuscripts, theses, slides | **Default** |
| **arara** | Explicit rule/directive-driven build | Documents requiring a precisely specified custom pipeline | Optional specialist tool |
| **Make** | User-facing task orchestration | `make paper`, `make clean`, `make figures`, `make check` | Useful facade around latexmk/scripts |
| **Docker** | Environment isolation | Exact CI/local parity, release reproduction | **Recommended for release builds** |
| **l3build** | LaTeX package/class build and regression testing | Developing `draggonlab.sty` or theme packages | **Use for template library itself, not ordinary papers** |

`arara` differs philosophically from latexmk: it executes explicitly declared rules rather than trying to infer the required compilation sequence, and its official rule set includes engines, Biber, latexmk, glossary tooling, and related steps. citeturn1search19turn1search5 This makes it excellent when a document has a genuinely unusual deterministic pipeline; for ordinary manuscripts, however, it adds authoring ceremony without improving on latexmk.

The LaTeX team itself uses `l3build` for package development and testing. Its standard targets include package checking, saved regression-test output, documentation, installation, and CTAN packaging. That makes it a natural choice for testing the **DRAGGON template infrastructure itself**. citeturn13search3turn13search0

Recommended local commands:

```bash
# DRAGGON-native LuaLaTeX document
latexmk -lualatex -interaction=nonstopmode \
  -halt-on-error -file-line-error main.tex

# Publisher-compatible pdfLaTeX document
latexmk -pdf -interaction=nonstopmode \
  -halt-on-error -file-line-error main.tex

# Watch source files and rebuild
latexmk -lualatex -pvc main.tex

# Remove intermediate files
latexmk -c

# Remove intermediates and generated PDF
latexmk -C
```

A Docker release build can use the official TeX Live container distribution:

```bash
docker run --rm \
  -v "$PWD:/work" \
  -w /work \
  texlive/texlive:latest \
  latexmk -lualatex -interaction=nonstopmode \
          -halt-on-error -file-line-error main.tex
```

TeX Live Docker images are rebuilt regularly and include TeX and its supporting runtime ecosystem; for an actual DRAGGON release, **replace `latest` with an immutable image digest or otherwise pinned TeX Live image** so that the build environment cannot silently move. citeturn9search0turn9search8turn9search24

### Bibliography systems

| System | Strengths | Weaknesses | Use in DRAGGON |
|---|---|---|---|
| **biblatex + Biber** | Unicode, rich data model, configurable sorting/citations, filtering, multiple bibliographies, advanced disambiguation | Publisher support is inconsistent | **Native lab default** |
| **natbib + BibTeX** | Extremely mature; widespread publisher compatibility; author-year and numerical modes | Less flexible bibliography data/model processing | Publisher compatibility |
| **Publisher `.bst` + BibTeX** | Exact production expectation | Little portability or customization | Use when mandated |
| **Manual `.bbl` handoff** | Can reduce submission-system bibliography problems | Generated artifact rather than ideal editable source | Submission-only escape hatch |

CTAN describes biblatex as a complete reimplementation of LaTeX's bibliography facilities with Unicode support, customizable sorting, inheritance, validation, filtering, multiple bibliographies, language handling, and Biber integration; Biber is strongly recommended. citeturn20view2 `natbib`, by contrast, provides mature author-year and numerical citation interfaces and remains closely associated with traditional BibTeX workflows. citeturn2search1

My baseline for DRAGGON-native scientific material would be:

```latex
\usepackage{csquotes}
\usepackage[
  backend=biber,
  style=numeric-comp,
  sorting=none,
  giveninits=true,
  maxbibnames=99
]{biblatex}
\addbibresource{bib/references.bib}
```

`numeric-comp` is a good engineering/scientific default because it produces compact citation groups while retaining source order. For review articles, teaching material, or conceptual reports where author identity matters to the prose, switch to an author-year style rather than attempting to force one house citation system on every genre.

Do **not** try to hide the entire bibliography system behind elaborate DRAGGON wrapper macros. Once a publisher class dictates `natbib`, `.bst`, `\bibliographystyle`, or custom citation commands, abstraction layers become more likely to create production failures than to save effort. Keep the `.bib` database clean and portable instead.

### CI options

| CI strategy | Reproducibility | Maintenance | Flexibility | Recommended use |
|---|---:|---:|---:|---|
| `xu-cheng/latex-action` + pinned TeX Live year | High | Low | High | **Normal manuscript repositories** |
| `xu-cheng/texlive-action` + custom commands | High | Medium | Very high | Complex figure/index/test pipelines |
| GitHub Actions job in pinned Docker image | **Highest control** | Medium/high | Very high | Template releases or regulated reproducibility |
| Self-hosted TeX runner | Depends on administration | High | Maximum | Only when special proprietary dependencies exist |

The current `xu-cheng/latex-action` v4 can select TeX Live releases through 2026, defaults to latexmk, supports LuaLaTeX and XeLaTeX, additional fonts/system packages, and custom pre/post-build commands. citeturn18search1 GitHub Actions can also run jobs in containers, while generated PDFs are appropriately transferred as workflow artifacts rather than caches. citeturn9search3turn9search1turn9search17

As of August 2026, `actions/checkout` is on the v6 line and `actions/upload-artifact` is on the v7 line. citeturn18search2turn18search0 The examples below use readable major-version references, but a production DRAGGON organization should replace third-party action tags with **verified full commit SHAs**. GitHub states that pinning to a full commit SHA is the only way to make an action reference immutable. citeturn19search0turn19search9

A robust CI model is:

```mermaid
flowchart LR
    A[Push / pull request] --> B[Checkout]
    B --> C[Static source checks]
    C --> D[TeX Live 2026 environment]
    D --> E[latexmk]
    E --> F{Compile cleanly?}
    F -- No --> X[Fail]
    F -- Yes --> G[Check undefined refs/citations]
    G --> H{Tagged DRAGGON PDF?}
    H -- Yes --> I[Accessibility validation]
    H -- No --> J[Package PDF]
    I --> J
    J --> K[Upload CI artifact]
    K --> L[Release artifact on version tag]
```

## Authoring and typesetting standard

### Document structure and modularity

A scientific manuscript should be modularized according to **semantic responsibility**, not page count. A useful split is:

```text
main.tex
preamble.tex
metadata.tex
sections/
    abstract.tex
    introduction.tex
    methods.tex
    results.tex
    discussion.tex
    conclusions.tex
bib/
    references.bib
figures/
tables/
```

Use `\input{...}` for normal structural composition. Use `\include{...}` mainly for chapter-scale thesis material where `\includeonly` and chapter-level page breaking are useful.

Keep commands semantic. Prefer:

```latex
\newcommand{\toolname}{\textsc{Flapjack}}
\newcommand{\gene}[1]{\textit{#1}}
```

over repeated low-level formatting such as:

```latex
\textit{lacI}
```

throughout hundreds of source locations. If biological nomenclature requirements later change, semantic macros provide one control point.

The same principle applies to recurrent mathematical operators:

```latex
\DeclareMathOperator{\Var}{Var}
\DeclareMathOperator{\Cov}{Cov}
```

rather than manually composing roman text inside every equation.

### Class versus package design

The DRAGGON architecture should contain:

```text
draggonlab.sty             portable lab semantics and conservative visual identity
beamerthemeDRAGGON.sty     Beamer-specific presentation layout
```

and initially **no universal `draggonlab.cls`**.

A dedicated class becomes justified only when the lab controls the complete page architecture—for example an internal technical report, laboratory white paper, or formally standardized thesis. This follows the LaTeX project's recommended distinction: reusable commands applicable across classes belong in packages, while class-dependent document behavior belongs in classes. citeturn12search5

That choice is what makes this migration possible:

```text
article + draggonlab.sty
          |
          +-- scientific content
          |
          +--> IEEEtran
          +--> acmart
          +--> Springer template
          +--> Elsevier CAS
```

rather than having to surgically remove an inherited custom class from a mature paper.

### Typography and fonts

For DRAGGON-native PDFs, **Libertinus** is a strong default family: it includes serif, sans, mono, and mathematics components under an open font license and works well through modern Lua/Xe font interfaces. citeturn11search2turn11search4

Recommended LuaLaTeX setup:

```latex
\usepackage{fontspec}
\defaultfontfeatures{Ligatures=TeX}

\setmainfont{Libertinus Serif}
\setsansfont{Libertinus Sans}
\setmonofont{Libertinus Mono}

\usepackage{unicode-math}
\setmathfont{Libertinus Math}
```

`fontspec` is the standard LaTeX interface to modern OpenType/AAT fonts under LuaLaTeX and XeLaTeX, while `unicode-math` provides Unicode/OpenType mathematical typesetting. citeturn10search0turn10search1

For publishers, **do not force DRAGGON fonts**. The publisher class owns the type system. Springer Nature explicitly tells journal authors not to use custom fonts, illustrating why font configuration belongs outside the core scientific content. citeturn20view4

Enable `microtype` in native articles and reports:

```latex
\usepackage{microtype}
```

It provides character protrusion and font-expansion facilities that improve line breaking and visual margin quality with very little author intervention. citeturn4search0

### Mathematics and physical quantities

Use `mathtools` as the primary AMS-math extension:

```latex
\usepackage{mathtools}
\usepackage{amssymb}
```

Use structured display environments:

```latex
\begin{equation}
  \label{eq:growth}
  \frac{\mathrm d x}{\mathrm d t}
  = \mu x\left(1-\frac{x}{K}\right).
\end{equation}
```

For unnumbered mathematics prefer:

```latex
\[
E = mc^2
\]
```

rather than TeX's legacy `$$ ... $$`; the modern LaTeX tagging work specifically recommends LaTeX display-math interfaces because they participate correctly in document structure and accessible-math processing. citeturn5search22turn20view1

All measured quantities should go through `siunitx`:

```latex
\qty{37}{\degreeCelsius}
\qty{5.2}{\micro\molar}
\qtyrange{10}{20}{\milli\liter}
\num{6.022e23}
```

`siunitx` is designed to provide coherent number/quantity/unit formatting and table alignment while allowing conventions to be configured centrally. citeturn2search2

This is particularly valuable for a synthetic-biology lab because it prevents subtle manuscript inconsistency such as:

```text
5 uM
5 μM
5µM
5 μmol/L
```

appearing as uncontrolled variants.

### Figures, tables, floats, and references

Figures should be treated as scientific outputs with provenance:

```text
figures/
    source/
        dbtl-cycle.tex
        model-comparison.py
    generated/
        dbtl-cycle.pdf
        model-comparison.pdf
    raw/
        README.md
```

Prefer vector PDF/TikZ for diagrams and plots; use raster PNG/JPEG only when the data are intrinsically rasterized, such as microscopy or photographic imagery.

PGFPlots is an excellent choice for data plots that can reasonably live within the TeX toolchain because it creates high-quality 2D/3D graphics on top of TikZ/PGF and allows data-to-figure transformations to remain under source control. citeturn4search3

Example:

```latex
\begin{tikzpicture}
  \begin{axis}[
    xlabel={Time (\si{\hour})},
    ylabel={Fluorescence (a.u.)},
    legend pos=north west
  ]
    \addplot table[x=time,y=mean,col sep=comma]
      {data/fluorescence.csv};
    \addlegendentry{Measured}
  \end{axis}
\end{tikzpicture}
```

For very large datasets, preprocessing in Python/R and exporting a small plotting table is preferable to asking TeX to become a numerical computing system.

Tables should default to `booktabs`:

```latex
\begin{table}[tbp]
  \centering
  \caption{Model-performance summary.}
  \label{tab:model-performance}
  \begin{tabular}{lS[table-format=1.3]S[table-format=2.1]}
    \toprule
    {Model} & {RMSE} & {Accuracy (\%)} \\
    \midrule
    Baseline & 0.314 & 81.2 \\
    Hybrid   & 0.207 & 89.4 \\
    \bottomrule
  \end{tabular}
\end{table}
```

`booktabs` is explicitly intended for publication-quality tables and includes guidance supporting clean horizontal-rule-based table design. citeturn3search2

Do not make `[H]` the default float placement. Use:

```latex
[tp]
[tbp]
```

and allow TeX to optimize page construction. Use hard placement only where the visual relationship is genuinely more important than page quality.

Labels should be semantic and globally unique:

```text
sec:introduction
sec:methods-growth-model
fig:dbtl-cycle
fig:model-validation
tab:parameter-estimates
eq:gene-expression
lst:api-example
```

Use `hyperref` universally unless a publisher explicitly provides or forbids it:

```latex
\usepackage{hyperref}
```

`hyperref` turns LaTeX cross-references, citations, and URLs into PDF hyperlinks and metadata-aware destinations. citeturn3search0

`cleveref` is attractive for automatically generating “Figure”, “Equation”, ranges, and reference-type-aware text, but I would keep it **outside the core DRAGGON package** for now because CTAN's current tagged-PDF metadata classifies its accessibility support as partial. citeturn3search1

### Code listings

Use `listings` as the conservative default:

```latex
\usepackage{listings}

\lstset{
  basicstyle=\ttfamily\small,
  breaklines=true,
  columns=fullflexible,
  frame=single
}
```

`listings` performs syntax-oriented source display entirely within the TeX workflow. citeturn4search1

`minted` can produce more sophisticated Pygments-based highlighting and is attractive for presentations or internal documentation, but it introduces an external executable/tooling layer and CTAN currently marks it incompatible with tagged PDF. For that reason it should be opt-in rather than foundational. citeturn4search2

### Accessibility

Accessibility should be designed in rather than retrofitted.

For new native documents under current LaTeX:

```latex
\DocumentMetadata{
  lang        = en-US,
  pdfstandard = ua-2,
  tagging     = on,
  tagging-setup = {math/setup=mathml-SE}
}
\documentclass{article}
```

`\DocumentMetadata` must appear **before `\documentclass`**. The current LaTeX tagging guidance states that current pdfLaTeX and LuaLaTeX can use the tagging infrastructure, with LuaLaTeX preferred for new documents. PDF 2.0 is the default under this setup. citeturn20view0turn20view1

Graphics need either meaningful alternative text or explicit artifact status:

```latex
\includegraphics[
  width=\linewidth,
  alt={Measured fluorescence rises sigmoidally for the induced
       condition while the control remains near baseline.}
]{figures/generated/time-course.pdf}
```

The current LaTeX accessibility interface also supports equivalent accessibility keys on TikZ pictures. citeturn20view0

Data tables need semantic headers, for example:

```latex
\tagpdfsetup{table/header-rows={1}}
```

before a table whose first row contains headings. citeturn20view0

For diagrams, the alt text should communicate the **scientific inference**, not mechanically list every visual element. A DBTL figure, for example, should say that Design, Build, Test, and Learn form an iterative data-feedback cycle and identify the relevant information flows.

Accessibility CI should eventually include tagged-PDF inspection with tools such as veraPDF in addition to manual reading-order and alternative-text review; the LaTeX tagging project itself uses such validation tools in its examples and diagnostics. citeturn5search17

There is one important caveat: current tagged-PDF support is progressing rapidly, but package compatibility is not yet uniform across the entire CTAN ecosystem. The lab should therefore maintain an **accessibility-compatible package allowlist** and test changes rather than assuming that any package which visually compiles also produces correct semantics. citeturn5search23

## DRAGGON Lab repository and governance

A manuscript repository should look like a research-software repository.

```text
draggon-paper/
├── main.tex
├── metadata.tex
├── preamble.tex
├── latexmkrc
├── README.md
├── LICENSE
├── CITATION.cff
├── .gitignore
│
├── sections/
│   ├── abstract.tex
│   ├── introduction.tex
│   ├── methods.tex
│   ├── results.tex
│   ├── discussion.tex
│   └── conclusions.tex
│
├── bib/
│   └── references.bib
│
├── figures/
│   ├── source/
│   │   ├── dbtl-cycle.tex
│   │   └── model-validation.py
│   └── generated/
│       ├── dbtl-cycle.pdf
│       └── model-validation.pdf
│
├── data/
│   ├── processed/
│   └── README.md
│
├── tables/
│   └── parameter-estimates.tex
│
├── styles/
│   └── draggonlab.sty
│
├── scripts/
│   ├── generate-figures.sh
│   └── check-latex-log.sh
│
├── publisher/
│   ├── ieee/
│   ├── elsevier/
│   ├── springer/
│   └── acm/
│
└── .github/
    └── workflows/
        └── build.yml
```

This structure deliberately keeps `main.tex` at the repository root. Besides being intuitive locally, that arrangement interoperates well with Overleaf, whose Git-oriented workflow expects the main document to be accessible in its project structure and is simplest when the root document is at project top level. citeturn14search9

```mermaid
flowchart TD
    R[Repository root]
    R --> M[main.tex]
    R --> S[sections]
    R --> B[bib]
    R --> F[figures]
    R --> D[data]
    R --> Y[styles]
    R --> P[publisher adapters]
    R --> G[GitHub Actions]

    F --> FS[source]
    F --> FG[generated]
    P --> PI[IEEE]
    P --> PE[Elsevier]
    P --> PS[Springer]
    P --> PA[ACM]

    FS --> FG
    S --> M
    B --> M
    FG --> M
    Y --> M
    M --> G
```

### Naming convention

| Object | Convention | Example |
|---|---|---|
| Files | lower-case kebab case | `model-validation.tex` |
| Root document | stable conventional name | `main.tex` |
| Sections | semantic noun | `methods.tex` |
| Figures | semantic experiment/idea | `promoter-response.pdf` |
| Figure source | same stem as artifact | `promoter-response.py` |
| Labels | typed prefix | `fig:promoter-response` |
| Citation keys | author + year + mnemonic | `goniMoreno2026biodesign` |
| Git branches | purpose-oriented | `fig/model-validation` |
| Releases | semantic version tags | `v1.2.0` |

Avoid spaces, dates embedded in ordinary filenames, `final-final-v3.tex`, and author initials in source names.

Version history belongs in Git.

### Versioning policy

The **template infrastructure** should use semantic releases:

```text
v1.0.0   first stable template system
v1.1.0   backward-compatible feature/package additions
v1.1.1   bug/CI/documentation fix
v2.0.0   intentionally breaking layout or interface change
```

TeX files should expose the corresponding version:

```latex
\ProvidesPackage{draggonlab}
  [2026/08/07 v1.0.0 DRAGGON Lab shared style]
```

Individual manuscripts need not be semantically versioned throughout drafting, but major externally distributed outputs—preprints, technical reports, protocols, white papers—benefit from immutable Git tags.

For serious reproducibility, record at release:

```text
Git commit
template version
TeX Live year
engine
bibliography backend
figure-generation environment
CI run
PDF checksum
```

### Licensing and branding

The existing DRAGGON website repository uses **MIT for code, CC BY 4.0 for content, and reserves logos/branding**. citeturn17view0turn17view1 I recommend maintaining the same conceptual separation in the LaTeX repository:

| Material | Recommended license |
|---|---|
| Build scripts, CI, helper programs | MIT |
| DRAGGON `.sty`/`.cls` released as TeX infrastructure | LPPL 1.3c is a natural TeX-specific option; MIT is also possible if organizational consistency is preferred |
| Example explanatory documentation | CC BY 4.0 |
| Actual papers/theses | Author/publisher-specific |
| DRAGGON logos and protected visual assets | Reserved unless the laboratory explicitly licenses them |

Do not embed an unrestricted DRAGGON logo into an openly reusable template if branding is reserved. Instead define a hook:

```latex
\IfFileExists{branding/draggon-logo.pdf}{
  % use logo
}{
  % text-only identity
}
```

That lets the public template remain open while the controlled branding asset stays separate.

### Shared style package

A deliberately conservative `styles/draggonlab.sty` could start as follows:

```latex
\NeedsTeXFormat{LaTeX2e}
\ProvidesPackage{draggonlab}
  [2026/08/07 v1.0.0 DRAGGON Lab shared scientific style]

\RequirePackage{iftex}
\RequirePackage{xcolor}
\RequirePackage{graphicx}
\RequirePackage{mathtools}
\RequirePackage{amssymb}
\RequirePackage{siunitx}
\RequirePackage{booktabs}
\RequirePackage{microtype}

% DRAGGON visual identity
\definecolor{DRAGGONPaper}{HTML}{F8FAFC}
\definecolor{DRAGGONInk}{HTML}{0F172A}
\definecolor{DRAGGONMuted}{HTML}{475569}
\definecolor{DRAGGONViolet}{HTML}{7C3AED}
\definecolor{DRAGGONDeepViolet}{HTML}{4C1D95}
\definecolor{DRAGGONGreen}{HTML}{39FF14}
\definecolor{DRAGGONCyan}{HTML}{06B6D4}

% Native font profile, with a conservative pdfLaTeX fallback.
\ifLuaTeX
  \RequirePackage{fontspec}
  \defaultfontfeatures{Ligatures=TeX}
  \setmainfont{Libertinus Serif}
  \setsansfont{Libertinus Sans}
  \setmonofont{Libertinus Mono}

  \RequirePackage{unicode-math}
  \setmathfont{Libertinus Math}
\else
  \RequirePackage[T1]{fontenc}
  \RequirePackage{libertinus}
\fi

% Load hyperlinks late.
\RequirePackage{hyperref}
\hypersetup{
  unicode=true,
  colorlinks=true,
  linkcolor=DRAGGONDeepViolet,
  citecolor=DRAGGONDeepViolet,
  urlcolor=DRAGGONViolet
}

% Semantic lab commands.
\newcommand{\DRAGGON}{\textsc{DRAGGON}}
\newcommand{\gene}[1]{\textit{#1}}
\newcommand{\software}[1]{\textsf{#1}}
```

The palette above comes directly from the lab's current design specification. fileciteturn2file0L2-L2

Notice what is deliberately absent: `geometry`, title formatting, bibliography, `caption`, `cleveref`, section-heading redefinitions, float hacks, and publisher packages. That restraint is a feature.

## Template blueprints

The following are intended as **DRAGGON-owned starting points**, not substitutes for a venue's official class once a destination is known.

### **Journal article — single- and two-column variants**

**File tree**

```text
article/
├── main-single.tex
├── main-two.tex
├── preamble.tex
├── sections/
│   ├── introduction.tex
│   ├── methods.tex
│   ├── results.tex
│   └── discussion.tex
├── bib/
│   └── references.bib
├── figures/
│   ├── source/
│   └── generated/
├── styles/
│   └── draggonlab.sty
└── .github/
    └── workflows/
        └── build.yml
```

**Shared preamble**

```latex
% preamble.tex
\usepackage{styles/draggonlab}
\usepackage{csquotes}

\usepackage[
  backend=biber,
  style=numeric-comp,
  sorting=none
]{biblatex}
\addbibresource{bib/references.bib}

\title{A Reproducible Platform for Programmable Biological Systems}
\author{First Author \and Second Author}
\date{}
```

**Single-column entry point**

```latex
\DocumentMetadata{
  lang=en-US,
  pdfstandard=ua-2,
  tagging=on,
  tagging-setup={math/setup=mathml-SE}
}

\documentclass[11pt]{article}
\usepackage[margin=25mm]{geometry}

\input{preamble}

\begin{document}
\maketitle

\begin{abstract}
We describe a reproducible computational and experimental
workflow for biological system design.
\end{abstract}

\input{sections/introduction}
\input{sections/methods}
\input{sections/results}
\input{sections/discussion}

\printbibliography
\end{document}
```

**Two-column entry point**

```latex
\DocumentMetadata{
  lang=en-US,
  pdfstandard=ua-2,
  tagging=on,
  tagging-setup={math/setup=mathml-SE}
}

\documentclass[10pt,twocolumn]{article}
\usepackage[
  margin=18mm,
  columnsep=6mm
]{geometry}

\input{preamble}

\begin{document}
\maketitle

\begin{abstract}
We describe a reproducible computational and experimental
workflow for biological system design.
\end{abstract}

\input{sections/introduction}
\input{sections/methods}
\input{sections/results}
\input{sections/discussion}

\printbibliography
\end{document}
```

**Rationale.** Use standard `article`, rather than a DRAGGON article class, because this source is eventually likely to move into a publisher class. `geometry` is confined to the native entry point and therefore disappears cleanly. `draggonlab.sty` contains reusable scientific and brand semantics. `biblatex`/Biber is appropriate while the article remains publisher-neutral because of its richer Unicode/data-model capabilities. citeturn20view2

**Build**

```bash
latexmk -lualatex main-single.tex
latexmk -lualatex main-two.tex
```

**GitHub Actions**

```yaml
name: build-article

on:
  push:
  pull_request:

permissions:
  contents: read

jobs:
  latex:
    runs-on: ubuntu-latest

    steps:
      - name: Checkout
        uses: actions/checkout@v6

      - name: Compile both layouts
        uses: xu-cheng/latex-action@v4
        with:
          root_file: |
            main-single.tex
            main-two.tex
          texlive_version: 2026
          latexmk_use_lualatex: true

      - name: Upload PDFs
        uses: actions/upload-artifact@v7
        with:
          name: journal-article
          path: |
            main-single.pdf
            main-two.pdf
          if-no-files-found: error
```

The LaTeX action explicitly supports multiple root files, selecting TeX Live 2026, and LuaLaTeX through latexmk. citeturn18search1

**Usage notes.** Draft in single column when prose and reviewer annotation matter; use the two-column form to expose float pressure and figure readability. Neither layout should be described as “journal compliant.” As soon as the actual journal is known, add its official class as a publisher entry point and treat that PDF as authoritative for page limits.

### **Conference paper**

A generic conference template should optimize for fast transition to an official venue—not emulate an imaginary conference format.

**File tree**

```text
conference/
├── main.tex
├── metadata.tex
├── sections/
│   ├── introduction.tex
│   ├── approach.tex
│   ├── experiments.tex
│   └── conclusions.tex
├── bib/
│   └── references.bib
├── figures/
├── styles/
│   └── draggonlab.sty
└── .github/workflows/build.yml
```

**Minimal document**

```latex
\DocumentMetadata{
  lang=en-US,
  pdfstandard=ua-2,
  tagging=on
}

\documentclass[10pt,twocolumn]{article}

\usepackage[
  top=18mm,
  bottom=20mm,
  left=18mm,
  right=18mm,
  columnsep=6mm
]{geometry}

\usepackage{styles/draggonlab}
\usepackage{csquotes}
\usepackage[
  backend=biber,
  style=numeric-comp,
  sorting=none
]{biblatex}
\addbibresource{bib/references.bib}

\newif\ifanonymous
\anonymoustrue

\title{Automated Design--Build--Test--Learn Workflows}

\ifanonymous
  \author{Anonymous Authors}
\else
  \author{First Author \and Second Author}
\fi

\date{}

\begin{document}
\maketitle

\begin{abstract}
A compact conference-paper abstract.
\end{abstract}

\input{sections/introduction}
\input{sections/approach}
\input{sections/experiments}
\input{sections/conclusions}

\printbibliography
\end{document}
```

**Class/package rationale.** Standard `article` is intentionally temporary. Generic conference formatting is not sufficiently standardized to justify a DRAGGON conference class. The anonymity switch is a source-level convenience but should be discarded when an official class has its own review mode. ACM is a good illustration: contemporary ACM conference workflows may distinguish `manuscript,review,anonymous` review output from `sigconf` publication output, so the venue class should ultimately own anonymization and formatting. citeturn21search10

**Build**

```bash
latexmk -lualatex \
  -interaction=nonstopmode \
  -halt-on-error \
  -file-line-error \
  main.tex
```

**CI**

```yaml
name: build-conference-paper

on:
  push:
  pull_request:

permissions:
  contents: read

jobs:
  paper:
    runs-on: ubuntu-latest

    steps:
      - uses: actions/checkout@v6

      - uses: xu-cheng/latex-action@v4
        with:
          root_file: main.tex
          texlive_version: 2026
          latexmk_use_lualatex: true

      - uses: actions/upload-artifact@v7
        with:
          name: conference-paper
          path: main.pdf
          if-no-files-found: error
```

**Usage notes.** Once the venue is selected, migrate immediately—**before optimizing to a page limit**. A nominal eight-page generic two-column article has no reliable correspondence to eight pages in `IEEEtran`, `acmart`, LNCS, or an Elsevier class.

### **Beamer presentation with DRAGGON branding**

Beamer is the correct foundation for a DRAGGON theme because it is the standard LaTeX presentation class and is built around PGF, making it straightforward to create a reusable lab-level color/layout layer. citeturn12search0

Use the current DRAGGON palette faithfully but conservatively: violet for structural identity, deep violet for title fields, cyan as a secondary computational/data signal, fluorescent green only as a thin high-signal accent. This follows the existing design specification rather than inventing a disconnected slide identity. fileciteturn2file0L2-L2

**File tree**

```text
presentation/
├── main.tex
├── beamerthemeDRAGGON.sty
├── sections/
│   ├── motivation.tex
│   ├── platform.tex
│   └── results.tex
├── figures/
│   ├── source/
│   └── generated/
├── branding/
│   └── README.md
└── .github/workflows/build.yml
```

**Theme package**

```latex
\NeedsTeXFormat{LaTeX2e}
\ProvidesPackage{beamerthemeDRAGGON}
  [2026/08/07 v1.0 DRAGGON Lab Beamer theme]

\RequirePackage{xcolor}
\RequirePackage{tikz}

\definecolor{DRAGGONPaper}{HTML}{F8FAFC}
\definecolor{DRAGGONInk}{HTML}{0F172A}
\definecolor{DRAGGONMuted}{HTML}{475569}
\definecolor{DRAGGONViolet}{HTML}{7C3AED}
\definecolor{DRAGGONDeepViolet}{HTML}{4C1D95}
\definecolor{DRAGGONGreen}{HTML}{39FF14}
\definecolor{DRAGGONCyan}{HTML}{06B6D4}

\mode<presentation>

\setbeamercolor{normal text}{
  fg=DRAGGONInk,
  bg=DRAGGONPaper
}
\setbeamercolor{structure}{fg=DRAGGONViolet}
\setbeamercolor{frametitle}{
  fg=DRAGGONInk,
  bg=DRAGGONPaper
}
\setbeamercolor{alerted text}{fg=DRAGGONDeepViolet}

\setbeamertemplate{navigation symbols}{}

\setbeamertemplate{frametitle}{%
  \vspace{0.4em}
  \insertframetitle\par
  \vspace{-0.3em}
  \begin{tikzpicture}
    \fill[DRAGGONViolet]
      (0,0) rectangle (11.6,0.035);
    \fill[DRAGGONGreen]
      (11.6,0) rectangle (12.3,0.035);
  \end{tikzpicture}
}

\setbeamertemplate{footline}{%
  \hfill
  \scriptsize\color{DRAGGONMuted}
  DRAGGON Lab
  \quad
  \insertframenumber
  \hspace{1em}\vspace{0.6em}
}

\mode<all>
```

**Minimal presentation**

```latex
\documentclass[
  aspectratio=169,
  10pt
]{beamer}

\usepackage{fontspec}
\setsansfont{Libertinus Sans}
\setmonofont{Libertinus Mono}

\usetheme{DRAGGON}

\title{AI-aided Biodesign Platforms}
\subtitle{Programming Biological Systems}
\author{DRAGGON Lab}
\institute{
  University of Bristol\\
  School of Engineering Mathematics and Technology
}
\date{\today}

\begin{document}

\begin{frame}[plain]
  \titlepage
\end{frame}

\begin{frame}{Research architecture}
  \begin{itemize}
    \item Biological software foundations
    \item Automated design--build--test--learn workflows
    \item AI-aided biodesign
    \item Digital twins of living systems
  \end{itemize}
\end{frame}

\begin{frame}{Model result}
  \begin{block}{Finding}
    The hybrid model improves predictive performance while
    preserving mechanistic interpretability.
  \end{block}
\end{frame}

\end{document}
```

Those research areas are consistent with the lab's currently published research identity. citeturn17view0

**Rendered design sample**

The following artifact uses the DRAGGON violet/deep-violet/green/cyan palette without distributing or fabricating a DRAGGON logo. This matters because the current website repository explicitly reserves logos and branding even though its code and prose use open licenses. citeturn17view1

![Rendered DRAGGON Beamer title-slide concept](sandbox:/mnt/data/draggon-beamer-sample/title-slide.png)

[Download the rendered two-slide Beamer PDF](sandbox:/mnt/data/draggon-beamer-sample/main.pdf)

The actual production theme should add a **logo hook**, not the logo itself:

```latex
\newcommand{\DRAGGONLogo}{%
  \IfFileExists{branding/draggon-logo.pdf}{%
    \includegraphics[
      height=7mm,
      alt={DRAGGON Lab}
    ]{branding/draggon-logo.pdf}%
  }{}%
}
```

**Build**

```bash
latexmk -lualatex main.tex
```

**CI**

```yaml
name: build-slides

on:
  push:
  pull_request:

permissions:
  contents: read

jobs:
  slides:
    runs-on: ubuntu-latest

    steps:
      - uses: actions/checkout@v6

      - uses: xu-cheng/latex-action@v4
        with:
          root_file: main.tex
          texlive_version: 2026
          latexmk_use_lualatex: true

      - uses: actions/upload-artifact@v7
        with:
          name: draggon-slides
          path: main.pdf
          if-no-files-found: error
```

**Usage notes.** Use 16:9 by default. Slides should have one scientific argument per frame; use the fluorescent green accent for state or emphasis but not as the only way to distinguish data series. Avoid tiny multi-panel figures copied directly from papers. Presentation figures should normally be regenerated for presentation scale.

For accessibility, keep strong text/background contrast, provide text descriptions for meaningful graphics, avoid color-only encodings, and make reading order obvious. The DRAGGON web design specification itself targets practical WCAG 2.2 AA characteristics including contrast, semantic landmarks, alt text, diagram summaries, and reduced motion; the slide theme should preserve the same philosophy even though PDF presentation accessibility has its own technical constraints. fileciteturn2file0L2-L2

### **Thesis and technical report**

For theses and substantial reports, KOMA-Script is a better native foundation than heavily patching standard `report`: it provides mature replacements for article/report/book classes with substantial typographic and structural control. citeturn12search1

**File tree**

```text
thesis/
├── main.tex
├── metadata.tex
├── frontmatter/
│   ├── abstract.tex
│   ├── acknowledgements.tex
│   └── declaration.tex
├── chapters/
│   ├── introduction.tex
│   ├── background.tex
│   ├── methods.tex
│   ├── results.tex
│   └── discussion.tex
├── appendices/
│   └── protocols.tex
├── bib/
│   └── references.bib
├── figures/
│   ├── source/
│   └── generated/
├── styles/
│   └── draggonlab.sty
└── .github/workflows/build.yml
```

**Minimal thesis/report**

```latex
\DocumentMetadata{
  lang=en-US,
  pdfstandard=ua-2,
  tagging=on,
  tagging-setup={math/setup=mathml-SE}
}

\documentclass[
  11pt,
  oneside,
  DIV=calc,
  BCOR=8mm,
  headings=big
]{scrreprt}

\usepackage{styles/draggonlab}
\usepackage{scrlayer-scrpage}
\usepackage{csquotes}

\usepackage[
  backend=biber,
  style=numeric-comp,
  sorting=none
]{biblatex}
\addbibresource{bib/references.bib}

\clearpairofpagestyles
\ihead{\headmark}
\ohead{\pagemark}
\automark{chapter}

\title{Automated Design--Build--Test--Learn Workflows\\
       for Synthetic Biological Systems}
\author{Author Name}
\date{2026}

\begin{document}

\maketitle

\pagenumbering{roman}

\input{frontmatter/abstract}
\input{frontmatter/acknowledgements}

\tableofcontents

\clearpage
\pagenumbering{arabic}

\include{chapters/introduction}
\include{chapters/background}
\include{chapters/methods}
\include{chapters/results}
\include{chapters/discussion}

\appendix
\include{appendices/protocols}

\printbibliography

\end{document}
```

**Rationale.** The KOMA class owns long-document pagination, chapter structure, and type area; `scrlayer-scrpage` owns headers and footers; `draggonlab.sty` retains scientific semantics, fonts, colors, math, quantities, and links. This division is cleaner than creating a DRAGGON thesis class before actual University of Bristol thesis-format requirements are encoded.

If Bristol or a doctoral program specifies mandatory title pages, margins, declarations, binding correction, or archival PDF requirements, that is the point at which a dedicated:

```text
draggonthesis.cls
```

would become justified.

**Build**

```bash
latexmk -lualatex \
  -interaction=nonstopmode \
  -halt-on-error \
  -file-line-error \
  main.tex
```

**CI**

```yaml
name: build-thesis

on:
  push:
  pull_request:

permissions:
  contents: read

jobs:
  thesis:
    runs-on: ubuntu-latest

    steps:
      - uses: actions/checkout@v6

      - uses: xu-cheng/latex-action@v4
        with:
          root_file: main.tex
          texlive_version: 2026
          latexmk_use_lualatex: true

      - uses: actions/upload-artifact@v7
        with:
          name: thesis
          path: main.pdf
          if-no-files-found: error
```

**Usage notes.** Use `\include{chapters/...}` at chapter granularity, which makes `\includeonly{chapters/results}` practical while writing a long thesis. Keep tables and figures in independent files whenever they are substantial enough to require revision without editing the surrounding prose. Do not bury data transformations in TeX macros; preprocessing belongs in reproducible analysis scripts.

## Publisher migration

Publisher migration should be viewed as **changing the rendering adapter around stable scientific content**.

A good repository therefore permits:

```text
sections/methods.tex
sections/results.tex
figures/generated/*
bib/references.bib
```

to survive migration mostly unchanged while the following are replaceable:

```text
documentclass
title/author metadata syntax
page geometry
fonts
bibliography commands/style
caption behavior
cross-reference conveniences
accessibility metadata
publisher declarations
```

### Migration matrix

| Publisher | Official class/template direction | What DRAGGON should change | What should survive |
|---|---|---|---|
| **Elsevier** | CAS provides `cas-sc.cls` for one column and `cas-dc.cls` for two columns | Remove native geometry/fonts/biblatex if incompatible; use journal's official Elsevier template and bibliography workflow | Sections, equations, figure files, clean `.bib` data |
| **IEEE** | Use the official IEEE Template Selector / IEEE article template | Replace `article` with official IEEE class; let it control columns/title/authors/captions/bibliography | Scientific content and figures |
| **Springer Nature** | Use current journal/article or series-specific template | Target pdfLaTeX when submission system requires it; remove custom fonts; respect older TeX environment | Conservative TeX content, figures, BibTeX-compatible data |
| **ACM** | Use `acmart` and venue-specified mode | Use review mode required by venue, then publication mode such as `sigconf`; remove independent layout controls | Body content, figure/data sources, cleaned bibliography database |

### Elsevier

Elsevier's current CAS bundle on CTAN contains two classes: `cas-sc.cls` for one-column articles and `cas-dc.cls` for two-column articles, together with corresponding templates and BibTeX-style assets. The bundle is accepted in Elsevier's updated article workflow. citeturn20view5

A migrated entry point may begin as:

```latex
\documentclass[a4paper,fleqn]{cas-sc}
% or:
% \documentclass[a4paper,fleqn]{cas-dc}
```

The exact target must come from the journal's Guide for Authors. Do not decide between `elsarticle`, CAS single-column, and CAS double-column based on the visual appearance you prefer; use what the journal currently requests.

Migration steps:

```text
DRAGGON article
    remove geometry
    remove DRAGGON fonts
    remove custom title/author formatting
    switch bibliography to template workflow
    retain graphicx/math/siunitx only if permitted
    use official front-matter commands
    compile using publisher's expected engine
```

The main benefit of the proposed DRAGGON architecture is that almost all of those removals occur in `main.tex`/`preamble.tex`, not in `methods.tex` or `results.tex`.

### IEEE

IEEE's Author Center provides official article templates and directs authors to its Template Selector to obtain the appropriate publication template. citeturn20view6

Migration principle:

```latex
% Before
\documentclass[10pt,twocolumn]{article}

% After
\documentclass[conference]{IEEEtran}
```

or the journal-specific equivalent provided by IEEE.

Remove:

```text
geometry
custom fonts
custom heading format
independent column settings
custom title layout
lab-specific caption format
native biblatex configuration if template does not support it
```

Keep:

```text
section source
math
SI quantities
figure sources
table data
citation database
semantic macros that do not affect layout
```

Run the publisher's PDF compliance/checking tools rather than assuming that a visually correct local PDF meets submission requirements; IEEE supplies dedicated author tools in addition to its templates. citeturn6search9

### Springer Nature and Springer proceedings

Springer Nature's current author support explicitly tells authors not to use custom fonts, supplies its journal-article template package, and notes that submission-system compiler versions differ. Its current documentation lists TeX Live 2018 for Editorial Manager, TeX Live 2017 for eJournalPress, and TeX Live 2021 for the Springer Nature Article Processing Platform; Snapp submissions must compile with pdfLaTeX. citeturn20view4

That is a strong argument for maintaining this DRAGGON CI target:

```text
LuaLaTeX 2026    -> native lab artifact
pdfLaTeX         -> publisher-compatibility smoke test
```

before submission.

Springer Nature also recommends compiling locally without errors before upload, and documents `.bib`/`.bbl` handling because bibliography conversion is a common failure point. citeturn20view4

For Springer conference proceedings, use the series-specific official proceedings template rather than trying to adapt the generic DRAGGON conference geometry. Springer provides dedicated LaTeX proceedings templates, including templates for its computer-science proceedings workflows. citeturn20view4

### ACM

For ACM, switch to the official `acmart` primary article template. Current ACM conference workflows frequently use a single-column review mode such as:

```latex
\documentclass[
  manuscript,
  review,
  anonymous
]{acmart}
```

and then a publication form such as:

```latex
\documentclass[sigconf]{acmart}
```

when instructed by the venue. The current CHI 2026 publication guidance, for example, explicitly uses the former for anonymous review and `sigconf` for final two-column publication. citeturn21search10

The general lesson is important: **do not infer final ACM layout from review layout**. ACM's TAPS-oriented workflow can deliberately separate the review representation from the publication representation. citeturn21search10

ACM migration should remove almost every native presentation choice:

```text
geometry
font selection
DRAGGON title styling
manual column manipulation
caption styling
bibliography styling
page headers/footers
```

while retaining the content.

### A practical publisher adapter pattern

Instead of branching the whole paper, create a thin publisher entry point:

```text
main.tex                         DRAGGON native
publisher/
    ieee/
        main.tex
    acm/
        main.tex
    elsevier/
        main.tex
    springer/
        main.tex
```

For example:

```latex
% publisher/ieee/main.tex
\documentclass[conference]{IEEEtran}

% Publisher-approved packages here.

\begin{document}

% IEEE metadata here.

\input{../../sections/introduction}
\input{../../sections/methods}
\input{../../sections/results}
\input{../../sections/discussion}

% IEEE bibliography here.

\end{document}
```

This avoids the worst migration pattern: maintaining two diverging copies of `methods.tex`.

## Implementation roadmap and official resources

The DRAGGON Lab should treat this as a small software product rather than a folder of example `.tex` files.

| Stage | Action | Definition of done |
|---|---|---|
| **Foundation** | Create `draggon-latex` repository, `draggonlab.sty`, palette, naming rules, `latexmk` conventions | Article + report compile under TeX Live 2026 |
| **Automation** | Add GitHub Actions, artifact upload, pdfLaTeX compatibility job | Pull requests cannot merge with compilation errors |
| **Template suite** | Add article variants, conference, Beamer, thesis/report | Every template has a minimal compilable example |
| **Validation** | Add ChkTeX policy, unresolved-reference checks, accessibility checks | CI distinguishes errors from accepted warnings |
| **Publisher adapters** | Add minimally maintained IEEE/ACM/Elsevier/Springer smoke examples | Official classes compile against common content fragments |
| **Release engineering** | Introduce semantic tags and immutable CI/action/image pinning | `v1.0.0` can be reproduced from a clean machine |
| **Regression testing** | Add `l3build` tests for package/theme interfaces | Changes to style macros produce controlled test diffs |

`ChkTeX` is specifically designed to detect typographical and LaTeX source problems, while `latexindent` provides structured LaTeX formatting; both are appropriate development tools, although lint rules should be tuned so stylistic warnings do not become meaningless CI noise. citeturn13search1turn13search2

For the style/theme repository, use `l3build` regression tests for semantic commands and environments. Ordinary manuscripts do not need `l3build`; they need latexmk. citeturn13search3

A template-library test matrix should look roughly like:

```text
                        LuaLaTeX    pdfLaTeX
article single             ✓           ✓
article two-column         ✓           ✓
conference                 ✓           ✓
Beamer                     ✓           optional
thesis/report              ✓           ✓
DRAGGON accessibility      ✓           test
publisher adapters         venue engine only
```

LuaLaTeX is the native target because of modern Unicode/OpenType and accessibility support; pdfLaTeX remains a compatibility target because real publisher infrastructure continues to require it. citeturn20view1turn20view4

A high-assurance repository should also minimize GitHub Actions permissions:

```yaml
permissions:
  contents: read
```

and eventually replace major action tags with full verified SHAs. GitHub explicitly recommends least privilege and full-SHA pinning to limit the consequences of compromised workflow dependencies. citeturn19search0turn19search1

### Recommended `latexmkrc`

The simplest robust policy is actually to keep most options on the command line and let editors/CI invoke the same command. If a project wants an explicit native default:

```perl
# latexmkrc

$interaction = 'nonstopmode';

# Keep generated auxiliaries in a dedicated directory if the
# publisher workflow permits it.
# $out_dir = 'build';

# Let latexmk discover bibliography dependencies normally.
```

I would **not** globally force an output directory in the shared template because some publisher upload systems and Overleaf projects behave more predictably when `.aux`, `.bbl`, and final PDF paths remain conventional.

### Recommended Makefile facade

```make
.PHONY: pdf watch clean distclean figures check

pdf:
	latexmk -lualatex -interaction=nonstopmode \
		-halt-on-error -file-line-error main.tex

watch:
	latexmk -lualatex -pvc main.tex

figures:
	./scripts/generate-figures.sh

check:
	chktex -q main.tex
	latexmk -lualatex -halt-on-error -file-line-error main.tex

clean:
	latexmk -c

distclean:
	latexmk -C
```

The Makefile does not replace latexmk's dependency logic; it gives researchers a stable human-facing command vocabulary.

### Recommended `.gitignore`

```gitignore
# LaTeX auxiliaries
*.aux
*.bcf
*.blg
*.fdb_latexmk
*.fls
*.log
*.nav
*.out
*.run.xml
*.snm
*.synctex.gz
*.toc
*.vrb

# Build directories
build/
out/

# OS/editor
.DS_Store
*.swp

# Keep deliberate released PDFs only.
main.pdf
```

Do **not** blindly ignore all PDFs because reproducible vector figures are frequently stored as PDF assets.

### Bibliography database policy

Treat `references.bib` as data.

Normalize names:

```bibtex
author = {Goni-Moreno, Angel and Doe, Jane Q.},
```

rather than hand-formatting display forms. Store persistent identifiers whenever available:

```bibtex
doi  = {...},
url  = {...},
isbn = {...},
```

and let bibliography styles decide what appears.

Keep capitalization that must survive style transformation protected:

```bibtex
title = {An {SBOL}-Based Workflow for Automated Biodesign}
```

Do not paste publisher-rendered bibliography strings into `note` fields.

For native DRAGGON work, biblatex/Biber can validate and transform substantially richer bibliographic data than classic BibTeX alone. citeturn20view2

### Source-of-truth policy

For projects with both GitHub and Overleaf:

```text
GitHub repository = canonical history
Overleaf           = collaborative editing endpoint
CI PDF             = reproducibility reference
publisher PDF      = submission artifact
tagged native PDF  = accessibility/archival artifact when appropriate
```

This explicitly permits the **accessible archival PDF and publisher submission PDF to differ in formatting** while sharing the same scientific content. That is currently a pragmatic necessity because modern LaTeX's PDF/UA-2 functionality is evolving much faster than some publisher compilation infrastructure. citeturn20view1turn20view4

### Primary and official resource index

| Area | Primary / official resource |
|---|---|
| TeX Live | [TeX Live — TeX Users Group](https://www.tug.org/texlive/) |
| MacTeX | [MacTeX — TeX Users Group](https://www.tug.org/mactex/) |
| MiKTeX | [MiKTeX](https://miktex.org/) citeturn22view2 |
| LaTeX documentation | [LaTeX Project documentation](https://www.latex-project.org/help/documentation/) |
| Tagged PDF / accessibility | [LaTeX Tagging Project usage instructions](https://tagging-project.latex-project.org/documentation/usage-instructions) citeturn20view0 |
| latexmk | [CTAN: latexmk](https://ctan.org/pkg/latexmk) citeturn22view6 |
| arara | [arara documentation](https://islandoftex.gitlab.io/arara/) |
| biblatex | [CTAN: biblatex](https://ctan.org/pkg/biblatex) citeturn20view2 |
| natbib | [CTAN: natbib](https://ctan.org/pkg/natbib) |
| microtype | [CTAN: microtype](https://ctan.org/pkg/microtype) |
| siunitx | [CTAN: siunitx](https://ctan.org/pkg/siunitx) |
| booktabs | [CTAN: booktabs](https://ctan.org/pkg/booktabs) |
| hyperref | [CTAN: hyperref](https://ctan.org/pkg/hyperref) |
| PGFPlots | [CTAN: pgfplots](https://ctan.org/pkg/pgfplots) |
| Beamer | [CTAN: beamer](https://ctan.org/pkg/beamer) |
| KOMA-Script | [CTAN: KOMA-Script](https://ctan.org/pkg/koma-script) |
| VS Code LaTeX Workshop | [LaTeX Workshop source/documentation](https://github.com/James-Yu/LaTeX-Workshop) citeturn22view3 |
| TeXstudio | [TeXstudio](https://texstudio.org/) citeturn22view4 |
| GitHub Actions security | [GitHub secure-use reference](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions) citeturn19search0 |
| LaTeX GitHub Action | [xu-cheng/latex-action](https://github.com/xu-cheng/latex-action) citeturn18search1 |
| IEEE templates | [IEEE Article Templates](https://journals.ieeeauthorcenter.ieee.org/create-your-ieee-journal-article/authoring-tools-and-templates/tools-for-ieee-authors/ieee-article-templates/) citeturn20view6 |
| Springer Nature | [Springer Nature LaTeX author support](https://www.springernature.com/gp/authors/campaigns/latex-author-support) citeturn20view4 |
| ACM | [ACM proceedings templates](https://www.acm.org/publications/proceedings-template) |
| Elsevier CAS | [CTAN: Elsevier CAS templates](https://ctan.org/pkg/els-cas-templates) citeturn20view5 |
| DRAGGON Lab identity | [DRAGGON Lab](https://draggonlab.org/) citeturn17view0 |
| DRAGGON design/source | [DRAGGON Lab website source](https://github.com/DRAGGON-Lab/draggon-lab.github.io) citeturn17view1 |

The central engineering conclusion is that the DRAGGON LaTeX system should be designed exactly as the lab approaches biological software infrastructure: **modular interfaces, reproducible transformations, machine-testable builds, explicit metadata, separation of concerns, and adapters at external boundaries**. That model aligns particularly well with the lab's stated emphasis on open software, standards-enabled metadata, automated DBTL workflows, and reproducible programmable biology. citeturn17view0

A disciplined `draggonlab.sty` plus thin document entry points, TeX Live 2026/LuaLaTeX for native work, pdfLaTeX compatibility testing, latexmk everywhere, reproducible figure sources, Biber/biblatex where the lab controls the bibliography layer, and publisher classes only at the publication boundary gives the lab a template system that can remain technically maintainable even as LaTeX accessibility support, publisher infrastructure, and DRAGGON's own research identity evolve.
