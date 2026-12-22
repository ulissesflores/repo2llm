# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""The README art and the five README files carry the measured numbers, and only those.

Purpose
-------
Locks four things: (1) ``data/demo-measurements.json`` is what ``scripts/measure_demo.py``
measures today and ``assets/brand/facts.json`` is what ``assets/brand/make_brand.py`` reads from
the data files; (2) every picture is byte for byte what the generator draws; (3) each of the five
README files prints the headline numbers formatted for its language, the real first lines of the
tool's output and the size of each file of the demo folder; (4) the five files are structurally
equal (same numbers, link targets, sections, tables and pictures), so a translation cannot drift
from the English text.

Inputs
------
The data files under ``data/``, the demo folder, the five README files and the pictures.

Outputs
-------
Pass or fail.

How to run
----------
``python3 -m pytest -q`` from the repository root. (``python3 -m unittest discover -s tests`` collects
only the 20 checks of this file; the five tests of ``test_contextizer.py`` need pytest.)

Status
------
Presentation checks; the behaviour of the tool is locked by ``tests/test_contextizer.py``.

Author
------
Carlos Ulisses Flores, ORCID 0000-0002-6034-7765. https://github.com/ulissesflores/repo2llm
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import re
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BRAND = ROOT / "assets" / "brand"
DATA = ROOT / "data"
LANGS = {
    "en": "README.md",
    "pt-BR": "README.pt-BR.md",
    "es": "README.es.md",
    "it": "README.it.md",
    "he": "README.he.md",
}


def _load(name: str, path: Path):
    """Import a script by path, without putting its folder on ``sys.path``."""
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


mb = _load("make_brand", BRAND / "make_brand.py")
md = _load("measure_demo", ROOT / "scripts" / "measure_demo.py")

NUM = re.compile(r"(?:(?<!\w)[−+-])?\d+(?:[.,]\d+)*")
TARGET = re.compile(r'(?:src|srcset|href)="([^"]+)"|\]\(([^)\s]+)\)')
EXPECTED_BLOCK = re.compile(r"```text\n(PROJECT STRUCTURE:\n.*?)\n```", re.S)
FILE_ROW = re.compile(r"^\| `([^`]+)` \| \u200e?([\d.,]+) \| (\u2713|\u2717)", re.M)


def _read(name: str) -> str:
    """Read a README file."""
    return (ROOT / name).read_text(encoding="utf-8")


def _normalise(token: str) -> str:
    """One form for a number: no thousands separator, dot decimal, hyphen as the sign."""
    t = token.replace("−", "-")
    if re.fullmatch(r"[-+]?\d{1,3}(?:[.,]\d{3})+", t):
        return re.sub(r"[.,]", "", t)
    return t.replace(",", ".")


def _profile(text: str) -> tuple[Counter, Counter, Counter]:
    """Numbers, link targets and structure of a README, comparable across languages."""
    text = text.replace("\u200e", "").replace("\u200f", "")
    no_link = TARGET.sub(" ", text)
    no_link = re.sub(r"https?://\S+", " ", no_link)
    no_link = re.sub(r"`[^`]*`", " ", no_link)
    numbers = Counter(_normalise(t) for t in NUM.findall(no_link))
    targets = Counter(
        a or b
        for a, b in TARGET.findall(text)
        if not re.fullmatch(r"README(\.[\w-]+)?\.md", a or b)
        and "img.shields.io" not in (a or b)
        and not re.search(r"assets/brand/(banner|cards|chart)-", a or b)
        and not re.search(r"docs/community/|^(CONTRIBUTING|CODE_OF_CONDUCT)\.md$|^#", a or b)
    )
    lines = text.split("\n")
    structure = Counter(
        {
            "sections": sum(ln.startswith("## ") for ln in lines),
            "table rows": sum(ln.startswith("|") for ln in lines),
            "pictures": text.count("<picture>"),
            "code blocks": text.count("```") // 2,
            "callouts": sum(ln.startswith("> [!") for ln in lines),
        }
    )
    return numbers, targets, structure


def _frozen() -> dict:
    """Read the dated record of Python versions and self-inclusion probes."""
    return json.loads((DATA / "frozen-measurements.json").read_text(encoding="utf-8"))


