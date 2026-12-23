<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# 4. README art and five-language README drawn from measured data

- Status: accepted
- Date: 2026-12-22

## Context

The README of this tool made claims that nothing in the repository measured: a Python floor (3.8) that the code does not meet,
a comparison with other tools, and an output-safety behaviour (ADR 0002) that the tests did not exercise. It also had no
art, no recording and no translations. A tool has no study behind it, so the numbers it can show are facts measured on the
code: what it prints on a known folder, which Python versions run it, how it behaves when its output is redirected.

## Decision

1. `examples/demo-project` is the folder behind the file-count, truncation and output-size numbers. `scripts/measure_demo.py`
   runs the tool on it, probes the ignore rules in a temporary folder, and writes `data/demo-measurements.json`; the tests
   re-run the script and compare.
2. Facts that depend on the machine (the Python versions that run the tool, the redirect probe) are measured once by
   `scripts/freeze_measurements.py` and kept as a dated record, `data/frozen-measurements.json`. The tests read it and do not
   re-run it: stdout buffering differs between systems and between Python versions, so a re-run would make the suite flaky.
3. `assets/brand/make_brand.py` draws the banner, the four finding cards and the chart in five languages and two themes, reading
   only the two data files and the text of its spec; the numbers in the pictures are not typed by hand.
4. `tests/test_brand_numbers.py` locks the data files, every SVG byte for byte (the PNG lockups are only checked to exist), the headline numbers in each of
   the five README files, the first lines of the tool's output shown in the README, the size and fate of each demo file, the
   citation fields, and the structural parity of the five files; it does not check prose. It lives in `tests/` because this repository has no sealed file set, and the CI already runs `tests/`.
5. The README states what was measured, including that the output exclusion described in ADR 0002 does not happen on macOS.
   It does not repeat the comparison with other tools (not measured here) or the speed claim.
6. The terminal recording in `assets/demo/` is made last, from the demo folder, with a plain prompt.

## Alternatives considered

- Keeping the comparison table: rejected, the other tools' features are not something this repository can test, and they change.
- Re-running the redirect probe in the test suite: rejected, see decision 2.
- Changing `src/contextizer.py` so that the exclusion works: out of scope of a documentation change; it is reported separately.

## Consequences

- The tests check the numbers and structure above, not every sentence: a claim written in prose can still drift.
- A change to the tool that alters the demo output, the defaults or the tests fails the suite until the two data files, the art
  and the README files are regenerated.
- `python3 -m pytest -q` runs the 25 tests; `unittest discover` collects only the 20 of the new file.
- The frozen record is a dated measurement of one system (macOS, arm64); it says nothing about Linux or Windows until the script
  is run there.
- The README no longer says that ADR 0002 is in effect; the ADR still describes the intended behaviour.

## Update (2026-12-23)

The tool now excludes the redirected file; see the update of ADR 0002. The suite has 30 tests.
