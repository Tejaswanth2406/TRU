"""
Cognitive Physics Engine — Memoryon
====================================
Persistent memory particles with physical properties.

A Memoryon is not a document chunk. It is a living particle with:
    energy, mass, confidence, age, activation frequency, lineage.
"""

from __future__ import annotations

import math
import time
import uuid
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional

import numpy as np

from core.physics import (
    QuantumState,
    cognitive_gravity,
    entropy_decay,
    GRAVITY_WELL_THRESHOLD,
)


@dataclass
class Memoryon:
    """
    A persistent memory particle.

    Properties
    ----------
    content         : Raw textual content
    source          : Origin (user / brane / inference / evolution)
    embedding       : Semantic vector (D-dimensional)
    confidence      : Initial confidence [0, 1]
    energy          : Activation energy — decays with disuse
    mass            : Conceptual weight — grows with reinforcement
    age             : Time since creation (seconds)
    activation_freq : How often this particle has been accessed
    lineage         : Parent particle IDs (evolutionary ancestry)
    state           : Quantum superposition state
    """

    content: str
    source: str = "user"
    embedding: Optional[np.ndarray] = None
    confidence: float = 0.8

    # Physical properties (auto-initialized)
    particle_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    created_at: float = field(default_factory=time.time)
    energy: float = field(default=1.0)
    mass: float = field(default=0.5)
    activation_freq: int = field(default=0)
    lineage: List[str] = field(default_factory=list)
    tags: List[str] = field(default_factory=list)

    # Temporal trajectory
    time_trajectory: List[Dict[str, Any]] = field(default_factory=list)

    # Quantum state
    state: QuantumState = field(default=None)

    def __post_init__(self):
        if self.state is None:
            # Default superposition: confident but with uncertainty
            self.state = QuantumState(states=[
                ("confirmed", self.confidence),
                ("uncertain", 1.0 - self.confidence),
            ])
        # Record initial trajectory point
        self.time_trajectory.append({
            "t": self.created_at,
            "energy": self.energy,
            "confidence": self.confidence,
            "mass": self.mass,
        })

    # ── Activation ──────────────────────────────────────────────────────────

    def activate(self, activation_strength: float = 1.0) -> None:
        """
        Called when this Memoryon is accessed or resonated with.
        Increases energy and mass; reinforces confidence.
        """
        self.activation_freq += 1
        # Energy boost on use
        self.energy = min(1.0, self.energy + 0.1 * activation_strength)
        # Mass grows slowly with repeated activation
        self.mass = min(1.0, self.mass + 0.02 * activation_strength)
        # Confidence reinforcement
        self.confidence = min(0.999, self.confidence + 0.01 * activation_strength)
        self._record_trajectory()

    # ── Decay ────────────────────────────────────────────────────────────────

    def decay(self, current_time: Optional[float] = None) -> None:
        """
        Apply entropy decay. Called periodically by the ecosystem.
        If energy drops to near zero, the memory becomes dormant.
        """
        if current_time is None:
            current_time = time.time()
        age_seconds = current_time - self.created_at
        self.energy = entropy_decay(self.energy, age_seconds)
        self._record_trajectory()

    def is_dormant(self) -> bool:
        return self.energy < 0.05

    def is_gravity_well(self) -> bool:
        return self.mass >= GRAVITY_WELL_THRESHOLD

    # ── Mutation ─────────────────────────────────────────────────────────────

    def mutate(self, new_content: str, mutation_rate: float = 0.1) -> "Memoryon":
        """
        Spawn a mutated child Memoryon.
        The child inherits properties but diverges in content.
        """
        child = Memoryon(
            content=new_content,
            source="mutation",
            embedding=self._mutate_embedding(mutation_rate),
            confidence=self.confidence * 0.9,
        )
        child.lineage = self.lineage + [self.particle_id]
        child.mass = self.mass * 0.7
        child.energy = self.energy * 0.8
        return child

    def _mutate_embedding(self, rate: float) -> Optional[np.ndarray]:
        if self.embedding is None:
            return None
        noise = np.random.standard_normal(self.embedding.shape).astype(np.float32)
        mutated = self.embedding + rate * noise
        # Renormalize
        norm = np.linalg.norm(mutated)
        return mutated / (norm + 1e-9)

    # ── Merge ────────────────────────────────────────────────────────────────

    def merge(self, other: "Memoryon") -> "Memoryon":
        """
        Merge two Memoryons into a stronger composite particle.
        Used when two memories become semantically inseparable.
        """
        merged_content = f"{self.content} [merged] {other.content}"
        merged_emb = None
        if self.embedding is not None and other.embedding is not None:
            merged_emb = (self.embedding + other.embedding) / 2.0
            norm = np.linalg.norm(merged_emb)
            merged_emb = merged_emb / (norm + 1e-9)

        merged = Memoryon(
            content=merged_content,
            source="merge",
            embedding=merged_emb,
            confidence=max(self.confidence, other.confidence),
        )
        merged.lineage = list(set(self.lineage + other.lineage + [self.particle_id, other.particle_id]))
        merged.mass = min(1.0, self.mass + other.mass)
        merged.energy = (self.energy + other.energy) / 2.0
        return merged

    # ── Gravity ──────────────────────────────────────────────────────────────

    def gravitational_pull(self, other: "Memoryon") -> float:
        """Compute gravitational attraction to another Memoryon."""
        if self.embedding is None or other.embedding is None:
            return 0.0
        from core.physics import semantic_distance
        dist = semantic_distance(self.embedding, other.embedding)
        return cognitive_gravity(self.mass, other.mass, dist + 1e-9)

    # ── Serialization ────────────────────────────────────────────────────────

    def _record_trajectory(self) -> None:
        self.time_trajectory.append({
            "t": time.time(),
            "energy": round(self.energy, 4),
            "confidence": round(self.confidence, 4),
            "mass": round(self.mass, 4),
        })
        # Keep trajectory bounded
        if len(self.time_trajectory) > 1000:
            self.time_trajectory = self.time_trajectory[-500:]

    def to_dict(self) -> Dict[str, Any]:
        return {
            "particle_id": self.particle_id,
            "type": "memoryon",
            "content": self.content,
            "source": self.source,
            "confidence": round(self.confidence, 4),
            "energy": round(self.energy, 4),
            "mass": round(self.mass, 4),
            "activation_freq": self.activation_freq,
            "age_seconds": round(time.time() - self.created_at, 1),
            "is_dormant": self.is_dormant(),
            "is_gravity_well": self.is_gravity_well(),
            "lineage_depth": len(self.lineage),
            "tags": self.tags,
            "quantum_state": {
                "dominant": self.state.dominant()[0],
                "confidence": round(self.state.dominant()[1], 4),
                "entropy": round(self.state.entropy(), 4),
                "collapsed": self.state.collapsed,
            },
        }