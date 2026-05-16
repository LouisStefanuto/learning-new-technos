<div align="center">

# python-async

[![Python 3.10-3.11-3.12-3.13](https://img.shields.io/badge/python-3.10--3.11--3.12--3.13-blue.svg)](https://www.python.org/) [![Docs](https://img.shields.io/badge/docs-available-brightgreen.svg)](./docs/)

[**Install**](#install) • [**Run**](#run) • [**Documentation**]()

</div>

## Install

Create a virtual environment and install dependencies.

```bash
uv venv --python 3.13
source .venv/bin/activate
uv sync
```

## Run

We provide a CLI to run key commands.

```bash
uv run python_async --help
```

## Dev

For dev users, install the dev dependencies.

```bash
uv sync --extra dev
uv run pytest
```

Before pushing to this repo, please also setup pre-commit.

```bash
uv tool install pre-commit
pre-commit install --hook-type commit-msg --hook-type pre-push
```
