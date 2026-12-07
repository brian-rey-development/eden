<p align="center">
  <img src="docs/assets/cover.svg" alt="EDEN, an experiment in artificial civilization" width="100%">
</p>

# EDEN

*An experiment in artificial civilization.*

EDEN is an open-source environment for studying artificial societies and autonomous intelligence.

The project begins with a small population living in a world of limited resources. Citizens produce, consume, trade and organize. Economies develop, institutions emerge and governments make decisions with imperfect information.

The world is governed by explicit computational rules. Agents observe it, make decisions and act within its constraints. Their actions have measurable consequences.

## Research

EDEN is built around a set of questions:

- Can language models govern an economy more effectively than conventional algorithms?
- How do memory and experience affect long-term decision-making?
- Under what conditions do cooperation, specialization and inequality emerge?
- Can autonomous agents build stable institutions?
- How does collective intelligence compare with individual intelligence?

The aim is to study these questions through reproducible computational experiments.

## Architecture

EDEN separates the simulated world from the intelligence operating within it.

The simulation engine owns the state of the world, its rules and its transitions. Agents interact with it through observations and constrained actions.

The same environment is intended to support rule-based agents, utility-based agents, language models and learned policies, allowing their behavior to be compared under equivalent conditions.

Reproducibility, state consistency and experimental evaluation are core design requirements.

## Development

EDEN is being built incrementally, starting with the fundamental dynamics of a living population.

| Stage | Scope |
|---|---|
| The World | Population, resources and simulation dynamics |
| The Economy | Production, trade, markets and institutions |
| The Intelligence | Language models, tools and autonomous decision-making |
| The Society | Memory, relationships, coordination and governance |
| The Laboratory | Evaluation, experimentation and infrastructure |

The project is currently in its foundational stage.

## Getting started

```bash
git clone https://github.com/brian-rey-development/eden.git
cd eden

make setup
make check
```

Requires Python 3.14 tooling.

## Documentation

- [Design](docs/design.md) - Research objectives and design principles.
- [Roadmap](docs/roadmap.md) - Milestones and experiments.
- [Architecture](docs/architecture.md) - System boundaries and technical design.
- [Decisions](docs/decisions/) - Architectural decisions and their rationale.

## License

MIT.
