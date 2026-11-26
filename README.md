# DRAGGON Lab LaTeX Projects

This repository is the canonical home for DRAGGON Lab papers, slide decks,
shared LaTeX conventions, and the evidence used to produce them. It treats a
scientific document as a reproducible build: prose, citations, figures, data,
and source material are versioned together and compiled with a pinned
Tectonic toolchain.

## Quick start

Run the non-installing repository wrapper first:

```bash
./scripts/tectonic.sh --version
```

It reuses the pinned repository-local Tectonic 0.17.0 environment. If that
environment is missing or invalid, read [the agent harness](docs/agent-harness.md)
and obtain explicit user approval before running
`make install-tectonic USER_APPROVED=yes`. Projects using `biblatex` also need
Biber 2.17. Then create and build a project:

```bash
make new-paper NAME=promoter-model
make new-slides NAME=promoter-model-talk
```

Each `new-*` command scaffolds the source and immediately produces its PDF.
Generated PDFs and logs are written inside each project's `build/` directory.
Use `make paper` or `make slides` to rebuild one project, `make all` to compile
every template and project, and `make check` to build everything and inspect
all logs for unresolved citations or references.

Project names must use lower-case kebab case, such as `model-validation`.
Scaffolding refuses path components and never overwrites an existing project.

## Repository map

```text
tex/                    shared scientific style and Beamer theme
templates/papers/base/  canonical journal-article starter
templates/slides/base/  canonical 16:9 Beamer starter
projects/papers/        working paper projects
projects/slides/        working presentation projects
docs/                   authoring, build, release, and research guidance
scripts/                safe scaffolding, build, and log-check helpers
tools/                  reviewed tool versions and checksums (not binaries)
```

Every working project owns its `data/`, `figures/`, and `sources/` trees.
This prevents evidence from one manuscript being mistaken for evidence used
by another. See [the authoring guide](docs/authoring-guide.md) for the complete
layout and provenance policy.

## Build policy

- Tectonic is the authoritative everyday compiler.
- `scripts/tectonic.sh` is the canonical local entry point and never installs
  or upgrades the toolchain automatically.
- The Tectonic support bundle and Biber compatibility unit are reviewed and
  pinned in each `Tectonic.toml` and in CI.
- Shell escape is disabled. Generate expensive figures before compiling the
  document and commit deliberate, reproducible figure artifacts.
- Publisher classes and their required engines override lab conventions at
  submission time. Do not add publisher-owned classes to the shared style.
- GitHub is the canonical history; CI PDFs are reproducibility references.
- Every push and pull request builds all discovered templates and projects;
  their PDFs and logs are retained as CI artifacts.

## Licensing

Repository-owned templates, scripts, documentation, and examples are
licensed under the [MIT License](LICENSE). Third-party publisher files,
research sources, datasets, logos, and other branding retain their own terms
and are not relicensed by this repository.
