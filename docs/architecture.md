# Architecture

The mature system is a deterministic simulation wrapped by an agent platform, with every layer importing strictly downward, because the world has to stay reproducible no matter how unreliable the intelligence above it becomes. Only the root package exists today, and each component appears with the milestone in [roadmap.md](roadmap.md) that needs it.

## Target

```text
┌──────────────────────────────────────────────────────────────────┐
│ Observatory      world explorer · agent inspector · experiments  │
├──────────────────────────────────────────────────────────────────┤
│ API and Experiment Control Plane      FastAPI · REST · streaming │
├──────────────────────────────────────────────────────────────────┤
│ Agent Execution Layer                                            │
│   Agent Harness     Model Gateway     Context Engine             │
│   Policy Engine     Orchestrator      Durable Runtime            │
├──────────────────────────────────────────────────────────────────┤
│ Environment Interface   typed actions · MCP · observations ·     │
│                         validation                               │
├──────────────────────────────────────────────────────────────────┤
│ Simulation Engine   citizens · resources · economy · markets ·   │
│                     government · events                          │
│                     authoritative state · rules · transactions   │
├──────────────────────────────────────────────────────────────────┤
│ Storage             PostgreSQL · event store · pgvector          │
└──────────────────────────────────────────────────────────────────┘
  Cross-cutting   Observability (OpenTelemetry, Langfuse)
                  Evaluation and Security (Inspect AI, Promptfoo)
```

## Layers in code

The target collapses into five Python layers. An arrow means "may import", and nothing points back up, so `world` knows nothing about agents and `env` knows nothing about which kind of agent is calling it.

```text
app ──▶ lab ──▶ agents ──▶ env ──▶ world
```

| Layer | Holds | First appears |
| --- | --- | --- |
| `eden.world` | Simulation Engine, state, rules, transactions, events, seeded generator | M01 |
| `eden.env` | Environment Interface, observations, typed actions, validation, MCP server | M09 |
| `eden.agents` | Deciders of every kind plus the Agent Execution Layer (harness, gateway, context, policy, orchestrator, runtime) | M02 |
| `eden.lab` | Scenarios, batch runs, metrics, benchmarks, evals, replay, cost tracking | M01 for metrics |
| `eden.app` | CLI, API control plane and Observatory | M01 for the CLI |

Storage and observability are adapters rather than layers. They enter behind interfaces owned by the layer that uses them, so a test of the world never needs a database, and a run of the world alone never needs an API key.

## Enforcement

import-linter checks the layer order on every `make check`, with each layer declared optional so the full shape is fixed before most of it exists. A package created outside these five slots, or an upward import, fails the build. When the first model SDK or database driver lands, a forbidden-modules contract on `eden.world` and `eden.env` goes in with it, and new dependencies arrive as optional extras.
