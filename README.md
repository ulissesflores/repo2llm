<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-en-dark.svg">
  <img alt="repo2llm: A folder tree plus the contents of its files, as one text in a fixed order. 0 dependencies; demo folder: 9 files on disk, 5 in the output." src="assets/brand/banner-en-light.svg" width="100%">
</picture>

**One command turns a codebase into one text an LLM can read: the folder tree, then the contents of each file, with nothing but the Python standard library.**

**English** · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · [Italiano](README.it.md) · [עברית](README.he.md)

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.18343437-0f766e)](https://doi.org/10.5281/zenodo.18343437)
![code: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-0f766e)
![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-0f766e)
![dependencies: 0](https://img.shields.io/badge/dependencies-0-0f766e)
![tests: 25](https://img.shields.io/badge/tests-25_passing-0f766e)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18565/badge)](https://www.bestpractices.dev/projects/18565)

</div>

> [!IMPORTANT]
> **Finding.** On the demo folder [`examples/demo-project`](examples/demo-project), **9 files** on disk (5,551 bytes)
> become **5 files** in an output of 75 lines and 1,915 bytes; the other 4 are skipped by the default rules, and the data
> file keeps **10 of its 30 lines**. The tool imports **0** third-party packages and runs on **Python 3.10 to 3.15**
> with byte-identical output on all of them; Python 3.8 and 3.9 stop at import. Measured on 2026-12-22 by
> `scripts/measure_demo.py` and `scripts/freeze_measurements.py`.

> [!WARNING]
> **It is not a secret scanner, and a redirect into the scanned folder is not excluded.** A `.pem` file is printed by default, `.llmignore` itself is printed,
> and a symbolic link to a file outside the folder is followed: list private files in `.llmignore` and read the output before you paste it. If you write the output into the folder you scan
> (`... > context.txt`), the file appears in its own tree and in its own block, and it may also hold a copy of what had been written to it: in the probe of
> `scripts/freeze_measurements.py` it did on Python 3.10 to 3.13 and, on 3.14 and 3.15, only with `python3 -u` (macOS, 2026-12-22); the result depends on output buffering and file sizes.
> Write the output outside the folder, or put its file name in `.llmignore`.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-en-dark.svg">
  <img alt="0 third-party packages imported by the tool; its 4 imports are all standard library; 3.10+ oldest Python that runs the tool; Python 3.8 and 3.9 fail at import; 5/9 files of the demo folder that reach the output; hidden files, node_modules/, coverage/ and .svg are skipped; 10/30 lines of data/events.csv that reach the output; .csv, .log, .tsv, .jsonl and .sql files keep at most 10 lines" src="assets/brand/cards-en-light.svg" width="100%">
</picture>

**Article:** none. `repo2llm` is software, not the companion of a study; the citable record is the Zenodo DOI under [Citation](#citation).

`repo2llm` scans a project directory, prints a directory tree drawn with box characters, and then prints the contents of each file, all as one text for the clipboard or a chat with a language model.

## What this contributes

1. **One text, in a repeatable order.** The tree comes first, then each file under a `FILE: <relative path>` header. The tree lists directories before files and the contents list the files of a folder before its subfolders, each sorted by name: the order is repeatable, but it is not the same in both parts. The output for the demo folder is byte-identical on every Python from 3.10 to 3.15 that runs the tool.
2. **Defaults you can read.** 18 directory names, 7 file names and 26 extensions are skipped, and so are hidden files (except `.llmignore` and `.llmignore.example`, which are printed); files of 5 data and log types (`.csv`, `.log`, `.tsv`, `.jsonl`, `.sql`) keep at most their first 10 lines. A `.llmignore` file in the scanned folder adds rules.
3. **Numbers that rebuild.** `python3 scripts/measure_demo.py` regenerates `data/demo-measurements.json`, `python3 assets/brand/make_brand.py` redraws the art from it, and 25 tests check the pictures, the numbers, the expected output below and the structure of each translation, and fail when one of them drifts.

## See it work

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/demo-dark.gif">
  <img alt="Terminal recording: the first 24 lines of what python3 src/contextizer.py examples/demo-project prints, then the line and byte counts of the whole output from wc" src="assets/demo/demo-light.gif" width="760">
</picture>
</p>

## At a glance

| | |
|---|---|
| Runtime | one file, `src/contextizer.py`; standard library only (4 imports: `argparse`, `os`, `pathlib`, `sys`) |
| Python | 3.10 to 3.15 (8 interpreters tried, 3.8 to 3.15); 3.8 and 3.9 fail at import |
| Input | any local directory |
| Output | a directory tree, then each file under a `FILE:` header, on standard output |
| Default rules | 18 directory names, 7 file names, 26 extensions, hidden files (except `.llmignore` and its example) |
| Truncation | 5 file types keep at most 10 lines; the truncation notice prints even for a shorter file |
| Configuration | an optional `.llmignore` in the scanned folder |
| Tests | 25 (`python3 -m pytest -q`) |

## Quick start

```bash
git clone https://github.com/ulissesflores/repo2llm.git
cd repo2llm
python3 src/contextizer.py examples/demo-project
```

Expected output, the first 42 of 75 lines (the rest prints the three remaining included files):

```text
PROJECT STRUCTURE:
==================
Root: demo-project
├── data
│   └── events.csv
├── docs
│   └── notes.md
├── src
│   ├── greet.js
│   └── index.js
└── README.md


PROJECT FILE CONTENTS:

================================================================================
FILE: README.md
================================================================================

# demo-project

A tiny project that shows what repo2llm prints and what it leaves out.


================================================================================
FILE: data/events.csv
================================================================================

[NOTE: File truncated to first 10 lines]

id,event,value
1,page_view,37
2,page_view,74
3,page_view,10
4,page_view,47
5,page_view,84
6,page_view,20
7,page_view,57
8,page_view,94
9,page_view,30

... [REMAINING CONTENT HIDDEN] ...
```

To scan your own project, pass its path and write the output outside it; for the clipboard, pipe it (`| pbcopy` on macOS):

```bash
python3 src/contextizer.py /path/to/project > /tmp/context.txt
```

### `.llmignore`

Create a `.llmignore` file at the root of the project you scan. The syntax is deliberately minimal, and `.llmignore.example` is a template:

- `name/` ignores a directory by name, at any depth;
- `*.ext` ignores an extension, written in lowercase with one dot (`*.KEY` and `*.tar.zz` match nothing);
- `filename` ignores one exact file name, at any depth; there is no wildcard in a name (`secret-*.txt` matches only a file literally called that).

```txt
# directories, by name
dist/
# extensions
*.pem
*.key
# exact file names
context.txt
```

## Results

Every file of the demo folder, measured on 2026-12-22 (`tests/test_brand_numbers.py` checks each row against the folder):

| File | Bytes | In the output |
|---|---:|---|
| `.editorconfig` | 12 | ✗ skipped: hidden file |
| `README.md` | 87 | ✓ included |
| `coverage/summary.txt` | 1,891 | ✗ skipped: ignored folder name |
| `data/events.csv` | 468 | ✓ included, cut to 10 lines |
| `docs/diagram.svg` | 184 | ✗ skipped: ignored extension |
| `docs/notes.md` | 87 | ✓ included |
| `node_modules/left-pad/index.js` | 2,477 | ✗ skipped: ignored folder name |
| `src/greet.js` | 179 | ✓ included |
| `src/index.js` | 166 | ✓ included |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-en-dark.svg">
  <img alt="Demo folder: bytes on disk against bytes in the output: All files in the demo folder 5,551; Files that reach the output, before the cut 987; The output itself, tree and separators included 1,915" src="assets/brand/chart-en-light.svg" width="100%">
</picture>

The output (1,915 bytes) is smaller than the folder (5,551 bytes) because the four skipped files and the lines cut from the data file are left out, and larger than the files it prints before truncation (987 bytes) because it adds the tree and a header for each file. How this scales to a real repository was not measured here.

## What is and is not claimed

| Claimed (and tested) | Not claimed |
|---|---|
| The tool prints a tree and then each file, in a repeatable order; on the demo folder the output is byte-identical on Python 3.10 to 3.15 | Identical output on other operating systems or file systems (only macOS was measured), or the same order in the tree and in the contents |
| The tool imports 0 packages outside the standard library | That it is free of defects: the 25 tests check the examples they contain, and the existing redirect test does not detect the behaviour described below |
| It runs on Python 3.10 to 3.15 and fails at import on 3.8 and 3.9 (dated 2026-12-22, `data/frozen-measurements.json`) | Support for Python before 3.10 |
| Hidden files (except `.llmignore` and its example), listed directory names and extensions are skipped; the data file keeps 10 lines | Secret detection, token counting, `.gitignore` parsing, wildcards in `.llmignore` names, uppercase or two-dot extension rules, containment of symbolic links (a link to a file outside the folder is printed), a size limit for files outside the truncated types, or a truncation notice that is correct for a short file: a `.pem` file is printed unless you list it |
| With the output redirected into the scanned folder, the file is listed in its own tree and block; the `.llmignore` and outside-the-folder remedies were run and work | The exclusion that [ADR 0002](docs/adr/0002-output-safety-self-inclusion.md) describes: on macOS it does not happen, on any of the interpreters measured; whether the file also holds a copy of its own output depends on buffering and file sizes |
| Sizes of the demo folder and of its output | Speed, memory or output size on a real repository, or any comparison with other tools |

## Integrity

This repository has no hash chain and no signed manifest, and does not claim one. What you can check yourself:

```bash
python3 scripts/measure_demo.py      # rewrites data/demo-measurements.json
python3 assets/brand/make_brand.py   # redraws assets/brand/*.svg and facts.json
git status --short assets data       # prints nothing when the committed art and data are current
python3 -m pytest -q                 # 25 tests (pip install pytest)
```

- The Python versions and the redirect probe are a dated record, `data/frozen-measurements.json` (macOS, arm64, 2026-12-22). `python3 scripts/freeze_measurements.py` prints a record in the same format for your machine (it needs `uv` and the interpreters; `--write` replaces the committed file).
- The archived software record is the Zenodo DOI under [Citation](#citation).

## Layout

```text
src/contextizer.py               the tool: one file, standard library only
examples/demo-project/           the folder behind the file-count, truncation and output-size numbers
scripts/measure_demo.py          measures the tool on the demo folder -> data/demo-measurements.json
scripts/freeze_measurements.py   dated record of Python versions and of the redirect probe
data/                            measurement files and the list of Zenodo records
assets/brand/                    README art drawn by code (make_brand.py) and the laboratory mark
assets/demo/                     terminal recordings of the demo run
tests/                           behaviour of the tool and the README numbers
docs/adr/                        architecture decisions
docs/community/                  contributing and conduct texts in four more languages
.github/                         CI, CodeQL, Scorecard, Dependabot, issue and pull request templates
```

## Contributing, security, license

[CONTRIBUTING.md](CONTRIBUTING.md) · [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) · [SECURITY.md](SECURITY.md) (in English; report vulnerabilities privately) · code and README art under [Apache-2.0](LICENSE); see [`NOTICE`](NOTICE) for the laboratory mark, which is reserved.

## Author

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" width="300" alt="Codex Hash Research Laboratory">
</picture>

**Carlos Ulisses Flores**, Codex Hash Research Laboratory
[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational.svg)](http://lattes.cnpq.br/6905246706890561)

## Citation

```bibtex
@software{flores_2026_repo2llm,
  author       = {Flores, Carlos Ulisses},
  title        = {repo2llm},
  year         = {2026},
  version      = {0.1.8},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.18343437},
  url          = {https://doi.org/10.5281/zenodo.18343437}
}
```

The DOI above is the concept DOI of repo2llm: it always resolves to the latest Zenodo record. The Zenodo records themselves are both labelled `v0.1.1` and titled "LLM Contextizer", the earlier name of this project (`10.5281/zenodo.18343438` and the newer `10.5281/zenodo.18343563`, [list of records](data/zenodo-records-2026-12-22.json), read on 2026-12-22); no record carries the version of the repository, 0.1.8, which is the version named in [`CITATION.cff`](CITATION.cff) and [`codemeta.json`](codemeta.json).

## References

- Architecture decisions: [0001, zero dependencies](docs/adr/0001-zero-dependencies.md); [0002, output safety](docs/adr/0002-output-safety-self-inclusion.md); [0003, community files](docs/adr/0003-community-health-files-and-a-private-conduct-channel.md); [0004, README art and five languages](docs/adr/0004-readme-art-and-five-languages.md).
- Python documentation: [`os.walk`](https://docs.python.org/3/library/os.html#os.walk) and [`pathlib`](https://docs.python.org/3/library/pathlib.html), the function and the path module the tool uses to walk a folder.
