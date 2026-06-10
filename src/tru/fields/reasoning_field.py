"""
Cognitive Physics Engine — Reasoning Field
===========================================
Implements the path integral planner.

Multiple reasoning paths coexist simultaneously.
Weak paths fade. Strong paths reinforce.
"""

from __future__ import annotations

import asyncio
import uuid
from typing import Any, Dict, List

import numpy as np

from core.field import CognitiveField
from particles.memoryon import Memoryon
from particles.reasonon import Reasonon
from core.physics import MAX_SIMULTANEOUS_PATHS


class ReasoningField(CognitiveField):
    def __init__(self):
        super().__init__("reasoning_field")
        self._active_paths: Dict[str, Reasonon] = {}

    def field_type(self) -> str:
        return "reasoning"

    async def path_integral(self, query: str, resonant_particles: List[Memoryon],
                             n_paths: int = 4) -> List[Reasonon]:
        """
        Run n_paths reasoning paths simultaneously.
        Each path constructs a chain through the resonant particles.
        Returns paths sorted by weight (strongest first).
        """
        n_paths = min(n_paths, MAX_SIMULTANEOUS_PATHS, max(1, len(resonant_particles)))
        paths = []

        for i in range(n_paths):
            path = Reasonon(query=query)
            # Each path uses a different subset of resonant particles
            subset = resonant_particles[i::n_paths]
            for j, particle in enumerate(subset[:5]):
                evidence = particle.confidence * (1.0 - 0.1 * j)
                path.add_step(
                    content=f"Path {i+1}, Step {j+1}: {particle.content[:80]}",
                    particle_ids=[particle.particle_id],
                    evidence_strength=evidence,
                )
            # Generate a conclusion for this path
            if path.steps:
                top_step = max(path.steps, key=lambda s: s.confidence)
                path.conclude(f"[Path {i+1}] {top_step.content[:100]}")

            paths.append(path)
            self._active_paths[path.particle_id] = path

        # Fade weak paths
        for path in paths:
            if path.weight() < 0.1:
                path.fade()

        return sorted(paths, key=lambda p: p.weight(), reverse=True)

    def prune_faded_paths(self) -> int:
        before = len(self._active_paths)
        self._active_paths = {k: v for k, v in self._active_paths.items() if v.active}
        return before - len(self._active_paths)