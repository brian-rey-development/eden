# AGENTS.md

Intent lives in `docs/design.md`, milestones and tasks in `docs/roadmap.md`, layers in `docs/architecture.md`, and past decisions in `docs/decisions/`. Read the milestone you are on before writing code, and check its tasks off as they land.

## Workflow

- One milestone task group per session. Stop at the end of each block and summarise what was built, how it was verified and every call you made, so the owner can review.
- Every milestone follows the same cycle of understand, implement, experiment, break, improve and defend. Do not skip ahead to a later milestone's machinery.
- Structure grows only when a concrete problem justifies it. A new package, abstraction or dependency needs a reason written down.
- Test first and watch it fail, then make it pass. A new check or guard must be shown failing on a planted error before it counts.
- Commit only when asked, with conventional commits in English.

## Commands

```bash
make setup   # uv sync --all-extras --locked
make check   # ruff, format, pyright strict, import-linter, pytest with 100% branch coverage
make format  # fix and format in place
```

Use `uv run` and `uv add`, never pip. Model providers and other heavy dependencies arrive as optional extras, never as core dependencies.

## Architecture

- Layers import downward only, in the order `app`, `lab`, `agents`, `env`, `world`.
- `world` is deterministic and authoritative. It never imports a model SDK, never touches the network or the filesystem, and never reads the clock.
- Agents propose actions and the world decides whether they are valid and what they cause. No agent writes world state directly.
- A broken import-linter contract is a design problem to fix, never a rule to relax.

## Code

- Strict typing, no `Any`, no `cast` or `type: ignore` without a reason on the same line.
- Frozen dataclasses for world state, Pydantic only at boundaries such as model outputs and config.
- Every random draw takes an explicit generator passed in by the caller, so a seed reproduces a run exactly. No global random state.
- Functions of 20 lines or fewer, early returns, named constants instead of magic values.
- Absolute imports only. No modules named `utils`, `helpers`, `common`, `misc`, `shared` or `types`, and no names that shadow the standard library.
- No comments unless the reason is non-obvious, docstrings only on public contracts.
- No em dashes anywhere.

## Tests

- Tests never touch the network, use hypothesis for invariants of world rules, and assert behaviour rather than mocks.
- Every conservation law (food, money, population) gets a property test the moment it exists.
