"""Execute every distributable and instructor notebook in an isolated kernel."""

from __future__ import annotations

from pathlib import Path

import nbformat
from nbclient import NotebookClient


ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    notebooks = sorted((ROOT / "notebooks").glob("*/practical*.ipynb"))
    if not notebooks:
        raise SystemExit("no notebooks found; run scripts/generate_notebooks.py first")
    for notebook_path in notebooks:
        notebook = nbformat.read(notebook_path, as_version=4)
        client = NotebookClient(
            notebook, timeout=180, kernel_name="python3",
            shutdown_kernel="immediate", resources={"metadata": {"path": str(ROOT)}},
        )
        client.execute()
        nbformat.write(notebook, notebook_path)
        print(f"executed {notebook_path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
