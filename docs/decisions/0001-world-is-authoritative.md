# 0001 The world is deterministic and authoritative

Accepted on 2026-12-07.

## Context

EDEN compares agents as different as a thirty-line heuristic and a frontier LLM. If an LLM could write world state directly, it could invent money or claim actions it lacked resources for, runs could not be replayed, and no comparison between agent kinds would be fair.

## Decision

World state changes only through a pure transition function that takes the current state, the actions agents proposed and external events, and returns the next state. Agents receive observations and return proposed actions, and the world validates each one and computes its consequences. All randomness flows from an explicit seeded generator, and the world never reads the clock, the network or the filesystem.

## Consequences

A seed plus the action log reproduces any run exactly, which makes a failure after fifty thousand transitions debuggable and turns every experiment into a replayable artefact. Invalid actions become a metric instead of a corruption. The cost is that every capability an agent might want has to be modelled as an explicit action with validation rules, so expressive freedom grows only as fast as the action space does.
