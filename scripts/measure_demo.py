# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Measure what repo2llm does on the demo project and write ``data/demo-measurements.json``.

Purpose
-------
Every number that the README art and the five README files show about the tool comes from
this file: it runs ``src/contextizer.py`` on ``examples/demo-project`` and on small projects
built in a temporary directory, and reads the module and the tests. Nothing is typed by hand.
The numbers are counts of files, lines and bytes of the captured standard output, plus booleans
about the rules. They do not depend on the machine as long as the checkout keeps LF line endings
and UTF-8 text (the script asks the child process for UTF-8); only macOS and Linux were run.

Inputs
------
``src/contextizer.py``, ``tests/*.py`` and the folder ``examples/demo-project``.

Outputs
-------
``data/demo-measurements.json`` (sorted keys, two-space indent, final newline).

How to run
----------
``python3 scripts/measure_demo.py`` from the repository root (standard library only). The
tests re-run :func:`measure` and compare it with the committed file.

Status
------
Presentation of facts measured on the code at hand; nothing here is an analysis.

Author
------
Carlos Ulisses Flores, ORCID 0000-0002-6034-7765. https://github.com/ulissesflores/repo2llm
"""

from __future__ import annotations

import ast
import importlib.util
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "src" / "contextizer.py"
DEMO = ROOT / "examples" / "demo-project"
OUT = ROOT / "data" / "demo-measurements.json"
FILE_HEADER = re.compile(r"^FILE: (.+)$", re.MULTILINE)


def run_tool(target: Path, stdout=subprocess.PIPE, env_extra: dict | None = None) -> bytes:
    """Run the tool on ``target`` and return what it wrote to standard output.

    Parameters
    ----------
    target : pathlib.Path
        Directory to scan.
    stdout : int or file object, optional
        Where standard output goes; the default captures it.
    env_extra : dict, optional
        Extra environment variables for the child process.

    Returns
    -------
    bytes
        The captured output (empty when ``stdout`` is a file).
    """
    env = {**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONUTF8": "1", **(env_extra or {})}
    done = subprocess.run(
        [sys.executable, "-I", str(TOOL), str(target)],
        stdout=stdout,
        stderr=subprocess.PIPE,
        check=True,
        env=env,
    )
    return done.stdout or b""


def _listing(root: Path) -> list[Path]:
    """Return every file under ``root`` (hidden ones included), sorted."""
    return sorted(p for p in root.rglob("*") if p.is_file())


def _demo() -> dict:
    """Measure the demo project: what is on disk, what reaches the output, what is truncated."""
    raw = run_tool(DEMO)
    text = raw.decode("utf-8")
    included = FILE_HEADER.findall(text)
    on_disk = _listing(DEMO)
    blocks = re.findall(
        r"\[NOTE: File truncated to first (\d+) lines\]\n\n(.*?)\n\.\.\. \[REMAINING", text, re.S
    )
    if len(blocks) != 1:
        raise RuntimeError("the demo project must hold exactly one truncated file")
    truncated = [rel for rel in included if rel.endswith(".csv")]
    return {
        "files_on_disk": len(on_disk),
        "files_in_output": len(included),
        "files_skipped": len(on_disk) - len(included),
        "bytes_on_disk": sum(p.stat().st_size for p in on_disk),
        "bytes_of_included_files": sum((DEMO / rel).stat().st_size for rel in included),
        "output_bytes": len(raw),
        "output_lines": text.count("\n"),
        "truncated_file": truncated[0],
        "truncated_lines_on_disk": len(
            (DEMO / truncated[0]).read_text(encoding="utf-8").splitlines()
        ),
        "truncated_lines_kept": len(blocks[0][1].splitlines()),
        "truncation_note_lines": int(blocks[0][0]),
    }


def _imports() -> dict:
    """List the modules the tool imports and count those outside the standard library."""
    tree = ast.parse(TOOL.read_text(encoding="utf-8"))
    names: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names.update(a.name.split(".")[0] for a in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module and node.level == 0:
            names.add(node.module.split(".")[0])
    return {
        "imports": sorted(names),
        "third_party": sorted(n for n in names if n not in sys.stdlib_module_names),
    }


def _defaults() -> dict:
    """Count the default rules declared by the module."""
    spec = importlib.util.spec_from_file_location("contextizer", TOOL)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return {
        "ignored_directory_names": len(mod.DEFAULT_IGNORE_DIRS),
        "ignored_file_names": len(mod.DEFAULT_IGNORE_FILES),
        "ignored_extensions": len(mod.DEFAULT_IGNORE_EXT),
        "truncated_extensions": len(mod.TRUNCATE_EXT),
        "truncate_lines": mod.MAX_TRUNCATE_LINES,
    }


def _tests() -> int:
    """Count the test functions and methods under ``tests/``."""
    total = 0
    for path in sorted((ROOT / "tests").glob("*.py")):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        total += sum(
            isinstance(n, ast.FunctionDef) and n.name.startswith("test_") for n in ast.walk(tree)
        )
    return total


def _ignore_rules() -> dict:
    """Probe, in a temporary project, what the rules do and do not do.

    Returns
    -------
    dict
        Booleans: the default rules and ``.llmignore`` extension rules, the limits of the
        syntax (name wildcard, uppercase and two-dot extensions), the printing of ``.llmignore``
        itself, a symbolic link to a file outside the folder, and the truncation notice of a
        file that has fewer lines than the limit.
    """
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp) / "probe"
        base.mkdir()
        (Path(tmp) / "outside.txt").write_text("outside-marker\n", encoding="utf-8")
        for name in ("notes.txt", "server.pem", "secret-1.txt", "a.KEY", "b.tar.zz"):
            (base / name).write_text(f"{name}\n", encoding="utf-8")
        (base / "tiny.csv").write_text("one,line\n", encoding="utf-8")
        os.symlink(Path(tmp) / "outside.txt", base / "alias.txt")
        by_default = run_tool(base).decode("utf-8")
        (base / ".llmignore").write_text("*.pem\nsecret-*.txt\n*.KEY\n*.tar.zz\n", encoding="utf-8")
        with_rules = run_tool(base).decode("utf-8")
    tiny = with_rules.split("FILE: tiny.csv")[1].split("FILE: ")[0]
    return {
        "pem_file_is_printed_by_default": "FILE: server.pem" in by_default,
        "extension_rule_skips_pem": "FILE: server.pem" not in with_rules,
        "glob_in_name_rule_does_not_match": "FILE: secret-1.txt" in with_rules,
        "uppercase_extension_rule_does_not_match": "FILE: a.KEY" in with_rules,
        "two_dot_extension_rule_does_not_match": "FILE: b.tar.zz" in with_rules,
        "llmignore_file_itself_is_printed": "FILE: .llmignore" in with_rules,
        "symlink_to_outside_file_is_followed": "outside-marker" in by_default,
        "short_file_gets_truncation_notice": "[NOTE: File truncated" in tiny
        and "[REMAINING CONTENT HIDDEN]" in tiny,
    }


def measure() -> dict:
    """Return every measured fact the README art and the README files use.

    Returns
    -------
    dict
        Keys ``demo``, ``dependencies``, ``defaults``, ``tests`` and ``ignore_rules``.
    """
    return {
        "demo": _demo(),
        "dependencies": _imports(),
        "defaults": _defaults(),
        "tests": _tests(),
        "ignore_rules": _ignore_rules(),
    }


def main() -> None:
    """Write ``data/demo-measurements.json``."""
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(measure(), indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(OUT)


if __name__ == "__main__":
    main()