class TestMeasurements(unittest.TestCase):
    """The data files are what the scripts measure, and the headline facts are what the code says."""

    def test_demo_measurements_are_what_the_script_measures_today(self) -> None:
        committed = json.loads((DATA / "demo-measurements.json").read_text(encoding="utf-8"))
        self.assertEqual(committed, json.loads(json.dumps(md.measure())))

    def test_facts_json_is_what_the_generator_reads_today(self) -> None:
        committed = json.loads((BRAND / "facts.json").read_text(encoding="utf-8"))
        self.assertEqual(committed, json.loads(json.dumps(mb.measure())))

    def test_headline_facts_against_the_code_and_the_folder(self) -> None:
        f = mb.measure()
        on_disk = [p for p in (ROOT / "examples" / "demo-project").rglob("*") if p.is_file()]
        output = md.run_tool(md.DEMO).decode("utf-8")
        self.assertEqual(f["files_on_disk"], len(on_disk))
        self.assertEqual(f["files_in_output"], len(re.findall(r"^FILE: ", output, re.M)))
        self.assertEqual(f["files_skipped"], f["files_on_disk"] - f["files_in_output"])
        self.assertEqual(f["bytes_on_disk"], sum(p.stat().st_size for p in on_disk))
        self.assertEqual(f["output_bytes"], len(output.encode("utf-8")))
        self.assertEqual(f["output_lines"], output.count("\n"))
        self.assertEqual((f["lines_kept"], f["lines_on_disk"]), (10, 30))
        self.assertEqual(f["third_party"], 0)
        self.assertEqual(md._imports()["imports"], ["argparse", "os", "pathlib", "sys"])

    def test_python_floor_agrees_with_the_project_files(self) -> None:
        f = mb.measure()
        self.assertEqual(f["min_python"], "3.10")
        self.assertEqual(f["failing_python"], ["3.8", "3.9"])
        pyproject = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
        self.assertIn('target-version = "py310"', pyproject)
        ci = (ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
        self.assertIn('python-version: ["3.10", "3.12"]', ci)

    def test_output_is_identical_on_every_interpreter_that_runs_the_tool(self) -> None:
        live = hashlib.sha256(md.run_tool(md.DEMO)).hexdigest()
        record = _frozen()
        self.assertEqual(
            [i["python"] for i in record["interpreters"]],
            ["3.8", "3.9", "3.10", "3.11", "3.12", "3.13", "3.14", "3.15"],
        )
        self.assertEqual(record["not_installed"], [])
        runs = [i for i in record["interpreters"] if i["runs"]]
        self.assertEqual(
            [i["python"] for i in runs], ["3.10", "3.11", "3.12", "3.13", "3.14", "3.15"]
        )
        self.assertEqual({i["output_sha256"] for i in runs}, {live})

    def test_self_inclusion_probe_supports_the_readme_wording(self) -> None:
        runs = [i for i in _frozen()["interpreters"] if i["runs"]]
        self.assertEqual(len(runs), 6)
        for run in runs:
            probe = run["self_inclusion"]
            self.assertTrue(probe["listed_in_tree"] and probe["has_own_file_block"])
            self.assertTrue(probe["size_stable_over_three_runs"])
            self.assertTrue(probe["unbuffered_run_embeds_own_output"])
            self.assertTrue(probe["llmignore_workaround_excludes_it"])
            self.assertTrue(probe["output_outside_the_folder_has_one_copy"])
        embeds = [r["python"] for r in runs if r["self_inclusion"]["default_run_embeds_own_output"]]
        self.assertEqual(embeds, [r["python"] for r in runs][: len(embeds)])
        f = mb.measure()
        self.assertEqual(f["self_inclusion_default_embeds"], [embeds[0], embeds[-1]])
        self.assertEqual(f["self_inclusion_unbuffered_only"], ["3.14", "3.15"])

    def test_rule_probes(self) -> None:
        probes = json.loads((DATA / "demo-measurements.json").read_text(encoding="utf-8"))[
            "ignore_rules"
        ]
        self.assertEqual(
            probes,
            {
                "extension_rule_skips_pem": True,
                "glob_in_name_rule_does_not_match": True,
                "llmignore_file_itself_is_printed": True,
                "pem_file_is_printed_by_default": True,
                "short_file_gets_truncation_notice": True,
                "symlink_to_outside_file_is_followed": True,
                "two_dot_extension_rule_does_not_match": True,
                "uppercase_extension_rule_does_not_match": True,
            },
        )

    def test_test_count_matches_the_tests_on_disk(self) -> None:
        self.assertEqual(mb.measure()["tests"], md._tests())

    def test_zenodo_record_file_agrees_with_the_citation_metadata(self) -> None:
        record = json.loads((DATA / "zenodo-records-2026-12-22.json").read_text(encoding="utf-8"))
        cff = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
        cited = re.search(r"^doi: (\S+)", cff, re.M).group(1)
        self.assertEqual(cited, record["concept_doi"])
        self.assertEqual(sum(r["is_latest"] for r in record["records"]), 1)


class TestPictures(unittest.TestCase):
    """The pictures are generated from the data, never typed."""

    def test_every_picture_exists_in_five_languages_and_two_themes(self) -> None:
        for lang in LANGS:
            for theme in ("light", "dark"):
                for kind in ("banner", "cards", "chart"):
                    path = BRAND / f"{kind}-{lang}-{theme}.svg"
                    self.assertTrue(path.is_file(), path.name)
                    self.assertIn("<title>", path.read_text(encoding="utf-8"))
        for name in ("lab-lockup-light.png", "lab-lockup-dark.png"):
            self.assertTrue((BRAND / name).is_file(), name)

    def test_pictures_are_what_the_generator_would_write(self) -> None:
        f = mb.measure()
        draw = {"banner": mb.banner, "cards": mb.cards, "chart": mb.chart}
        for lang in LANGS:
            for theme in ("light", "dark"):
                for kind, fn in draw.items():
                    self.assertEqual(
                        (BRAND / f"{kind}-{lang}-{theme}.svg").read_bytes(),
                        fn(mb.SPEC, lang, theme, f).encode("utf-8"),
                        f"{kind} {lang} {theme}",
                    )


class TestReadmes(unittest.TestCase):
    """The five README files print the same measured numbers."""

    def test_headline_numbers_in_every_language(self) -> None:
        f = mb.measure()
        for lang, name in LANGS.items():
            text = _read(name)
            for key in ("bytes_on_disk", "bytes_of_included_files", "output_bytes", "output_lines"):
                self.assertIn(mb.fmt(f[key], lang, 0), text, f"{name} lacks {key}")
            for token in (
                f"python-{f['min_python']}%2B",
                f"-{f['tests']}_passing-",
                f["measured_on"],
                f["self_inclusion_default_embeds"][1],
                f["self_inclusion_unbuffered_only"][0],
            ):
                self.assertIn(token, text, f"{name} lacks {token}")

    def test_old_python_claim_does_not_return(self) -> None:
        for name in LANGS.values():
            text = _read(name)
            self.assertNotIn("python-3.8", text)
            self.assertNotIn("3.8%2B", text)
            self.assertNotIn("status-stable", text)

    def test_expected_output_is_the_real_first_lines(self) -> None:
        real = md.run_tool(md.DEMO).decode("utf-8").splitlines()
        for name in LANGS.values():
            block = EXPECTED_BLOCK.search(_read(name))
            self.assertIsNotNone(block, name)
            shown = block.group(1).splitlines()
            self.assertEqual(shown, real[: len(shown)], name)
            lang = next(k for k, v in LANGS.items() if v == name)
            self.assertIn(mb.fmt(len(shown), lang, 0), _read(name), name)
            self.assertLess(len(shown), len(real), name)

    def test_every_file_of_the_demo_folder_is_listed_with_its_size_and_fate(self) -> None:
        demo = md.DEMO
        sizes = {
            p.relative_to(demo).as_posix(): p.stat().st_size for p in demo.rglob("*") if p.is_file()
        }
        output = md.run_tool(demo).decode("utf-8")
        included = set(re.findall(r"^FILE: (.+)$", output, re.M))
        for name in LANGS.values():
            rows = list(FILE_ROW.finditer(_read(name)))
            self.assertEqual({m.group(1): int(_normalise(m.group(2))) for m in rows}, sizes, name)
            self.assertEqual({m.group(1) for m in rows if m.group(3) == "\u2713"}, included, name)

    def test_doi_in_every_readme_is_the_one_of_the_citation_file(self) -> None:
        cff = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
        cited = re.search(r"^doi: (\S+)", cff, re.M).group(1)
        record = json.loads((DATA / "zenodo-records-2026-12-22.json").read_text(encoding="utf-8"))
        latest = next(r["doi"] for r in record["records"] if r["is_latest"])
        for name in LANGS.values():
            text = _read(name)
            for doi in (cited, record["concept_doi"], latest):
                self.assertIn(doi, text, f"{name} lacks {doi}")

    def test_versions_in_the_citation_text_come_from_the_files(self) -> None:
        cff = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
        version = re.search(r"^version: (\S+)", cff, re.M).group(1)
        record = json.loads((DATA / "zenodo-records-2026-12-22.json").read_text(encoding="utf-8"))
        cited = re.search(r"^doi: (\S+)", cff, re.M).group(1)
        self.assertEqual(cited, record["concept_doi"])
        archived = version  # the concept DOI names the project; the version is the repository's
        title = re.search(r'^title: "([^"]+)"', cff, re.M).group(1)
        for name in LANGS.values():
            text = _read(name)
            self.assertIn(f"version      = {{{archived}}}", text, name)
            self.assertIn(f"title        = {{{title}}}", text, name)
            self.assertIn(version, text, name)

    def test_language_selector_marks_the_current_language(self) -> None:
        for lang, name in LANGS.items():
            head = _read(name).split("</div>")[0]
            for other, target in LANGS.items():
                if other == lang:
                    self.assertNotIn(f"]({target})", head, name)
                else:
                    self.assertIn(f"]({target})", head, name)

    def test_parity_with_the_english_readme(self) -> None:
        n_en, t_en, s_en = _profile(_read(LANGS["en"]))
        for lang, name in LANGS.items():
            if lang == "en":
                continue
            n, t, s = _profile(_read(name))
            self.assertEqual(dict(n_en - n), {}, f"{name}: numbers missing")
            self.assertEqual(dict(n - n_en), {}, f"{name}: numbers added")
            self.assertEqual(dict(t_en - t), {}, f"{name}: link targets missing")
            self.assertEqual(dict(t - t_en), {}, f"{name}: link targets added")
            self.assertEqual(dict(s_en), dict(s), f"{name}: structure differs")

    def test_every_local_file_a_readme_names_exists(self) -> None:
        for name in LANGS.values():
            for a, b in TARGET.findall(_read(name)):
                target = (a or b).split("#")[0]
                if not target or re.match(r"[a-z]+:", target):
                    continue
                self.assertTrue((ROOT / target).exists(), f"{name} names {target}")


if __name__ == "__main__":
    unittest.main()
