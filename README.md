<p align="center">
  <img src="docs/assets/cover.svg" alt="EDEN, an experiment in artificial civilization" width="100%">
</p>

EDEN is a persistent simulated society of citizens, resources, markets and institutions, built one experiment at a time so that every layer is understood before the next one rests on it. The world runs on deterministic rules and stays the single source of truth, while agents of very different kinds (hand-written rules, utility maximisers, LLMs and learned policies) observe it and propose actions that the world accepts or rejects.

The first question the project has to answer with evidence is whether an LLM agent can run a small economy better than a set of hand-written rules, under the same constraints and with the same information.

## Getting started

```bash
make setup   # install Python 3.14 tooling into .venv
make check   # lint, format, strict types, layer contracts and tests
```

## Documentation

- [`docs/design.md`](docs/design.md) holds the vision, the research question and the principles every milestone must respect.
- [`docs/roadmap.md`](docs/roadmap.md) lists every milestone with its tasks, experiment and the architecture component it builds.
- [`docs/architecture.md`](docs/architecture.md) describes the target architecture and how it maps onto the code layers.
- [`docs/decisions/`](docs/decisions/) records each architectural decision with its context and consequences.
