"""
Cognitive Physics Engine — Memory Field
========================================
The primary field where Memoryons live and interact.
"""

from __future__ import annotations
from typing import Any, Dict, List
import numpy as np
from core.field import CognitiveField
from particles.memoryon import Memoryon


class MemoryField(CognitiveField):
    def __init__(self):
        super().__init__("memory_field")

    def field_type(self) -> str:
        return "memory"

    def add(self, particle: Memoryon) -> None:
        super().add(particle)

    def get_dormant(self) -> List[Memoryon]:
        return [p for p in self._particles.values() if isinstance(p, Memoryon) and p.is_dormant()]

    def get_gravity_wells(self) -> List[Memoryon]:
        return [p for p in self._particles.values() if isinstance(p, Memoryon) and p.is_gravity_well()]

    def activate_particle(self, particle_id: str, strength: float = 1.0) -> None:
        if particle_id in self._particles:
            p = self._particles[particle_id]
            if isinstance(p, Memoryon):
                p.activate(strength)

    def decay_all(self) -> int:
        """Apply entropy decay to all particles. Returns dormant count."""
        dormant = 0
        for p in self._particles.values():
            if isinstance(p, Memoryon):
                p.decay()
                if p.is_dormant():
                    dormant += 1
        return dormant

    def resonate(self, query_embedding: np.ndarray, top_k: int = 10) -> List[Memoryon]:
        particles = super().resonate(query_embedding, top_k)
        # Activate resonant particles
        for p in particles:
            if isinstance(p, Memoryon):
                p.activate(0.5)
        return particles