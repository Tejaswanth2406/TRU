"""
Cognitive Physics Engine — Reasonon
=====================================
Reasoning particles: causal chains and inferential pathways.

Reasonons are the "threads" of the path integral planner.
Multiple Reasonons coexist simultaneously. Weak ones fade; strong ones reinforce.
"""

from __future__ import annotations

import time
import uuid
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional

import numpy as np

from core.physics import path_integral_weight


@dataclass
class ReasoningStep:
    content: str
    particle_ids: List[str]  # Memoryons / Evidons used in this step
    confidence: float = 0.5
    timestamp: float = field(default_factory=time.time)


@dataclass
class Reasonon:
    """
    A reasoning particle representing one path in the path integral planner.

    Properties
    ----------
    steps           : Sequence of reasoning steps
    total_evidence  : Accumulated evidence weight
    weight          : Current path integral weight
    active          : Whether this path is still viable
    """

    query: str
    embedding: Optional[np.ndarray] = None

    particle_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    created_at: float = field(default_factory=time.time)
    steps: List[ReasoningStep] = field(default_factory=list)
    total_evidence: float = field(default=0.0)
    active: bool = True
    conclusion: Optional[str] = None

    def add_step(self, content: str, particle_ids: List[str],
                 evidence_strength: float = 0.5) -> None:
        """Add a reasoning step to this path."""
        step = ReasoningStep(
            content=content,
            particle_ids=particle_ids,
            confidence=evidence_strength,
        )
        self.steps.append(step)
        self.total_evidence += evidence_strength
        # Weak paths fade: if a step is very low confidence, dampen the path
        if evidence_strength < 0.2:
            self.total_evidence *= 0.9

    def weight(self) -> float:
        """Path integral weight — longer weak paths fade."""
        return path_integral_weight(self.total_evidence, max(1, len(self.steps)))

    def conclude(self, conclusion: str) -> None:
        self.conclusion = conclusion
        self.active = False

    def fade(self) -> None:
        """Mark this path as faded (weak evidence accumulated)."""
        self.active = False

    def to_dict(self) -> Dict[str, Any]:
        return {
            "particle_id": self.particle_id,
            "type": "reasonon",
            "query": self.query[:100],
            "step_count": len(self.steps),
            "total_evidence": round(self.total_evidence, 4),
            "weight": round(self.weight(), 4),
            "active": self.active,
            "conclusion": self.conclusion,
            "steps": [
                {
                    "content": s.content[:120],
                    "confidence": round(s.confidence, 4),
                    "particles_used": len(s.particle_ids),
                }
                for s in self.steps
            ],
            "age_seconds": round(time.time() - self.created_at, 1),
        }