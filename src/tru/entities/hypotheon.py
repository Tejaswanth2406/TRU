"""
Cognitive Physics Engine — Hypotheon
=====================================
Speculative knowledge particles: hypotheses, predictions, future states.

Hypotheons exist in quantum superposition until Evidons collapse them.
"""

from __future__ import annotations

import time
import uuid
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Tuple

import numpy as np

from core.physics import QuantumState, SUPERPOSITION_COLLAPSE_THRESHOLD


@dataclass
class Hypotheon:
    """
    A speculative knowledge particle.

    Lives in superposition between possible and impossible.
    Evidons act as observation events that push it toward one state.

    States
    ------
    confirmed   : Evidence strongly supports
    refuted     : Evidence strongly contradicts
    uncertain   : Insufficient evidence
    speculative : Purely theoretical
    """

    content: str
    embedding: Optional[np.ndarray] = None
    confidence: float = 0.3

    particle_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    created_at: float = field(default_factory=time.time)
    source: str = "inference"
    lineage: List[str] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)

    state: QuantumState = field(default=None)
    evidence_log: List[Dict[str, Any]] = field(default_factory=list)

    def __post_init__(self):
        if self.state is None:
            self.state = QuantumState(states=[
                ("speculative", self.confidence),
                ("uncertain", max(0.0, 0.9 - self.confidence)),
                ("confirmed", max(0.0, self.confidence - 0.3)),
                ("refuted", 0.1),
            ])

    def apply_evidence(self, evidon_content: str, observation_strength: float,
                        supports: bool = True) -> None:
        """
        An Evidon provides evidence for or against this Hypotheon.
        Updates the quantum state.
        """
        self.evidence_log.append({
            "content": evidon_content[:120],
            "strength": observation_strength,
            "supports": supports,
            "timestamp": time.time(),
        })

        if supports:
            self.state.observe(observation_strength)
        else:
            # Counter-observation: push toward refuted
            self.state.states = [
                ("speculative", max(0.0, s[1] - observation_strength * 0.5))
                if s[0] != "refuted"
                else ("refuted", min(1.0, s[1] + observation_strength * 0.5))
                for s in self.state.states
            ]
            total = sum(p for _, p in self.state.states)
            self.state.states = [(l, p / total) for l, p in self.state.states]

    def is_confirmed(self) -> bool:
        label, prob = self.state.dominant()
        return label == "confirmed" and prob >= SUPERPOSITION_COLLAPSE_THRESHOLD

    def is_refuted(self) -> bool:
        label, prob = self.state.dominant()
        return label == "refuted" and prob >= SUPERPOSITION_COLLAPSE_THRESHOLD

    def is_active(self) -> bool:
        return not (self.is_confirmed() or self.is_refuted())

    def to_dict(self) -> Dict[str, Any]:
        label, prob = self.state.dominant()
        return {
            "particle_id": self.particle_id,
            "type": "hypotheon",
            "content": self.content,
            "source": self.source,
            "dominant_state": label,
            "dominant_probability": round(prob, 4),
            "entropy": round(self.state.entropy(), 4),
            "collapsed": self.state.collapsed,
            "evidence_count": len(self.evidence_log),
            "is_confirmed": self.is_confirmed(),
            "is_refuted": self.is_refuted(),
            "age_seconds": round(time.time() - self.created_at, 1),
            "lineage_depth": len(self.lineage),
        }1