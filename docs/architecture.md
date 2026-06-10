# Cognitive Physics Engine — Architecture

## Overview

The CPE is a **Quantum Cognitive Field Architecture (QCFA)**: a system where memory, reasoning, attention, retrieval, and tool orchestration all emerge from the dynamics of a living field rather than explicit searches over stored vectors.

## Layered Architecture

```
┌─────────────────────────────────────────────────┐
│              QUANTUM LAYER                      │
│  Probabilistic states, superposition, collapse  │
├─────────────────────────────────────────────────┤
│              FIELD LAYER                        │
│  Memory · Intent · Evidence · Reasoning · Tool  │
├─────────────────────────────────────────────────┤
│              NATURE LAYER                       │
│  Spider Web · Mycelium · River · Swarm          │
├─────────────────────────────────────────────────┤
│              BEHAVIOR LAYER                     │
│  Curiosity · Entanglement · Tunneling · Gravity │
├─────────────────────────────────────────────────┤
│              MCP LAYER                          │
│  Branes · Context Strings · Observation Events  │
└─────────────────────────────────────────────────┘
```

## Cognitive Particles

### Memoryon
Persistent memory particle. Every memory has physical properties: energy, mass, confidence, age, activation frequency. Mass grows with use. Energy decays with disuse. Memories can mutate, merge, and go extinct.

### Evidon
Evidence particle from MCP branes. When ArXiv, GitHub, or any brane returns data, it creates an Evidon. Evidons are observation events — they collapse nearby Hypotheons.

### Hypotheon
Speculative knowledge in quantum superposition. Before enough evidence arrives, a hypothesis exists as a probability distribution over states: `speculative | uncertain | confirmed | refuted`.

### Reasonon
A single path in the path integral planner. Multiple Reasonons coexist simultaneously. Each accumulates evidence. Weak paths fade; strong paths reinforce.

## Query Lifecycle

```
User Query
    ↓
Intent Field Update
    ↓
Field Perturbation (all 5 fields simultaneously)
    ↓
Resonance Propagation (spider web vibration)
    ↓
Path Integral Planning (N concurrent Reasonons)
    ↓
Reality Simulation (top hypotheses evolved forward)
    ↓
Observation Collapse (evidence from branes)
    ↓
Response Synthesis
```

## Knowledge Evolution

Every 5 minutes (configurable), the ecosystem cycle runs:
1. **Decay** — energy decreases for unused particles
2. **Cooperation** — entangled partners boost each other
3. **Competition** — dominant particles suppress similar dormant ones
4. **Mutation** — high-energy particles spawn variants
5. **Merge** — semantically identical particles collapse into one
6. **Extinction** — particles with energy < 0.05 are archived

## MCP Integration

MCP branes are sensory organs, not tools:

| Brane | Sensory Role |
|---|---|
| ArXiv | Vision |
| GitHub | Motor Cortex |
| Database | Long-Term Memory |
| Browser | Perception |
| Simulation | Imagination |

Context strings connect branes and evolve with every interaction. Trust increases on success, decreases on failure. Semantic resonance is tracked over time.

## Retrieval Strategies

### Spider Web (Resonance)
Query creates a disturbance. Vibration propagates through threads. Nodes with highest sustained vibration are returned.

### Mycelium (Nutrient Gradient)
Network grows toward information-rich zones. Nodes absorb nutrients (access frequency). Pathways that carry frequent traffic strengthen; unused paths atrophy.

### River Flow (Abstraction)
Facts flow upward toward principles. Query at "fact" level returns specific instances; query flows upward through theory and model toward principle.

### Swarm (Collective Intelligence)
Multiple agents explore simultaneously, deposit pheromones on valuable nodes. Collective intelligence converges on the most relevant concepts.

## Scalability

- **In-process** (default): NumPy-based, zero dependencies, suitable for development
- **Qdrant** (production): Replace stub embedding matrix with Qdrant vector store
- **Distributed**: Stateless API workers + shared vector store + Redis for entanglement map
- **GPU**: NumPy can be swapped for CuPy with zero code changes

## Failure Modes

| Failure | Detection | Mitigation |
|---|---|---|
| Embedding drift | Cosine distance monitoring | Periodic re-embedding |
| Particle explosion | Particle count alerts | Aggressive ecosystem cycling |
| Brane timeout | Context string latency tracking | Circuit breaker per brane |
| Hypothesis accumulation | Hypothesis age monitoring | TTL on unconfirmed hypotheses |
| Path integral divergence | Path weight monitoring | Max path count cap |