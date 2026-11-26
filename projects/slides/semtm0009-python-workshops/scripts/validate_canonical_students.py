"""Validate P1/P2 student and reference notebooks without changing sources."""
from __future__ import annotations

import hashlib
from pathlib import Path
import re
import tempfile

import nbformat
from nbclient import NotebookClient

from generate_canonical_students import NAMES, build_reference, build_student
from generate_p1_instructor import build_notebook as p1_instructor
from generate_p2_instructor import build_notebook as p2_instructor

ROOT = Path(__file__).resolve().parents[1]
EXPECTED_FIGURES = {"p1": {"student": 8, "solutions": 11},
                    "p2": {"student": 17, "solutions": 23}}
WORKED_CORE = {
    "p1": ("p1-1-model", "p1-1-numerical-example", "p1-2-simulations",
           "p1-3-phase", "p1-4-nullclines", "p1-5-stability",
           "p1-6-natural", "p1-7-pseudo"),
    "p2": ("p2-toggle-one-state", "p2-toggle-timeseries", "p2-toggle-phase",
           "p2-toggle-basins", "p2-toggle-branches", "p2-toggle-map",
           "p2-rep-one-state", "p2-rep-timeseries", "p2-rep-amplitude-sweep",
           "p2-rep-sweep-traces", "p2-rep-signal-code", "p2-rep-space",
           "p2-rep-sweep", "p2-rep-orbit-envelope"),
}


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _normalise_code(source: str) -> str:
    return "\n".join(line.lstrip() for line in source.strip().splitlines())


def check_slide_alignment(which: str, student) -> None:
    tex = (ROOT / "src" / NAMES[which].replace(".ipynb", ".tex")).read_text()
    sections = re.findall(r"\\section\{(P[12]\.\d+ [^}]+)\}", tex)
    sections = [section.replace("--", "–") for section in sections]
    expected = [f"P{which[-1]}.{index} " for index in
                range(1, 9 if which == "p1" else 11)]
    assert len(sections) == len(expected), (which, sections)
    for prefix, section in zip(expected, sections):
        assert section.startswith(prefix), (which, section)
        assert "## " + section in "\n".join(c.source for c in student.cells
                                           if c.cell_type == "markdown"), section
    code = "\n".join(_normalise_code(c.source) for c in student.cells
                     if c.cell_type == "code")
    listings = re.findall(r"\\begin\{lstlisting\}(?:\[[^]]*\])?\n(.*?)\n\\end\{lstlisting\}",
                          tex, flags=re.DOTALL)
    assert listings, which
    for listing in listings:
        assert _normalise_code(listing) in code, (which, listing)


def execute_copy(path: Path, notebook, expected_figures: int) -> tuple[int, int]:
    with tempfile.TemporaryDirectory(prefix="semtm0009-variant-") as temporary:
        copy = Path(temporary) / path.name
        nbformat.write(notebook, copy)
        executed = nbformat.read(copy, as_version=4)
        NotebookClient(executed, timeout=600, kernel_name="python3",
                       resources={"metadata": {"path": str(ROOT)}}).execute()
    figures = sum("image/png" in output.get("data", {}) for cell in executed.cells
                  if cell.cell_type == "code" for output in cell.outputs)
    assert figures == expected_figures, (path, figures, expected_figures)
    todo_messages = sum("TODO:" in str(output.get("text", "")) for cell in executed.cells
                        if cell.cell_type == "code" for output in cell.outputs)
    return figures, todo_messages


def main() -> None:
    manifest = (ROOT / "release/student-files.txt").read_text()
    assert "notebooks/solutions/" not in manifest and "notebooks/instructor/" not in manifest
    for which, name in NAMES.items():
        instructor = p1_instructor() if which == "p1" else p2_instructor()
        instructor_cells = {cell.id: cell for cell in instructor.cells}
        for variant, generated in (("student", build_student(which)),
                                   ("solutions", build_reference(which))):
            path = ROOT / "notebooks" / variant / name
            before = digest(path)
            notebook = nbformat.read(path, as_version=4)
            assert [(c.id, c.cell_type, c.source) for c in notebook.cells] == [
                (c.id, c.cell_type, c.source) for c in generated.cells], path
            ids = [cell.id for cell in notebook.cells]
            assert len(ids) == len(set(ids)), path
            assert all(not c.get("outputs", []) and c.get("execution_count") is None
                       for c in notebook.cells if c.cell_type == "code"), path
            assert all("instructor-only" not in c.metadata.get("tags", [])
                       for c in notebook.cells), path
            source = "\n".join(c.source for c in notebook.cells)
            assert not any(ord(char) < 32 and char not in "\n\t" for char in source), path
            if variant == "student":
                assert "Expected:" not in source and "[COMMON ERROR]" not in source
                student_cells = {cell.id: cell for cell in notebook.cells}
                for cell_id in WORKED_CORE[which]:
                    assert student_cells[cell_id].source == instructor_cells[cell_id].source, cell_id
                if which == "p1":
                    assert "return np.array([np.nan, np.nan])" in student_cells["p1-8-fhn-timeseries"].source
                else:
                    assert "return np.array([np.nan, np.nan])" in student_cells["p2-bruss-model-code"].source
                    assert "analytic equilibrium is" not in source
                check_slide_alignment(which, notebook)
            else:
                assert "TODO:" not in source, path
            figures, todos = execute_copy(path, notebook, EXPECTED_FIGURES[which][variant])
            assert todos == (1 if variant == "student" else 0), (path, todos)
            assert digest(path) == before, f"source notebook changed: {path}"
            print(f"{variant} {name}: clean kernel, {figures} figures, {todos} TODO output; sha256 {before}")


if __name__ == "__main__":
    main()
