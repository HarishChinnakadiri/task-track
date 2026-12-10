# tasktrack: a Claude Code practice project

A small command-line task tracker written in Python. It's deliberately imperfect:
it has a few real bugs, missing features and thin tests, so you have something
worth steering Claude Code on while you work through **Claude Code in Action**.

## Setup

```bash
cd tasktrack
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m pytest                  # one test fails on purpose
python -m tasktrack.cli add "Try Claude Code" --priority high --tag learning
python -m tasktrack.cli list
```

Run `git init && git add . && git commit -m "starter"` first so you can always
see exactly what Claude changed (`git diff`) and roll back.

## Exercises, matched to the course modules

Do them in order. Before accepting any change, read the diff yourself. That's
your programming brush-up.

### Warm-up: basics
1. Ask Claude: *"Explain how this project is structured and how a command flows from the CLI to storage."*
2. Run `/init` and read the CLAUDE.md it generates. What did it get right? What's missing?
3. Ask Claude why the failing test fails, and have it fix the bug. Check that `pytest` passes.

### Module 1: Steer the Work
4. **Plan mode:** ask for a bug hunt. *"Find every bug in this project. Don't change anything yet, just list them with file and line."* There are at least three more besides the one you fixed. Try running `done` on a fresh task list and running the app on a new machine (no `~/.tasktrack` folder).
5. Approve the fixes one at a time, with a test for each.
6. **Rewind:** ask for something you'll regret (e.g. *"rewrite storage to use SQLite"*), then use rewind to undo it.
7. **A bigger feature in plan mode:** add a `delete` command, due dates (`--due 2026-12-31`) and an `--overdue` filter on `list`. Edit Claude's plan before letting it run. Watch for what happens to task ids after a delete.

### Module 2: Configure Claude
8. Trim CLAUDE.md to the rules that truly matter (e.g. "every bug fix gets a test", "standard library only", "run pytest before saying you're done"). Test whether Claude follows them.
9. Turn one procedure you repeat into a **skill** (e.g. "add a new CLI command": parser, handler, test, README update).
10. Add a **hook** that runs `pytest` (or a linter like `ruff`) after every file edit, so failures can't slip through.
11. Try the different **permission modes** and note when each fits.

### Modules 3–4: Automate and Verify
12. Run Claude **headless** to do a task from a script, e.g. `claude -p "add a --tag filter to list, with tests"`, then verify the result yourself: read the diff, run the tests, try the command.
13. Push to a GitHub repo and set up the **GitHub Action / code review** on a pull request.
14. Package your CLAUDE.md, skill and hook as a **plugin**.

## Stretch goals
- `stats` command: tasks done this week, by priority and tag
- Export to CSV or Markdown
- Colored output, and a `--json` flag for scripting
