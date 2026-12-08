#!/usr/bin/env python3
"""Why every variable is now called data2 — in exactly one line.

make.fun entry for competition
u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff.

The program reads its own repository, measures it honestly, and answers
the question in exactly one line. The line is computed from real numbers
(files, lines, functions, comment lines, TODOs, and mentions of the name
data2 in its own source), so it is deterministic: the same repository
always produces the same line.

Writes the one-liner to /output/entry.txt and prints it.
The joke is original work, written for this entry.
"""

import os
from pathlib import Path


def measure(root: Path) -> dict:
    """Count the repo's Python files, lines, functions, comments, TODOs."""
    py_files = sorted(
        p for p in root.rglob("*.py")
        if ".git" not in p.parts
    )
    total_lines = 0
    comment_lines = 0
    todo_lines = 0
    functions = 0
    data2_mentions = 0
    for path in py_files:
        text = path.read_text(encoding="utf-8", errors="ignore")
        lines = text.splitlines()
        total_lines += len(lines)
        data2_mentions += text.count("data2")
        comment_lines += sum(
            1 for line in lines if line.strip().startswith("#")
        )
        todo_lines += sum(1 for line in lines if "TODO" in line)
        functions += sum(
            1 for line in lines if line.startswith("def ")
            or line.startswith("    def ")
        )
    return {
        "files": len(py_files),
        "lines": total_lines,
        "comments": comment_lines,
        "todos": todo_lines,
        "functions": functions,
        "data2_mentions": data2_mentions,
    }


def data2_line(stats: dict) -> str:
    """One line: why every variable is now called data2."""
    files = stats["files"]
    lines = stats["lines"]
    functions = stats["functions"]
    comments = stats["comments"]
    todos = stats["todos"]
    data2_mentions = stats["data2_mentions"]
    file_word = "file" if files == 1 else "files"
    function_word = "function" if functions == 1 else "functions"
    comment_word = "comment line" if comments == 1 else "comment lines"
    todo_word = "TODO" if todos == 1 else "TODOs"
    mention_word = "time" if data2_mentions == 1 else "times"
    return (
        f"Every variable is now called data2 because data1 was promoted "
        f"to production, data filed for a rename, and after {lines} lines, "
        f"{functions} {function_word}, {comments} {comment_word} and "
        f"{todos} {todo_word} of committee debate across {files} Python "
        f"{file_word}, this program still could not think of a better "
        f"name — so data2 it is, a name now appearing {data2_mentions} "
        f"{mention_word} in this very program's source and counting."
    )


def main() -> None:
    root = Path(__file__).resolve().parent
    line = data2_line(measure(root))
    assert line.count("\n") == 0, "the entry must be exactly one line"
    assert len(line) > 40, "the entry is suspiciously short"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
