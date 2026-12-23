# SPDX-License-Identifier: Apache-2.0
# SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Behaviour tests of the repo2llm command line: tree, contents, ignore rules, truncation, output safety.

Purpose: lock the documented behaviour of ``src/contextizer.py`` (see ``docs/adr/``).
Inputs: small projects built in a temporary directory.
Outputs: pass or fail.
How to run: ``python -m pytest -q`` from the repository root.
Author: Carlos Ulisses Flores (ORCID 0000-0002-6034-7765), https://github.com/ulissesflores/repo2llm
"""

import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "src" / "contextizer.py"


def run(root, stdout=subprocess.PIPE):
    """Run the tool on ``root`` and return the completed process."""
    return subprocess.run(
        [sys.executable, str(SCRIPT), str(root)],
        stdout=stdout,
        stderr=subprocess.PIPE,
        text=True,
        check=False,
    )


def make(tmp_path):
    """Build a small project with source, a binary, an ignored directory and a log."""
    (tmp_path / "a.py").write_text("print('hello from a')\n", encoding="utf-8")
    (tmp_path / "sub").mkdir()
    (tmp_path / "sub" / "b.txt").write_text("text of b\n", encoding="utf-8")
    (tmp_path / "node_modules").mkdir()
    (tmp_path / "node_modules" / "skip.js").write_text("SKIPPED_MODULE\n", encoding="utf-8")
    (tmp_path / "image.png").write_bytes(b"\x89PNG\r\n")
    (tmp_path / "app.log").write_text(
        "\n".join(f"log line {i}" for i in range(1, 51)) + "\n", encoding="utf-8"
    )
    return tmp_path


def test_prints_tree_and_file_contents(tmp_path):
    """The output has the structure section, the contents section and the text of the files."""
    out = run(make(tmp_path)).stdout
    assert "PROJECT STRUCTURE:" in out and "PROJECT FILE CONTENTS:" in out
    assert "a.py" in out and "b.txt" in out
    assert "hello from a" in out and "text of b" in out


def test_default_ignores_are_applied(tmp_path):
    """Ignored directories and binary extensions never reach the output."""
    out = run(make(tmp_path)).stdout
    assert "SKIPPED_MODULE" not in out
    assert "image.png" not in out


def test_log_like_files_are_truncated(tmp_path):
    """A log keeps only its first lines."""
    out = run(make(tmp_path)).stdout
    assert "log line 1" in out
    assert "log line 50" not in out


def test_redirected_output_file_is_not_included_in_itself(tmp_path):
    """Writing the output inside the scanned root twice does not make the file grow by including itself."""
    make(tmp_path)
    target = tmp_path / "context.txt"
    sizes = []
    for _ in range(2):
        with target.open("w", encoding="utf-8") as fh:
            assert run(tmp_path, stdout=fh).returncode == 0
        sizes.append(target.stat().st_size)
    assert sizes[0] == sizes[1]
    # ADR 0002: the redirected file is excluded from tree and contents, not only kept from growing.
    assert "context.txt" not in target.read_text(encoding="utf-8")
    assert "PROJECT STRUCTURE:" not in "".join(
        line for line in target.read_text(encoding="utf-8").split("PROJECT FILE CONTENTS:")[1:]
    )


def test_missing_directory_exits_with_error(tmp_path):
    """A path that does not exist ends with exit code 1 and a message."""
    r = run(tmp_path / "does-not-exist")
    assert r.returncode == 1
    assert "does not exist" in r.stderr


def test_hidden_files_and_folders_are_skipped(tmp_path):
    """A name that starts with a dot is skipped, as a file or as a folder."""
    (tmp_path / ".github").mkdir()
    (tmp_path / ".github" / "inside.txt").write_text("IN_HIDDEN_FOLDER\n", encoding="utf-8")
    (tmp_path / ".env").write_text("HIDDEN_FILE\n", encoding="utf-8")
    out = run(make(tmp_path)).stdout
    assert "hello from a" in out
    for text in (".github", "IN_HIDDEN_FOLDER", ".env", "HIDDEN_FILE"):
        assert text not in out


def test_default_file_names_are_skipped(tmp_path):
    """Each default file name is skipped by its name, not by its extension."""
    names = ("Thumbs.db", "package-lock.json", "yarn.lock", "pnpm-lock.yaml", "poetry.lock")
    for name in (*names, "Gemfile.lock", "other.lock"):
        (tmp_path / name).write_text(f"TEXT_OF {name}\n", encoding="utf-8")
    out = run(tmp_path).stdout
    assert "TEXT_OF other.lock" in out
    for name in (*names, "Gemfile.lock"):
        assert name not in out


def test_llmignore_folder_extension_and_name_rules(tmp_path):
    """Each of the three rule forms removes its target, at any depth, and nothing else."""
    make(tmp_path)
    (tmp_path / "sub" / "private").mkdir()
    (tmp_path / "sub" / "private" / "p.txt").write_text("IN_FOLDER\n", encoding="utf-8")
    (tmp_path / "sub" / "k.pem").write_text("IN_PEM\n", encoding="utf-8")
    (tmp_path / "sub" / "context.txt").write_text("IN_NAMED\n", encoding="utf-8")
    texts = ("IN_FOLDER", "IN_PEM", "IN_NAMED")
    before = run(tmp_path).stdout
    assert all(text in before for text in texts)
    for rule, gone in zip(("private/", "*.pem", "context.txt"), texts, strict=True):
        (tmp_path / ".llmignore").write_text(rule + "\n", encoding="utf-8")
        out = run(tmp_path).stdout
        assert [text for text in texts if text not in out] == [gone]


def test_llmignore_does_not_match_a_path(tmp_path):
    """A rule with a folder in it matches nothing: the file is still printed."""
    make(tmp_path)
    (tmp_path / ".llmignore").write_text("sub/b.txt\n", encoding="utf-8")
    assert "text of b" in run(tmp_path).stdout


def test_linked_folder_is_listed_but_not_entered(tmp_path):
    """Looping links end, and the names inside a folder linked from outside do not appear."""
    root, outside = tmp_path / "root", tmp_path / "outside"
    root.mkdir()
    outside.mkdir()
    (outside / "far.txt").write_text("OUTSIDE\n", encoding="utf-8")
    (root / "away").symlink_to(outside, target_is_directory=True)
    for name in ("loop1", "loop2"):
        (root / name).symlink_to(root, target_is_directory=True)
    done = subprocess.run(
        [sys.executable, str(SCRIPT), str(root)], capture_output=True, text=True, timeout=20
    )
    assert done.returncode == 0
    assert done.stdout.count("loop1") == 1 and "away" in done.stdout
    assert "far.txt" not in done.stdout and "OUTSIDE" not in done.stdout
