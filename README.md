<p align="center">
  <img src="docs/assets/cover.svg" alt="EDEN, an experiment in artificial civilization" width="100%">
</p>

# EDEN

*An experiment in artificial civilization.*

EDEN is an open-source environment for studying how artificial societies behave and how well different kinds of intelligence can run them. It starts with a small population in a world of limited resources, where citizens have to work and trade to survive, and grows toward markets, institutions and governments as each layer of the simulation becomes solid enough to build on.

## Research

EDEN is built around the following questions.

- Can language models govern an economy more effectively than conventional algorithms?
- How do memory and experience affect long-term decision-making?
- Under what conditions do cooperation, specialization and inequality emerge?
- Can autonomous agents build stable institutions?
- How does collective intelligence compare with individual intelligence?

Each one is meant to be answered with experiments that anyone can rerun and get the same result.

## Architecture

The world and the agents living in it are kept apart. The simulation engine owns the state, the rules and every transition, so an agent can only observe the world and propose an action, and the engine decides whether that action is valid and what it causes.

Because rule-based agents, utility-based agents, language models and learned policies all go through the same interface, they can be compared on equal terms. Because the engine is deterministic, any run can be replayed exactly from its seed.

## Development

EDEN is built in stages, starting with a population that only has to stay alive and adding complexity once the previous stage is understood.

| Stage | Scope |
|---|---|
| The World | Population, resources and simulation dynamics |
| The Economy | Production, trade, markets and institutions |
| The Intelligence | Language models, tools and autonomous decision-making |
| The Society | Memory, relationships, coordination and governance |
| The Laboratory | Evaluation, experimentation and infrastructure |

## Getting started

```bash
git clone https://github.com/brian-rey-development/eden.git
cd eden

make setup
make check
```

Requires [uv](https://docs.astral.sh/uv/), which installs the right Python version on its own.

## Documentation

- [Design](docs/design.md) - Research objectives and design principles.
- [Roadmap](docs/roadmap.md) - Milestones and experiments.
- [Architecture](docs/architecture.md) - System boundaries and technical design.
- [Decisions](docs/decisions/) - Architectural decisions and their rationale.

## License

MIT.
