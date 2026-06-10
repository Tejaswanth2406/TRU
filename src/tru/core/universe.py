"""
Cognitive Physics Engine — Universal Cognitive Universe
=======================================================
The top-level container: everything emerges from this single evolving field.

There are no tools. There are no memories. There are no databases.
There is only one evolving cognitive universe.
"""

from __future__ import annotations

import asyncio
import logging
import time
import uuid
from typing import Any, Dict, List, Optional

import numpy as np

from core.physics import (
    ENTANGLEMENT_THRESHOLD,
    GRAVITY_WELL_THRESHOLD,
    curiosity_force,
    field_perturbation,
    semantic_distance,
)
from fields.memory_field import MemoryField
from fields.intent_field import IntentField
from fields.evidence_field import EvidenceField
from fields.reasoning_field import ReasoningField
from fields.tool_field import ToolField
from particles.memoryon import Memoryon
from particles.evidon import Evidon
from particles.hypotheon import Hypotheon
from particles.reasonon import Reasonon
from evolution.ecosystem import KnowledgeEcosystem
from simulation.simulator import RealitySimulator

logger = logging.getLogger(__name__)


class CognitiveUniverse:
    """
    The Universal Cognitive Field.

    All memory, reasoning, tools, and retrieval emerge as dynamics
    of this single living field — not as separate subsystems.

    Layers
    ------
    Quantum Layer       → probabilistic state management
    Field Layer         → interacting cognitive fields
    Nature Layer        → spider-web / mycelium / river-flow retrieval
    Behavior Layer      → curiosity, entanglement, tunneling
    MCP Layer           → sensory organs (external branes)
    """

    def __init__(self, config: Optional[Dict[str, Any]] = None):
        self.universe_id = str(uuid.uuid4())
        self.created_at = time.time()
        self.config = config or {}

        # ── Cognitive Fields ──────────────────────────────────────────────────
        self.memory_field = MemoryField()
        self.intent_field = IntentField()
        self.evidence_field = EvidenceField()
        self.reasoning_field = ReasoningField()
        self.tool_field = ToolField()

        # ── Particle Registries ───────────────────────────────────────────────
        self.memoryons: Dict[str, Memoryon] = {}
        self.evidons: Dict[str, Evidon] = {}
        self.hypotheons: Dict[str, Hypotheon] = {}
        self.reasonons: Dict[str, Reasonon] = {}

        # ── Entanglement Map ──────────────────────────────────────────────────
        # particle_id → set of entangled particle_ids
        self.entanglement_map: Dict[str, set] = {}

        # ── Gravity Wells (attractors) ────────────────────────────────────────
        self.gravity_wells: List[str] = []

        # ── Evolution Engine ──────────────────────────────────────────────────
        self.ecosystem = KnowledgeEcosystem(self)

        # ── Reality Simulator ─────────────────────────────────────────────────
        self.simulator = RealitySimulator(self)

        # ── MCP Branes (registered at runtime) ───────────────────────────────
        self.branes: Dict[str, Any] = {}

        # ── Curiosity Queue ───────────────────────────────────────────────────
        self.curiosity_queue: List[Dict[str, Any]] = []

        logger.info("CognitiveUniverse %s initialized.", self.universe_id)

    # ─── Ingest ───────────────────────────────────────────────────────────────

    def ingest(self, content: str, source: str = "user",
               embedding: Optional[np.ndarray] = None,
               confidence: float = 0.8) -> Memoryon:
        """
        Absorb a new piece of information into the universe.
        Creates a Memoryon and propagates field perturbations.
        """
        if embedding is None:
            embedding = self._stub_embed(content)

        m = Memoryon(
            content=content,
            source=source,
            embedding=embedding,
            confidence=confidence,
        )
        self.memoryons[m.particle_id] = m
        self.memory_field.add(m)

        # Detect potential entanglements
        self._check_entanglement(m)

        # Detect gravity wells
        if m.mass >= GRAVITY_WELL_THRESHOLD:
            if m.particle_id not in self.gravity_wells:
                self.gravity_wells.append(m.particle_id)
                logger.info("New gravity well formed: %s", content[:60])

        # Update curiosity map
        self._update_curiosity(m)

        return m

    def add_hypothesis(self, content: str, confidence: float = 0.3,
                       embedding: Optional[np.ndarray] = None) -> Hypotheon:
        """Register a new speculative hypothesis into the universe."""
        if embedding is None:
            embedding = self._stub_embed(content)
        h = Hypotheon(content=content, confidence=confidence, embedding=embedding)
        self.hypotheons[h.particle_id] = h
        self.evidence_field.add_hypothesis(h)
        return h

    def add_evidence(self, content: str, source_brane: str,
                     embedding: Optional[np.ndarray] = None) -> Evidon:
        """Register evidence from an MCP brane observation event."""
        if embedding is None:
            embedding = self._stub_embed(content)
        e = Evidon(content=content, source_brane=source_brane, embedding=embedding)
        self.evidons[e.particle_id] = e
        self.evidence_field.add_evidon(e)

        # Observation event — collapse relevant hypotheses
        self._observation_event(e)
        return e

    # ─── Query / Perturbation ─────────────────────────────────────────────────

    async def query(self, query_text: str,
                    embedding: Optional[np.ndarray] = None,
                    n_paths: int = 4) -> Dict[str, Any]:
        """
        A query is NOT a search.
        It is a field perturbation.

        1. Perturb all fields simultaneously
        2. Propagate resonance waves
        3. Run path integral planner
        4. Optionally simulate futures
        5. Collapse to best response

        Returns structured response with provenance.
        """
        t0 = time.time()
        if embedding is None:
            embedding = self._stub_embed(query_text)

        # Step 1: Intent field update
        self.intent_field.set_intent(query_text, embedding)

        # Step 2: Perturb memory field
        memory_perturbations = self.memory_field.perturb(embedding)

        # Step 3: Propagate resonance
        resonant_particles = self.memory_field.resonate(embedding, top_k=20)

        # Step 4: Collect evidence alignment
        evidence_alignment = self.evidence_field.align(embedding)

        # Step 5: Path integral — run multiple reasoning paths
        paths = await self.reasoning_field.path_integral(
            query_text, resonant_particles, n_paths=n_paths
        )

        # Step 6: Reality simulation on top N hypotheses
        top_hypotheses = self._get_relevant_hypotheses(embedding, top_k=3)
        if top_hypotheses:
            sim_result = await self.simulator.simulate(query_text, top_hypotheses)
        else:
            sim_result = None

        # Step 7: Collapse to final answer
        response = self._collapse_response(
            query=query_text,
            resonant=resonant_particles,
            paths=paths,
            evidence=evidence_alignment,
            simulation=sim_result,
        )

        response["latency_ms"] = round((time.time() - t0) * 1000, 2)
        return response

    # ─── Entanglement ─────────────────────────────────────────────────────────

    def entangle(self, id_a: str, id_b: str) -> None:
        """Permanently link two particles. Updating one affects the other."""
        self.entanglement_map.setdefault(id_a, set()).add(id_b)
        self.entanglement_map.setdefault(id_b, set()).add(id_a)
        logger.debug("Entangled %s ↔ %s", id_a[:8], id_b[:8])

    def _check_entanglement(self, new_particle: Memoryon) -> None:
        for pid, existing in self.memoryons.items():
            if pid == new_particle.particle_id:
                continue
            dist = semantic_distance(new_particle.embedding, existing.embedding)
            if dist < (1.0 - ENTANGLEMENT_THRESHOLD):
                self.entangle(new_particle.particle_id, pid)

    # ─── Observation / Collapse ───────────────────────────────────────────────

    def _observation_event(self, evidon: Evidon) -> None:
        """
        An MCP brane returned evidence.
        This is an observation event — collapse nearby hypotheses.
        """
        for hid, hyp in self.hypotheons.items():
            dist = semantic_distance(evidon.embedding, hyp.embedding)
            if dist < 0.4:
                observation_strength = max(0.0, 1.0 - dist / 0.4)
                hyp.state.observe(observation_strength)
                logger.debug(
                    "Hypothesis '%s' observed with strength %.2f",
                    hyp.content[:40], observation_strength
                )

    # ─── Curiosity ────────────────────────────────────────────────────────────

    def _update_curiosity(self, particle: Memoryon) -> None:
        known_density = len(self.memoryons) / max(1, len(self.memoryons) + 10)
        unknown_density = 1.0 - known_density
        force = curiosity_force(known_density, unknown_density, particle.confidence)
        if force > 0.5:
            self.curiosity_queue.append({
                "trigger": particle.particle_id,
                "force": force,
                "content": particle.content[:80],
                "timestamp": time.time(),
            })

    def get_curiosity_frontier(self) -> List[Dict[str, Any]]:
        """Return top curiosity-driven exploration targets."""
        sorted_q = sorted(self.curiosity_queue, key=lambda x: x["force"], reverse=True)
        return sorted_q[:10]

    # ─── Helpers ──────────────────────────────────────────────────────────────

    def _stub_embed(self, text: str) -> np.ndarray:
        """
        Stub embedding: in production, replace with a real model call.
        Uses a deterministic hash-based projection for testing.
        """
        rng = np.random.default_rng(abs(hash(text)) % (2**31))
        return rng.standard_normal(1536).astype(np.float32)

    def _get_relevant_hypotheses(self, embedding: np.ndarray,
                                  top_k: int = 3) -> List[Hypotheon]:
        scored = []
        for h in self.hypotheons.values():
            dist = semantic_distance(embedding, h.embedding)
            scored.append((dist, h))
        scored.sort(key=lambda x: x[0])
        return [h for _, h in scored[:top_k]]

    def _collapse_response(self, query: str, resonant: list, paths: list,
                            evidence: list, simulation: Optional[Dict]) -> Dict[str, Any]:
        """Synthesize all field signals into a final structured response."""
        return {
            "query": query,
            "resonant_particles": [p.to_dict() for p in resonant[:5]],
            "reasoning_paths": [p.to_dict() for p in paths[:3]] if paths else [],
            "evidence_alignment": evidence[:5],
            "simulation_result": simulation,
            "universe_id": self.universe_id,
            "timestamp": time.time(),
            "particle_counts": {
                "memoryons": len(self.memoryons),
                "evidons": len(self.evidons),
                "hypotheons": len(self.hypotheons),
                "reasonons": len(self.reasonons),
            },
            "gravity_wells": len(self.gravity_wells),
            "entanglement_pairs": sum(len(v) for v in self.entanglement_map.values()) // 2,
        }

    # ─── Brane Registration ───────────────────────────────────────────────────

    def register_brane(self, name: str, brane: Any) -> None:
        self.branes[name] = brane
        self.tool_field.register(name, brane)
        logger.info("Brane registered: %s", name)

    # ─── Universe Stats ───────────────────────────────────────────────────────

    def stats(self) -> Dict[str, Any]:
        return {
            "universe_id": self.universe_id,
            "uptime_seconds": round(time.time() - self.created_at, 1),
            "memoryons": len(self.memoryons),
            "evidons": len(self.evidons),
            "hypotheons": len(self.hypotheons),
            "reasonons": len(self.reasonons),
            "gravity_wells": len(self.gravity_wells),
            "entanglement_pairs": sum(len(v) for v in self.entanglement_map.values()) // 2,
            "registered_branes": list(self.branes.keys()),
            "curiosity_queue_depth": len(self.curiosity_queue),
        }