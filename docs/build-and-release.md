# Build and release

## Reproducibility identity

A released PDF is identified by the source Git commit, template version,
Tectonic version, support bundle, Biber version, font set, external figure
artifacts, and release timestamp policy. Upgrade these as one reviewed unit.

The initial compatibility unit is:

```text
Tectonic: 0.17.x
Bundle:   tlextras-2022.0r0
Biber:    2.17 (matched to biblatex 3.17 in the pinned bundle)
Shell:    disabled
```

The public bundle is deliberately pinned even though it is older than the
compiler. Currency and reproducibility are different properties. Bundle
updates require clean builds of both templates, bibliography validation, log
inspection, and visual PDF review.

## Normal workflow

1. Confirm the pinned compiler with `./scripts/tectonic.sh --version`. If it is
   missing or stale, follow the approval gate in `AGENTS.md`; do not install or
   update it automatically.
2. Create and immediately compile a project with `make new-paper` or
   `make new-slides`.
3. Rebuild locally using `make paper` or `make slides`; use `make all` to
   regenerate every repository PDF.
4. Commit source, bibliography, figure provenance, and deliberate artifacts.
5. Open a pull request and review the CI PDF as well as the source diff.
6. Resolve missing citations, references, files, and meaningful warnings.
7. Tag an approved external release and archive its exact source and PDF.

The CI workflow discovers every Tectonic manifest, uses read-only repository
permissions, and uploads all PDFs and logs as build artifacts. An archival
release should additionally record the PDF checksum and the complete
compatibility unit above.

## Publisher submissions

Freeze the scientific content, create a submission branch, adopt the official
publisher class and bibliography system, remove lab geometry/fonts/theme, and
compile with the publisher-supported engine. Archive the exact submitted
source and PDF. Publisher files retain their original licenses.
