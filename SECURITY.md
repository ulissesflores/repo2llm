# Security policy

This repository is a zero-dependency command-line tool that prints a codebase as one block of text. It runs no service, holds no secrets and accepts no user data.

## What counts as a security issue here

- Code in `src/` and `tests/` that executes untrusted input, writes outside the paths it documents, or overwrites a frozen file.
- A vulnerable tool in the CI or in the development setup (`.github/workflows/`, `pyproject.toml`); the tool itself has no runtime dependency.
- Personal or secret data that was published by mistake.

Scientific or editorial disagreements (a wrong assumption, a mis-stated result) are not security issues; open a public
issue for those.

## Reporting

Report a vulnerability privately at
https://github.com/ulissesflores/repo2llm/security/advisories/new (the "Security" tab, "Report a vulnerability").
Do not open a public issue for a security problem. Please include what you ran, what you expected and what happened.

## Disclosure

You can expect an acknowledgement within 14 days and a decision on whether the report is in scope within 30 days. A
confirmed vulnerability is disclosed in a public security advisory once a fix is published, or after 90 days if no fix is
possible, crediting the reporter unless they ask otherwise. Frozen content (published versions) is corrected by a dated
erratum or a new version, never by silently editing a sealed file.

## Supported versions

Only the latest tagged release and the main branch is maintained, and only for the issues above.
