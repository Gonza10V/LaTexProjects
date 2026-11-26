# Agent harness and environment contract

This page is the operational entry point for agents working in the DRAGGON Lab
LaTeX repository. It records the harness audit performed on 2026-09-30 at Git
commit `da663fc33ef435748efc9a63ec4a5ccff1a2d4e2`; the worktree already contained
uncommitted repository material, so the commit identifies the inspected base,
not a clean release.

## Audit result

| Axis | Observed state | Required agent behavior |
|---|---|---|
| Deliverable source | Canonical templates and projects use `src/*.tex`; some projects also contain Markdown planning artifacts. | Papers and slides must be delivered from LaTeX. Markdown may support the work but may not replace the compiled manuscript. |
| Shared visual system | `tex/draggonlab.sty` and the shared Beamer theme define the DRAGGON Lab palette and semantics. | Import the shared style/theme; do not recreate branding ad hoc. |
| Compiler | CI pins Tectonic 0.17.0. No global Tectonic was available during the audit. | Use `scripts/tectonic.sh`, which locates a reviewed repository-local binary and never auto-installs. |
| Known-working local tool | The workshop project contains a functioning Tectonic 0.17.0 x86_64 macOS binary. The last successful paper build also left a complete pinned-bundle cache at `/private/tmp/tectonic-vcc-cache`; the workshop cache alone is incomplete for article builds. | The root wrapper may reuse the binary and complete host cache read-only. New installs go under root `.tools/` only after approval. The temporary-cache bridge is host-local, not a portable repository dependency. |
| Bibliography tool | CI pins Biber 2.17; no local Biber was available during the audit. | Projects using `biblatex` need Biber 2.17. Diagnose and ask before installation; do not silently change bibliography systems to avoid the dependency. |
| Python environment | Only the SEMTM0009 workshop declares a locked Python environment. Its existing `.venv` ran Python 3.12.13 with NumPy 2.0.2, SciPy 1.18.1, and Matplotlib 3.11.2 under uv 0.11.29. Direct uv use failed under the agent sandbox because the default home cache was read-only. | Reuse it with the project's `scripts/python.sh`, which enforces `--no-sync` and uses project-local caches. Ask before synchronization, recreation, or dependency/lock updates. Do not invent a repository-wide Python environment. |
| Build helpers | Root `Makefile` and `scripts/` scaffold, compile, and inspect logs. | Use these helpers instead of one-off compiler commands. |
| CI | `.github/workflows/latex.yml` builds all manifests and validates the workshop notebooks. | Keep local commands compatible with CI pins; inspect CI configuration before changing the compatibility unit. |

## Resource map

- Agent rules and approval gate: [`../AGENTS.md`](../AGENTS.md)
- Repository overview: [`../README.md`](../README.md)
- Authoring and evidence layout: [`authoring-guide.md`](authoring-guide.md)
- Build/release compatibility unit: [`build-and-release.md`](build-and-release.md)
- Submission checks: [`submission-checklist.md`](submission-checklist.md)
- Paper template: [`../templates/papers/base/`](../templates/papers/base/)
- Slide template: [`../templates/slides/base/`](../templates/slides/base/)
- Shared LaTeX style: [`../tex/draggonlab.sty`](../tex/draggonlab.sty)
- Pinned compiler version and checksum: [`../tools/tectonic/`](../tools/tectonic/)
- Non-installing compiler wrapper: [`../scripts/tectonic.sh`](../scripts/tectonic.sh)
- Approval-gated installer: [`../scripts/install-tectonic.sh`](../scripts/install-tectonic.sh)
- Project builder: [`../scripts/build-project.sh`](../scripts/build-project.sh)
- Log checker: [`../scripts/check-latex-log.sh`](../scripts/check-latex-log.sh)

## Read-only preflight

Run these checks before changing source or proposing an environment update:

```sh
git status --short
./scripts/tectonic.sh --version
command -v biber || command -v tectonic-biber || true
find projects -name Tectonic.toml -print
```

For a Python-bearing project, change into that project and check the existing
environment without synchronization:

```sh
uv --version
./scripts/python.sh --version
```

If either command fails, report it as an environment problem. Do not install,
repair, recreate, synchronize, or upgrade until the user explicitly approves
the exact proposed mutation.

## Standard document workflow

Create from the canonical template:

```sh
make new-paper NAME=my-paper
make new-slides NAME=my-talk
```

Build an existing project:

```sh
./scripts/build-project.sh paper my-paper
./scripts/build-project.sh slides my-talk
./scripts/check-latex-log.sh projects/papers/my-paper
```

The source of record is LaTeX under `src/`; the deliverable is the PDF under
`build/`. After compilation, inspect the log and every rendered page. Record
the compiler version, command, Git revision, dirty state, PDF path, page count,
and checksum in the project provenance notes.

New project names are lower-case kebab case. The builder also accepts safe
underscore names only to keep existing legacy projects reproducible; do not use
that compatibility path when scaffolding new work.

## Approval-gated recovery

When the pinned Tectonic binary is missing or invalid, ask the user using a
concrete request such as:

> Tectonic 0.17.0 is missing for `<platform>`. May I run
> `make install-tectonic USER_APPROVED=yes`? It downloads the reviewed release
> archive from GitHub and writes only to `.tools/`.

Only after an affirmative response may the agent run that command. The
installer verifies the reviewed archive checksum and refuses platforms without
a pinned checksum.

When a locked Python environment is missing or stale, identify the owning
project and ask, for example:

> The existing project `.venv` cannot satisfy `uv.lock`. May I run
> `./scripts/sync-python-env.sh --user-approved` in `<project>`? This will
> create or modify that project's `.venv` from the frozen lock but will not
> change the lockfile.

Changing dependency versions or regenerating `uv.lock` is a separate update;
ask again with the proposed version changes and validation plan.

## Verification evidence from this audit

No compiler, Python dependency, lockfile, or virtual environment was installed
or updated during the audit.

| Check | Result | Evidence |
|---|---|---|
| Shell syntax | Pass | `sh -n` accepted the root Tectonic installer/wrapper, builders, and both workshop Python-environment wrappers. |
| Pinned compiler discovery | Pass | `./scripts/tectonic.sh --version` returned `Tectonic 0.17.0` using the validated local binary. |
| Tectonic mutation gate | Pass | Both the installer without `--user-approved` and `make install-tectonic` without `USER_APPROVED=yes` exited with status 2 before writing or downloading. |
| Existing Python environment reuse | Pass | `./scripts/python.sh --version` returned `Python 3.12.13` with `uv run --no-sync`; project-local caches avoided the read-only home-cache failure. |
| Python mutation gate | Pass | `./scripts/sync-python-env.sh` without `--user-approved` exited with status 2 before synchronization. |
| Standard paper build | Pass | `./scripts/build-project.sh paper multiresolution_virtual_cell` compiled the existing legacy-named project through the root wrapper. |
| Offline reproducibility | Pass | `tectonic -X build --only-cached --keep-logs` completed using the pinned bundle cache. |
| PDF and log | Pass | The paper has 15 pages, SHA-256 `b4b731f47acc53ce16a9a6126f4e12eacf06c6cdcabe7c6fad4e368ef78a1be6`, and the repository log checker reported no unresolved citation/reference diagnostics. |
| Repository-wide build | Not run | Some manifests use `biblatex`, while local Biber 2.17 is absent. Installing it is correctly blocked pending explicit user approval. |
