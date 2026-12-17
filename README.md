# StudyTrack 学习任务管理器

![Checks](https://github.com/YASSER-29/studytrack/actions/workflows/ci.yml/badge.svg)

A bilingual command-line study planner built with Python's standard library.
Author: **Yasser 叶健**, GitHub **YASSER-29**.

[中文说明](README.zh-CN.md) · [Live demonstration](https://yasser-29.github.io/studytrack/) · [Design notes](DESIGN.md)

## Features

- Add tasks with subjects and optional ISO deadlines.
- List all tasks or filter by status and subject.
- Complete and delete tasks while preserving unique identifiers.
- Save UTF-8 JSON between sessions using atomic file replacement.
- Export Markdown reports with completion statistics.
- Generate a static, clearly labeled sample dashboard.
- Run automated tests on Windows and Linux using Python 3.11 and 3.12.

## Setup

Python 3.11 or later is required. The application has no external runtime dependencies.
Pytest is a development dependency.

```bash
python -m venv .venv
# Git Bash on Windows:
source .venv/Scripts/activate
# Linux/macOS: source .venv/bin/activate
python -m pip install -r requirements-dev.txt
```

Run commands from the repository root. Local records default to `data/tasks.json`.

## Usage

```bash
python -m studytrack add "Review Git branching" --subject Git --due 2030-06-01
python -m studytrack add "复习 Python" --subject 学习
python -m studytrack list
python -m studytrack done 1
python -m studytrack list --status pending
python -m studytrack list --subject Git
python -m studytrack report --output data/progress.md
python -m studytrack delete 2
```

For a separate data file, place the global option before the subcommand:

```bash
python -m studytrack --file data/another-list.json list
```

## Validation and failure behavior

Empty titles and invalid deadlines are rejected with a clear message and exit code 2.
An unreadable or malformed saved task file is reported without overwriting it.
Identifiers continue increasing after deletion, so an earlier task reference cannot point to a new task.

## Tests

```bash
python -m pytest -q
```

The suite covers persistence, Chinese text, filters, validation, corrupt data,
atomic writes, command-line behavior, stable identifiers and static HTML escaping.
GitHub Actions runs the same suite across two operating systems and two Python versions.

## Build the demonstration site

```bash
python -m tools.build_site --input examples/demo.json --output docs
```

The site is generated from sample data, not from personal task files.
It is a static demonstration and does not provide an online editing backend.

## Project layout

| Path | Purpose |
| --- | --- |
| `studytrack/` | Storage, validation, reporting and CLI |
| `tests/` | Automated behavior and regression tests |
| `tools/` | Static demonstration builder |
| `examples/` | Public sample data |
| `docs/` | Generated GitHub Pages site |
| `tutorial/` | Required C and Git tutorial exercise |
| `data/` | Ignored local task data |

## Development and limitations

Features are developed in focused branches and merged through pull requests.
The project was developed through guided implementation and testing exercises.
The report should describe the actual work performed and the assistance used.

StudyTrack is a local, single-user application. Atomic replacement protects against
partially written files; simultaneous writers are not coordinated by a database lock.

## License and citation

Original project code and documentation use the MIT License. See `LICENSE`.
Citation metadata is supplied in `CITATION.cff`; an archival DOI can be added after publication.

## Archived version

Version 1.0.0: https://doi.org/10.5281/zenodo.25338126
