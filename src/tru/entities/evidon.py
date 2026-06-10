"""
Cognitive Physics Engine — Evidon
==================================
Evidence particles originating from MCP branes (observation events).

When a brane returns data, it creates an Evidon.
Evidons collapse nearby Hypotheons.
"""

from __future__ import annotations

import time
import uuid
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional

import numpy as np

from core.physics import QuantumState


@dataclass
class Evidon:
    """
    An evidence particle.

    Created when an MCP brane (ArXiv, GitHub, Database, Browser, Simulation)
    returns data. Acts as an observation event in the quantum cognitive field.

    Properties
    ----------
    content         : Textual content of the evidence
    source_brane    : Which MCP brane produced this evidence
    embedding       : Semantic vector
    reliability     : Trust score of the source [0, 1]
    timestamp       : When the evidence was collected
    supports        : Particle IDs this evidence supports
    contradicts     : Particle IDs this evidence contradicts
    """

    content: str
    source_brane: str = "unknown"
    embedding: Optional[np.ndarray] = None
    reliability: float = 0.9

    particle_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    created_at: float = field(default_factory=time.time)
    supports: List[str] = field(default_factory=list)
    contradicts: List[str] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)

    # Observation strength — how strongly this collapses the field
    observation_strength: float = field(default=0.0)

    def __post_init__(self):
        # Observation strength is a function of source reliability
        self.observation_strength = self.reliability * 0.9

    def to_dict(self) -> Dict[str, Any]:
        return {
            "particle_id": self.particle_id,
            "type": "evidon",
            "content": self.content,
            "source_brane": self.source_brane,
            "reliability": round(self.reliability, 4),
            "observation_strength": round(self.observation_strength, 4),
            "supports_count": len(self.supports),
            "contradicts_count": len(self.contradicts),
            "age_seconds": round(time.time() - self.created_at, 1),
            "metadata": self.metadata,
        }