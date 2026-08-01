# Advanced Hello World Backend Messages

Independent Django feature package providing message persistence, validation,
serialization, and REST endpoints for Advanced Hello World.

## Responsibilities

- Own the runtime `Message` model while preserving the existing database table.
- Adopt the historical table without recreating or dropping it.
- Provide `GET` and `POST /api/v1/messages`.
- Export validated backend module metadata for automatic assembly.

## Development

For isolated feature-package development, run:

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e '.[dev]'
ruff format --check .
ruff check .
mypy src
pytest
python -m build
twine check dist/*
pip-audit
```

This `.venv` is an optional, disposable contributor environment. It is not the
assembled application's runtime environment. To develop against a sibling core
checkout after installing the development dependencies, override the pinned
core package locally:

```bash
python -m pip install -e ../advanced-hello-world-be-core --no-deps
```

Full-application integration uses `advanced-hello-world-be/.venv`. The
assembler's module installer will install the selected core and feature
packages there.

This package is selected by the backend assembler's `modules.json`; developers
do not manually edit Django settings or root URLs.

## Releases and security

Tags use Semantic Versioning. Releases contain Python archives, an SPDX SBOM,
and SHA-256 checksums. See [CONTRIBUTING.md](CONTRIBUTING.md) and
[SECURITY.md](SECURITY.md).

## Repository family

- [Backend core](https://github.com/YutakaX17/advanced-hello-world-be-core)
- [Backend assembler](https://github.com/YutakaX17/advanced-hello-world-be)
- [Frontend messages](https://github.com/YutakaX17/advanced-hello-world-fe-messages)
- [Distribution](https://github.com/YutakaX17/advanced-hello-world)
