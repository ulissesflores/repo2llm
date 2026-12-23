# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Freeze the two measurements that depend on the machine: Python versions and self-inclusion.

Purpose
-------
Two facts of the README cannot be recomputed on any machine: which Python versions run the
tool, and what happens when the output is redirected into the scanned folder (it depends on
how the operating system sizes the buffer of standard output). This script measures both on
the machine it runs on, with every interpreter it finds, and writes the result as a dated
record. The tests read the record; they do not re-run it. Run it again on another system and
compare.

Inputs
------
The tool ``src/contextizer.py``, the folder ``examples/demo-project`` and the interpreters
that ``uv python find`` locates for 3.8 up to 3.15.

Outputs
-------
A JSON record with, for each interpreter that ``uv`` finds, whether the tool runs, the first line
of the error otherwise, the SHA-256 of the output on the demo project and the self-inclusion
probe; interpreters that are not installed are listed apart. Written to
``data/frozen-measurements.json`` only with ``--write``.

How to run
----------
``python3 scripts/freeze_measurements.py`` from the repository root (needs ``uv``) prints the
record for this machine; ``--write`` replaces ``data/frozen-measurements.json`` with it.

Status
------
A dated measurement, not a guarantee for other systems.

Author
------
Carlos Ulisses Flores, ORCID 0000-0002-6034-7765. https://github.com/ulissesflores/repo2llm
"""

from __future__ import annotations

import datetime
import hashlib
import json
import os
import platform
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "src" / "contextizer.py"
DEMO = ROOT / "examples" / "demo-project"
OUT = ROOT / "data" / "frozen-measurements.json"
VERSIONS = ["3.8", "3.9", "3.10", "3.11", "3.12", "3.13", "3.14", "3.15"]
OWN = "zz-out.txt"


def interpreter(version: str) -> str | None:
    """Return the path of the Python ``version`` that ``uv`` finds, or None.

    Parameters
    ----------
    version : str
        Minor version such as ``"3.10"``.

    Returns
    -------
    str or None
        Absolute path of the interpreter.
    """
    done = subprocess.run(
        ["uv", "python", "find", version], capture_output=True, text=True, check=False
    )
    return done.stdout.strip().splitlines()[0] if done.returncode == 0 and done.stdout else None


def run(py: str, target: Path, stdout, unbuffered: bool = False) -> subprocess.CompletedProcess:
    """Run the tool with interpreter ``py`` on ``target``.

    Parameters
    ----------
    py : str
        Interpreter path.
    target : pathlib.Path
        Directory to scan.
    stdout : int or file object
        Where standard output goes.
    unbuffered : bool, optional
        Start the child with ``-u`` (unbuffered standard streams); ``-I`` is always on.

    Returns
    -------
    subprocess.CompletedProcess
        The finished process (not checked).
    """
    env = {k: v for k, v in os.environ.items() if not k.startswith("PYTHON")}
    env.update({"PYTHONIOENCODING": "utf-8", "PYTHONUTF8": "1"})
    flags = ["-I", "-u"] if unbuffered else ["-I"]
    return subprocess.run(
        [py, *flags, str(TOOL), str(target)],
        stdout=stdout,
        stderr=subprocess.PIPE,
        env=env,
        check=False,
    )


def probe(py: str) -> dict:
    """Redirect the output into the scanned folder and record what happens.

    Parameters
    ----------
    py : str
        Interpreter path.

    Returns
    -------
    dict
        Booleans for the plain redirect, the unbuffered redirect, a pipe, the ``.llmignore``
        workaround and the redirect to a file outside the scanned folder.
    """
    marker = "FILE: f1.txt"
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp) / "proj"
        base.mkdir()
        for i in range(1, 7):
            (base / f"f{i}.txt").write_text("x" * 8000 + "\n", encoding="utf-8")
        own = base / OWN

        def redirected(unbuffered: bool, path: Path = own) -> tuple[int, str]:
            with path.open("wb") as fh:
                done = run(py, base, fh, unbuffered)
            if done.returncode != 0 or "PROJECT FILE CONTENTS:" not in path.read_text(
                encoding="utf-8"
            ):
                raise RuntimeError(f"the probe run failed: {done.stderr.decode('utf-8')}")
            return path.stat().st_size, path.read_text(encoding="utf-8")

        sizes, text = [], ""
        for _ in range(3):
            size, text = redirected(False)
            sizes.append(size)
        head = text.split("PROJECT FILE CONTENTS:")[0]
        _, raw = redirected(True)
        result = {
            "listed_in_tree": f"── {OWN}" in head,
            "has_own_file_block": f"FILE: {OWN}" in text,
            "size_stable_over_three_runs": len(set(sizes)) == 1,
            "default_run_embeds_own_output": text.count(marker) > 1,
            "unbuffered_run_embeds_own_output": raw.count(marker) > 1,
        }
        # Through a pipe (``| tee file``) the tool cannot know which file receives the output.
        piped = run(py, base, subprocess.PIPE).stdout.decode("utf-8")
        result["piped_output_file_is_printed"] = f"FILE: {OWN}" in piped
        (base / ".llmignore").write_text(f"{OWN}\n", encoding="utf-8")
        size, text = redirected(False)
        _, raw = redirected(True)
        result["llmignore_workaround_excludes_it"] = (
            f"FILE: {OWN}" not in text and f"── {OWN}" not in text and raw.count(marker) == 1
        )
        (base / ".llmignore").unlink()
        own.unlink()
        outside = Path(tmp) / "out.txt"
        _, raw = redirected(True, outside)
        result["output_outside_the_folder_has_one_copy"] = raw.count(marker) == 1
    return result


def main() -> None:
    """Measure every interpreter found; print the record, or write it with ``--write``."""
    runs, missing = [], []
    for version in VERSIONS:
        py = interpreter(version)
        if not py:
            missing.append(version)
            continue
        done = run(py, DEMO, subprocess.PIPE)
        full = subprocess.run(
            [py, "-c", "import platform;print(platform.python_version())"],
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
        entry = {
            "python": version,
            "full_version": full,
            "runs": done.returncode == 0,
        }
        if done.returncode == 0:
            entry["output_sha256"] = hashlib.sha256(done.stdout).hexdigest()
            entry["self_inclusion"] = probe(py)
        else:
            entry["error_line"] = done.stderr.decode("utf-8").strip().splitlines()[-1]
        runs.append(entry)
    record = {
        "measured_on": datetime.date.today().isoformat(),
        "system": platform.system(),
        "machine": platform.machine(),
        "interpreters": runs,
        "not_installed": missing,
    }
    text = json.dumps(record, indent=2, sort_keys=True) + "\n"
    if "--write" in sys.argv[1:]:
        OUT.write_text(text, encoding="utf-8")
        print(OUT)
    else:
        print(text, end="")


if __name__ == "__main__":
    main()
