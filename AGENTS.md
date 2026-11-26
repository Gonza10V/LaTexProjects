# Repository instructions for document agents

## Mandatory document and toolchain workflow

This is a **LaTeX-first document repository**. For any paper or slide task:

1. Read [`docs/agent-harness.md`](docs/agent-harness.md), then the
   [`authoring guide`](docs/authoring-guide.md) and the target project's
   `Tectonic.toml`.
2. Put deliverable document source in `src/*.tex`. Markdown is allowed for
   planning, claim/evidence ledgers, provenance, audits, and README files, but
   **a Markdown manuscript is not the final paper or slide deliverable**.
3. Start from `templates/papers/base/` or `templates/slides/base/`, import the
   shared `tex/draggonlab.sty` or Beamer theme, and retain the DRAGGON Lab
   palette and semantic commands unless a publisher template overrides them.
4. Use the repository-local Tectonic entry point, never an improvised
   `pdflatex`, `xelatex`, Pandoc, or Markdown-to-PDF path:

   ```sh
   ./scripts/tectonic.sh --version
   ./scripts/build-project.sh paper <project-name>
   ./scripts/build-project.sh slides <project-name>
   ```

5. Compile before delivery, inspect the LaTeX log, rasterize or otherwise
   visually inspect every PDF page, and return a clickable pointer to the PDF
   under the project's `build/` directory. Do not describe a draft as complete
   when compilation or visual inspection is `not_run`.

The pinned compatibility unit is Tectonic 0.17.x, the
`tlextras-2022.0r0` bundle declared by each manifest, and Biber 2.17 when the
document uses `biblatex`. The repository wrapper sets the reproducibility
epoch and local cache. It may reuse the previously validated workshop-local
Tectonic 0.17.0 binary, but it does not install or update tools automatically.

## Environment mutation approval gate

Environment inspection and use are allowed without approval; environment
creation, repair, installation, or update are not. **An agent must ask the
user and receive explicit approval before** any of the following in this
folder:

- running `make install-tectonic`, `scripts/install-tectonic.sh`, `uv sync`,
  `uv lock`, or any `brew`, `pip`, `npm`, `cargo`, or comparable installer;
- creating, recreating, repairing, or synchronizing a `.venv`;
- changing a dependency lockfile, `tools/tectonic/VERSION`, a Tectonic bundle
  URL, a compiler version, or the CI toolchain;
- deleting or replacing a tool cache or environment because it appears stale.

Before asking, perform read-only diagnosis. Report the current version or
failure, the expected pinned version, the exact proposed command, whether it
uses the network, and which environment/files it will change. Wait for the
answer. Agents must not interpret this file as approval and must not set
`USER_APPROVED=yes` or pass `--user-approved` on their own.

For a missing Tectonic binary, the approved command is:

```sh
make install-tectonic USER_APPROVED=yes
```

For Python work, there is no repository-wide virtual environment. Use the
nearest project owning `pyproject.toml` and `uv.lock`. The currently validated
example is `projects/slides/semtm0009-python-workshops/.venv` (Python 3.12):

```sh
cd projects/slides/semtm0009-python-workshops
./scripts/python.sh --version
./scripts/python.sh scripts/verify_notebooks.py
```

The wrapper enforces `uv run --no-sync` and redirects uv and Matplotlib caches
from an agent's possibly read-only home directory into the ignored project
`.tools/` directory. If it fails because the virtual environment is missing or
stale, stop and ask before proposing
`./scripts/sync-python-env.sh --user-approved`. Updating the lock or dependency
versions is a separate change and requires a second, explicit approval. Normal
compilation may populate the cache for the already pinned TeX bundle; that is
build cache material, not permission to change the pinned toolchain.

## Scientific comparison contract

Apply these rules to every paper, slide deck, table, and mirrored-column
comparison in this repository:

1. Add an explicit comparison axis and make both sides answer the same
   scientific question.
2. Match construct, units, denominator, dataset or split, checkpoint stage,
   and evidence type whenever the information exists.
3. Report exact values on both sides when known. Do not compare a number such
   as a parameter count with a qualitative label such as “medium scale.”
4. Pair architecture with architecture, exposure with exposure, held-out
   evaluation with held-out evaluation, memory diagnostics with memory
   diagnostics, and generation diagnostics with generation diagnostics.
5. Keep engineering accomplishments (hardware, resumability, throughput) in
   their own operational comparison unless the claim itself is engineering.
6. Expand project-internal labels on first use; keep the internal label only as
   a secondary shorthand. For example, explain E25 as a 25-million-base
   exposure target.
7. Treat active, complete, blocked, and pending as status qualifiers, not as
   substitute scientific metrics.
8. When protocols differ, label the comparison descriptive or unmatched and
   state the relevant differences. Do not imply a causal improvement.
9. State missing evidence as “not yet evaluated” or “pending”; never fill the
   gap with an unrelated proxy.
10. Before delivery, read each comparison row horizontally and verify that the
    two cells have the same semantic role and can be interpreted by a reader
    without project-specific knowledge.

<!-- graft:start -->
## Graft — repo context graph

This repo is indexed in `graft/`: small linked markdown nodes that explain each
system and carry exact file:line spans, kept in sync with the code through git.

For ANY task here — understanding how something works, finding where code lives,
or scoping a change — get context from the graph before grepping or opening
source files. Re-ask freely (it's cheap) and reuse literal identifiers you
already have (symbol, error string, file name) as the query. New to this repo?
Run `graft map` first — a token-budgeted orientation (dir clusters, hubs,
hotspots), no LLM, no key.

- Run `graft ask "<your question>" --source` → ranked nodes with the relevant
  code spans inlined (each hit's ≤8-line crux by default; `--full` for whole
  definitions when the crux isn't enough). Match the tool to the task shape:
  for understanding or editing, the top node IS the answer — cite its
  `covers:` file:line spans and edit straight from `--source`. For
  exhaustive tasks ("every occurrence / every caller of this pattern"), ranked
  results are top-N, not complete — run `graft grep "<literal>"` instead
  (exhaustive over indexed files, grouped by enclosing symbol), falling back
  to raw `grep -rn` only for unindexed files.
- `graft skeleton <file>` → every definition's signature + span, ~10× cheaper
  than reading the file; use it to skim an API surface.
- `graft callers <symbol>` gives precomputed, exact edges — who calls this.
  Add `--direction out` for what it calls, or `--depth N` to walk
  transitively for the full blast radius. For structural questions, skip
  ranking and use this directly.
- Or browse: `graft/INDEX.md` lists every node; follow the links.
- Monorepos and folders of multiple repos rank fairly across sub-projects —
  hits carry `[scope/]` labels naming which one they're from. Narrow with
  `graft ask "<task>" --in <scope>/` once you know where you're working.

If a returned span is truncated ("+N more lines"), open the file at that exact
range before finalizing. Only open source files when a node genuinely lacks a
needed detail, and then at the exact file:line the node points to — never
re-read whole files.

After big code changes, refresh the graph with `graft build` (deterministic,
no API key, $0).
<!-- graft:end -->
