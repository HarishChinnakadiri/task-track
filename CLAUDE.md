# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Commands

```bash
python -m pytest                        # run all tests
python -m pytest tests/test_models.py  # run a single test file

python -m tasktrack.cli add "task" --priority high --tag mytag
python -m tasktrack.cli list
python -m tasktrack.cli list --all
python -m tasktrack.cli done <id>
```

## Architecture

Three-module pipeline — every CLI command follows **load → mutate → save**:

- **`tasktrack/models.py`** — `Task` dataclass with `to_dict`/`from_dict` for serialization; `sort_tasks` (high priority first); `next_id` (max id + 1)
- **`tasktrack/storage.py`** — reads/writes `~/.tasktrack/tasks.json` as a full JSON array on every operation; `DEFAULT_PATH` is the only location tasks persist
- **`tasktrack/cli.py`** — `argparse` subcommands (`add`, `list`, `done`); `main()` resolves `--file` to `DEFAULT_PATH` then dispatches via `args.func(args)`

## Conventions

- Standard library only — no third-party runtime dependencies.
- Every bug fix must include a test.
- Run `pytest` before marking any task done.
