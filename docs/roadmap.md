# Roadmap

EDEN grows from ten citizens sharing food into the platform described in [architecture.md](architecture.md), one milestone at a time. Each milestone adds one problem, one component of the target architecture and one experiment, so the system stays small enough to understand at every step. A milestone is closed only when its tasks are checked, `make check` is green, its experiment has a written answer, and the commit is tagged `mNN`.

Every milestone runs the same cycle. Understand the fundamentals, implement the simplest version that works, experiment with parameters, break it with extreme cases, improve it for a concrete reason, and defend every decision as if in an interview.

## Progress

| Stage | Milestones | Builds toward | Status |
| --- | --- | --- | --- |
| 0 Foundation | M00 | Tooling, standards, layer contract | Done |
| I The World | M01 to M04 | Simulation Engine, event log | Next |
| II The Economy | M05 to M08 | Economy, Markets, Government, Transactions | Pending |
| III The Intelligence | M09 to M12 | Environment Interface, Model Gateway, Agent Harness, Policy Engine, Durable Runtime, Observability | Pending |
| IV The Society | M13 to M16 | Context Engine, pgvector, Orchestrator | Pending |
| V The Laboratory | M17 to M20 | Evaluation, Security, PostgreSQL, API, Observatory | Pending |

## Stage 0, Foundation

### M00 Standards

- [x] uv project on Python 3.14 with a locked dev toolchain
- [x] ruff with every rule, pyright strict, pytest with hypothesis and 100% branch coverage
- [x] import-linter layer contract `app > lab > agents > env > world`, shown failing on a planted upward import
- [x] Architecture tests for clean imports and banned module names, shown failing on a planted `utils` module
- [x] Makefile and CI running the same `make check`
- [x] AGENTS.md, design, architecture and the first two decisions

## Stage I, The World

Simulation, probability and emergent behaviour, with no AI at all.

### M01 A Living World

Builds the core of the Simulation Engine, a pure transition `S(t+1) = F(S(t), A(t), E(t))`.

- [ ] Model `Citizen` and `World` as frozen state with food, energy, health and work capacity
- [ ] Write `step` as a pure function from one state to the next
- [ ] Add hunger, so low food lowers energy and low energy lowers production
- [ ] Thread a seeded generator through every random draw
- [ ] Record each transition as an event in an append-only log
- [ ] Property tests for food conservation and non-negative stocks
- [ ] CLI that runs 365 days from a seed and prints daily metrics
- [ ] Replay test proving the same seed gives an identical history
- [ ] Experiment. What happens when production falls below consumption?

### M02 Individual Behaviour

Introduces the first deciders, which become the `agents` layer.

- [ ] Give citizens skills, needs and preferences drawn from distributions
- [ ] Define a `Decider` protocol that turns an observation into a proposed action
- [ ] Implement a rule-based decider and a utility-based decider
- [ ] Let the world reject an invalid action and count it as a metric
- [ ] Experiment. How does heterogeneity affect collective survival?

### M03 A Physical Environment

- [ ] Add a grid of tiles with water, forest, cropland and plains
- [ ] Give resources stocks that deplete and regenerate
- [ ] Make distance cost energy and add path search for movement
- [ ] Experiment. Do settlements form around the most productive land?

### M04 Population Dynamics

- [ ] Add ageing, mortality and births
- [ ] Pass attributes to children with partial inheritance and noise
- [ ] Snapshot world state so long runs can resume from any day
- [ ] Monte Carlo runner over many seeds with a sensitivity sweep
- [ ] Experiment. Can a population survive 100 simulated years, and which parameters matter most?

## Stage II, The Economy

How individual transactions produce macroeconomic figures.

### M05 Property and Trade

- [ ] Model ownership and inventories per citizen
- [ ] Execute trades as atomic transactions with double-entry accounting
- [ ] Property test that no transaction creates or destroys goods
- [ ] Experiment. Does voluntary barter keep low producers alive?

### M06 Markets

- [ ] Introduce money with a fixed supply
- [ ] Build an order book with bids and asks
- [ ] Clear the market each day and derive the price from trades
- [ ] Compute inflation from transactions, never from a formula
- [ ] Experiment. How do prices react to a drought?

### M07 Firms and Labour

- [ ] Add firms that hire, pay wages and sell output
- [ ] Let citizens choose between jobs and self-production
- [ ] Compute unemployment and the Gini coefficient from individual records
- [ ] Experiment. Does specialisation raise total output, and at what cost to inequality?

### M08 Government

