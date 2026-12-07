# Design

EDEN is a laboratory for autonomous agents disguised as a small civilization, because a society with scarce resources, prices and institutions produces decisions whose consequences can be measured, which a chat application never does. The professional value lies in building an environment where agents act under constraints and imperfect information and face results that the world computes, so the same engine can grade a hand-written rule, an LLM and a learned policy on equal terms.

## The research question

Can an LLM agent run a small economy better than a set of hand-written rules, under the same constraints and with the same information? Every milestone either moves the project closer to answering that question rigorously or extends it toward memory, planning, negotiation and multi-agent coordination. A result where the LLM loses to a thirty-line heuristic is a valid outcome, provided the project can explain why it lost.

## Principles

**The world is deterministic and authoritative.** State changes through a transition function `S(t+1) = F(S(t), A(t), E(t))`, where actions and events are inputs and the rules are pure, so a seed and an action log reproduce any run exactly. An agent cannot create money, set a price or claim a hospital it lacks resources for, since it can only propose an action that the world validates and resolves (see [0001](decisions/0001-world-is-authoritative.md)).

**Macro figures emerge from micro transactions.** Inflation, unemployment and inequality are computed from individual purchases, wages and inventories, never generated directly, because a number that no transaction produced cannot be explained or trusted.

**Intelligence is pluggable and measured.** Rule-based, utility-based, LLM-based, learned and human-controlled agents all speak to the world through the same observation and action interface, which is what makes a comparison between them fair. Cost, latency, invalid actions and outcomes are recorded for every decision.

**Structure follows problems.** The project starts with people, food, work and decisions, and adds money, territory, institutions or memory only when an experiment needs them. Maps, elections, wars and hundreds of attributes are deliberately out of scope until the core question has an answer.

**Realism is not validity.** A plausible-looking chart can be an artefact of the model, so every economic result is checked against conservation laws, sensitivity to parameters and multiple seeds before it is believed.

## Learning cycle

Each milestone runs through the same six steps, understanding the fundamentals, implementing the simplest working version, experimenting with parameters and hypotheses, breaking it with extreme cases, improving it when a concrete reason appears, and defending every decision as if in a technical interview.

## Prior work

The project reads these as references and builds its own components first, so that it understands which problems they solve.

- Park et al., *Generative Agents* (Stanford and Google, 2023), arXiv 2304.03442, for observation, memory, reflection and planning.
- Google DeepMind, *Concordia*, for generative social simulation with a game master that resolves actions.
- Salesforce Research, *The AI Economist*, for multi-agent reinforcement learning applied to tax policy.
