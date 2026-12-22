# Contributing

**English** · [Português (Brasil)](docs/community/CONTRIBUTING.pt-BR.md) · [Español](docs/community/CONTRIBUTING.es.md) · [Italiano](docs/community/CONTRIBUTING.it.md) · [עברית](docs/community/CONTRIBUTING.he.md)

Thank you for looking. This is a small command-line tool (`src/contextizer.py`) that prints a directory tree and the contents of a
codebase as one block of text for a language model. It has no dependencies outside the Python standard library.

## Setup

```bash
python3 src/contextizer.py --help
```

## Welcome

A bug report with the command you ran, what you expected and what happened; a file type or an ignore pattern the tool handles
wrongly; a documentation error. A new feature: open an issue first, so that the scope stays small.

## Rules

1. **Keep it dependency-free.** A change that adds a runtime dependency is not accepted.
2. **Published versions are not edited.** The tags `v0.1.0` to `v0.1.8` and the archived version are fixed; a correction goes in a new version.
3. **No private data.** No personal paths, tokens or private e-mail addresses.
4. **Test what you add.** New functionality (a command-line option, an ignore pattern, a file type) comes with a test in `tests/`, added in the same pull request; the CI runs the suite on every pull request.

## Pull requests

Describe what changed and why in a few lines. Keep commits small; commit messages are in English, imperative, with a title of
at most 50 characters. Changes reach `main` only through a pull request that passes the CI checks.

By contributing you agree that your contribution is licensed under Apache-2.0, as stated in `LICENSE`.

## Security

Report vulnerabilities privately; see `SECURITY.md`.

Participation is governed by the [Code of Conduct](CODE_OF_CONDUCT.md).
