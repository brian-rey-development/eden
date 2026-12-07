# 0002 Toolchain

Accepted on 2026-12-07.

## Context

The project is meant to be defended in technical interviews, so its standards have to be enforced by tools rather than remembered, and they should match the owner's other Python labs so that habits transfer between them.

## Decision

The project uses uv for Python 3.14, environments and the lockfile, ruff with every rule enabled for linting and formatting, pyright in strict mode, import-linter for layer contracts, and pytest with hypothesis and 100% branch coverage. A Makefile exposes the same `make check` that CI runs, and dependencies start empty and arrive only with the milestone that needs them.

## Consequences

Style, typing and architecture drift fail loudly on every run, and a new contributor or agent learns the rules from the errors. The 100% coverage bar and strict typing slow down quick experiments, which is accepted because throwaway exploration belongs in notebooks added later as an optional extra, outside the coverage target.
