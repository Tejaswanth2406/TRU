<img width="1983" height="793" alt="image" src="https://github.com/user-attachments/assets/c30ebd64-6a5c-4396-9c11-ce745b550a38" />

# Cognitive Physics Engine (CPE)

A next-generation AI cognition system where knowledge behaves like matter, reasoning behaves like dynamics, tools behave like sensory organs, and intelligence emerges from the evolution of a living cognitive field.

## Architecture Overview

```
              Universal Cognitive Universe
                           │
        ┌──────────────────┼──────────────────┐
        │                  │                  │
  Knowledge Species   Thought Species   Tool Species
        │                  │                  │
        └──────────────────┼──────────────────┘
                           │
                 Quantum State Layer
                           │
                 String Interaction Layer
                           │
                  Cognitive Gravity
                           │
                  Wormhole Discovery
                           │
                 Evolutionary Dynamics
                           │
                 Reality Simulation
                           │
                    Observation Events
                           │
                         Response
```

## Core Principles

1. **Knowledge is Energy** — every fact has mass, energy, entropy, and momentum
2. **Ideas are Living Organisms** — concepts reproduce, mutate, merge, split, compete, and die
3. **Time is First-Class** — every memory is `Fact(t)`, a trajectory through time
4. **Probabilistic States** — nothing exists as a single fact; superposition until collapsed
5. **Curiosity as Force** — the boundary between known and unknown generates tension
6. **Path Integral Reasoning** — multiple simultaneous reasoning paths, weak fade, strong reinforce
7. **Entanglement** — linked concepts update each other's probability fields automatically

## Cognitive Particle Types

| Particle | Role |
|---|---|
| **Memoryon** | Persistent memory with energy, mass, confidence, age, lineage |
| **Evidon** | Evidence from papers, APIs, databases, sensors, tools |
| **Hypotheon** | Speculative particles: hypotheses, predictions, future states |
| **Reasonon** | Causal chains and inferential pathways |

## Project Structure

```
cognitive-physics-engine/
├── core/                  # Core field engine and universe
│   ├── universe.py        # CognitiveUniverse main class
│   ├── field.py           # CognitiveField base
│   └── physics.py         # Physics constants and equations
├── particles/             # Cognitive particle types
│   ├── memoryon.py
│   ├── evidon.py
│   ├── hypotheon.py
│   └── reasonon.py
├── fields/                # Interacting field implementations
│   ├── memory_field.py
│   ├── intent_field.py
│   ├── evidence_field.py
│   ├── reasoning_field.py
│   └── tool_field.py
├── retrieval/             # Nature-derived retrieval strategies
│   ├── spider_web.py
│   ├── mycelium.py
│   ├── river_flow.py
│   └── swarm.py
├── mcp/                   # MCP brane integration layer
│   ├── brane.py           # InfoBrane base class
│   ├── context_string.py  # Dynamic context strings
│   └── orchestrator.py    # Cognitive orchestrator
├── evolution/             # Knowledge evolution engine
│   ├── ecosystem.py
│   ├── lineage.py
│   └── mutation.py
├── simulation/            # Reality simulation layer
│   ├── simulator.py
│   ├── trajectory.py
│   └── observer.py
├── api/                   # REST API layer
│   ├── main.py
│   ├── routes.py
│   └── schemas.py
├── config/
│   ├── settings.py
│   └── constants.py
├── docs/
│   ├── architecture.md
│   ├── quantum_principles.md
│   └── mcp_integration.md
├── tests/
│   ├── test_particles.py
│   ├── test_fields.py
│   ├── test_retrieval.py
│   └── test_evolution.py
├── requirements.txt
├── docker-compose.yml
├── Dockerfile
└── pyproject.toml
```

## Quickstart

```bash
# 1. Clone and install
git clone <repo>
cd cognitive-physics-engine
pip install -e .

# 2. Run with Docker
docker-compose up

# 3. Query the engine
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"query": "What is the relationship between transformers and attention?"}'
```

## Research Vision

This project implements the **Quantum Cognitive Field Architecture (QCFA)**, where memory, reasoning, attention, retrieval, and tool orchestration all emerge from the dynamics of a living field rather than explicit searches over stored vectors.

The goal is to move beyond:
- Vector databases → **Probabilistic cognitive fields**
- GraphRAG → **Resonance propagation networks**  
- Agent frameworks → **Cognitive physics engine**
- Workflow orchestrators → **Emergent field dynamics**