- [ ] Add a treasury, taxes and a budget
- [ ] Add policies for subsidies, imports and public investment
- [ ] Add approval as a function of citizens' welfare
- [ ] Write a rule-based governor as the baseline every later governor must beat
- [ ] Experiment. Compare subsidy, import, investment and no intervention during a food crisis

## Stage III, The Intelligence

The core of AI engineering, built without agent frameworks so that their abstractions are understood first.

### M09 First Intelligence

Builds the Model Gateway and the first version of the Environment Interface.

- [ ] Typed observation and action schemas for the governor
- [ ] Model Gateway with one provider behind an interface, as an optional extra
- [ ] Context builder that turns world state into a prompt
- [ ] Structured output validated against the action schema
- [ ] Record tokens, latency, cost and errors for every call
- [ ] Recorded-response cassettes so tests never touch the network
- [ ] Experiment. LLM governor against the rule-based governor over the same seeds

### M10 Tools and Actions

Expands the Environment Interface and starts the Policy Engine.

- [ ] Tool registry with read tools (reports, prices, treasury) and write tools (taxes, budget, subsidies)
- [ ] Argument validation and per-role permissions on every tool
- [ ] Budget limits on spending and on model calls
- [ ] Expose the same tools through an MCP server
- [ ] Experiment. Do read tools improve decisions compared with a single prompt?

### M11 Agent Harness

- [ ] Hand-written execution loop with a step limit
- [ ] Timeouts and retries with backoff
- [ ] Idempotency keys so a retried write never applies twice
- [ ] Policy Engine that blocks unauthorised or over-budget actions before execution
- [ ] Test the timeout after a successful transfer and show the retry is safe
- [ ] Experiment. Multi-step plans against single decisions

### M12 Agent Reliability

Builds the Durable Runtime and the Observability layer.

- [ ] Checkpoint agent runs so a crash resumes without repeating actions
- [ ] OpenTelemetry traces spanning world step, agent run and tool call
- [ ] Langfuse for prompts, generations and costs
- [ ] Streaming of agent progress
- [ ] Fault injection for model errors, malformed outputs and slow tools
- [ ] Experiment. Failure rate and recovery under injected faults

## Stage IV, The Society

Agents with history, relationships, goals and the ability to coordinate.

### M13 Memory

Builds the Context Engine.

- [ ] Episodic memory of events the agent lived through
- [ ] Semantic memory consolidated from episodes
- [ ] Working memory with a token budget
- [ ] Embeddings and retrieval, first in memory and then on pgvector
- [ ] Forgetting and consolidation so memory does not degrade decisions over time
- [ ] Experiment. Does memory improve the governor across repeated crises?

### M14 Planning

- [ ] Persistent goals with progress tracking
- [ ] Task decomposition and replanning when the world diverges from the plan
- [ ] Experiment. Long-horizon planning against reactive decisions

### M15 Social Networks

- [ ] Relationship graph with trust and reputation
- [ ] Structured messages between agents
- [ ] Contracts that can be honoured or broken
- [ ] Experiment. How does misinformation spread, and how does trust change trade?

### M16 Institutions

Builds the Orchestrator.

- [ ] Ministers as specialised agents with private information
- [ ] Orchestrator for delegation and coordination
- [ ] Opposition, elections and negotiation
- [ ] Experiment. Three specialists against one generalist with every tool

## Stage V, The Laboratory

Turning the project into a professional experimentation platform.

### M17 Experiment Engine

- [ ] Declarative scenario files with seeds, parameters and agents
- [ ] Parallel batch runner
- [ ] Confidence intervals and significance tests across seeds
- [ ] Experiment. How many seeds does a reliable comparison need?

### M18 Agent Evals and Security

Builds the Evaluation and Security layer.

- [ ] Benchmark suite comparing rules, utility, LLM and LLM with memory
- [ ] Ablation studies over tools, memory and model size
- [ ] Cost against performance report
- [ ] Inspect AI evaluations for agent tasks
- [ ] Promptfoo red teaming for prompt injection and unauthorised actions
- [ ] Experiment. Which architecture gives the best result per dollar?

### M19 Infrastructure

Builds the persistence layer and the API control plane.

- [ ] PostgreSQL for world snapshots and run metadata
- [ ] Event store for the action log, replayable from any point
- [ ] FastAPI control plane to start, pause and inspect runs
- [ ] Workers and a queue for batch experiments
- [ ] Deployment with health checks and failure recovery

### M20 Research Observatory

Builds the Observatory.

- [ ] World explorer for state over time
- [ ] Agent inspector for traces, memory and decisions
- [ ] Experiment dashboard for benchmark results
- [ ] System design document and a technical write-up of results and limitations
