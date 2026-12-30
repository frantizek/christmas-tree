# Agent Guide (christmas-tree)

This repository is a small, dependency-free Python project that draws a festive Christmas tree using the standard-library `turtle` module.

## Project overview

- **Purpose:** Render a colorful, star-shaped Christmas tree (and greeting) in a turtle graphics window.
- **Runtime:** Python `>=3.12` (see `.python-version` / `pyproject.toml`).
- **Package/deps:** managed with `uv`; no external Python dependencies.
- **Entry point:** `main.py` (`uv run main.py`).

## Key files

- `main.py` — all drawing logic and configuration (palettes/colors/sizing/positioning), plus `main()`.
- `README.md` — user-facing usage/customization notes.
- `pyproject.toml` / `uv.lock` / `.python-version` — project/environment metadata.
- `.opencode/` — project OpenCode config and custom agent definitions (see below).

## Workflow (required)

Follow this workflow for every feature, bugfix, or docs change:

1. **Start from latest `main`**
   - `git checkout main`
   - `git pull --ff-only origin main`
2. **Run the test suite / verification before changing code**
   - This repo currently has **no automated test suite** (`python -m unittest discover -v` finds 0 tests).
   - Always run the quick sanity check: `uv run python -m py_compile main.py`
   - If/when tests are added, run them (preferred): `uv run python -m unittest discover -v` (or the project’s configured test command) and make sure they pass before proceeding.
3. **Create a focused branch/issue scope**
   - One issue/branch/PR per concern (don’t mix unrelated refactors with bugfixes).
4. **Implement the change**
   - Keep changes small and consistent with existing style/structure.
5. **Verify again before committing**
   - Re-run `uv run python -m py_compile main.py`.
   - Perform manual visual verification for any drawing/behavior change (see checklist below).
6. **Commit with a clear message and open a PR**
   - Reference the issue (e.g., `Fixes #<n>` when appropriate).
   - Include what was verified (and note manual GUI verification when relevant).

## Run / verify commands

```bash
# Run the app (opens a turtle graphics window; close window to exit)
uv run main.py

# Sanity check (syntax/compile)
uv run python -m py_compile main.py

# Test suite (none currently; run when present)
uv run python -m unittest discover -v
```

Notes:
- `turtle` uses a GUI window (Tk). Visual confirmation is required for rendering changes.
- On Linux, missing Tk support may require `python3-tk` (see `README.md`).

## Coding conventions

- **Stdlib only:** do not add external dependencies unless explicitly requested.
- **Keep structure:** configuration/constants near the top of `main.py`, drawing helpers as functions, `main()` as the entry point.
- **Small, safe changes:** preserve existing behavior by default; avoid unrelated refactors.
- **Config-driven:** prefer adding/tweaking constants in the configuration section over hardcoding values inside drawing logic.
- **User-facing behavior:** if you change visuals/text/run behavior, update `README.md` as needed.
- **No generated artifacts:** do not commit `.venv/`, `__pycache__/`, OS/IDE files (covered by `.gitignore`).

## Manual visual verification checklist (turtle)

For any change that affects drawing or window behavior, manually verify:

- [ ] `uv run main.py` starts without traceback.
- [ ] Window title/background render as expected.
- [ ] Tree/topper/trunk/text positions and colors look correct (no clipping/off-screen).
- [ ] Closing the window early exits cleanly (no `turtle.Terminator` traceback; see #1/#2).
- [ ] Closing the window after drawing completes exits normally.

## OpenCode agents / workflow guidance

Use OpenCode agents intentionally (built-ins + project custom agents):

- **`explore` (built-in):** use for fast codebase discovery (where functions/config live, usage sites, impact checks).
- **`general` (built-in):** use for independent review, debugging analysis, or parallel/non-overlapping investigation.
- **`review` (project custom, `.opencode/agents/review.md`):** read-only review of a diff/PR against issue acceptance criteria; focuses on correctness, regressions, and missing verification.
- **`visual-check` (project custom, `.opencode/agents/visual-check.md`):** provides a manual turtle GUI verification checklist and risk notes for rendering/window changes (no code changes).

Guidelines:
- Prefer the smallest capable agent for the task; don’t delegate trivial single-file reads unnecessarily.
- Keep agent work scoped and non-overlapping; confirm findings against the actual code before acting.
- Agents should follow this same workflow: latest `main`, run verification/tests, then implement/review.

## OpenCode project config

- `.opencode/opencode.jsonc` is the project OpenCode config (schema-referenced). Keep it minimal and schema-valid.
- `.opencode/agents/*.md` defines project-specific custom agents.
- Built-in OpenCode agents (`build`, `plan`, `general`, `explore`, etc.) already exist; custom agents here are only for this repo’s workflow gaps (review checklisting and turtle visual verification). Do not duplicate built-in roles.
