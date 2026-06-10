"""
Cognitive Physics Engine — Spider Web Retrieval
================================================
Query creates a disturbance. Vibration propagates through the web.
Answer emerges from resonance.

Like a real spider web: the spider doesn't search — it feels.
"""

from __future__ import annotations

import math
from typing import Any, Dict, List, Optional, Tuple

import numpy as np

from core.physics import resonance_amplitude, FIELD_COUPLING_STRENGTH


class SpiderWebNode:
    """A node in the spider web retrieval graph."""

    def __init__(self, particle_id: str, embedding: np.ndarray,
                 content: str, mass: float = 0.5):
        self.particle_id = particle_id
        self.embedding = embedding
        self.content = content
        self.mass = mass
        self.neighbors: List[Tuple[str, float]] = []  # (particle_id, thread_strength)
        self.vibration: float = 0.0

    def add_neighbor(self, node_id: str, thread_strength: float) -> None:
        self.neighbors.append((node_id, thread_strength))

    def dampen(self, damping: float = 0.9) -> None:
        self.vibration *= damping


class SpiderWebRetrieval:
    """
    Spider web vibration retrieval.

    Structure:
    - Nodes = cognitive particles
    - Threads = semantic connections (weighted by resonance)
    - Query = vibration source
    - Retrieval = nodes with highest sustained vibration
    """

    def __init__(self, damping: float = 0.85, propagation_steps: int = 3):
        self.damping = damping
        self.propagation_steps = propagation_steps
        self._nodes: Dict[str, SpiderWebNode] = {}

    def add_node(self, particle_id: str, embedding: np.ndarray,
                 content: str, mass: float = 0.5) -> SpiderWebNode:
        node = SpiderWebNode(particle_id, embedding, content, mass)
        self._nodes[particle_id] = node
        self._weave_threads(node)
        return node

    def _weave_threads(self, new_node: SpiderWebNode,
                       max_threads: int = 8) -> None:
        """Connect new node to nearest neighbors (weave new threads)."""
        from core.physics import semantic_distance
        scored = []
        for nid, existing in self._nodes.items():
            if nid == new_node.particle_id:
                continue
            dist = semantic_distance(new_node.embedding, existing.embedding)
            strength = 1.0 - dist
            scored.append((strength, nid))
        scored.sort(reverse=True)

        for strength, nid in scored[:max_threads]:
            if strength > 0.3:
                new_node.add_neighbor(nid, strength)
                self._nodes[nid].add_neighbor(new_node.particle_id, strength)

    def query(self, query_embedding: np.ndarray,
              top_k: int = 10) -> List[Dict[str, Any]]:
        """
        Disturb the web with a query. Propagate vibrations. Return resonant nodes.
        """
        if not self._nodes:
            return []

        # Step 1: Compute initial vibrations from query
        from core.physics import semantic_distance
        for node in self._nodes.values():
            dist = semantic_distance(query_embedding, node.embedding)
            # Initial vibration: inverse distance × mass
            node.vibration = (1.0 - dist) * node.mass

        # Step 2: Propagate vibrations through threads
        for _ in range(self.propagation_steps):
            new_vibrations: Dict[str, float] = {}
            for nid, node in self._nodes.items():
                propagated = node.vibration * self.damping
                for neighbor_id, thread_strength in node.neighbors:
                    if neighbor_id in self._nodes:
                        contribution = propagated * thread_strength
                        new_vibrations[neighbor_id] = (
                            new_vibrations.get(neighbor_id, 0.0) + contribution
                        )
            for nid, contrib in new_vibrations.items():
                self._nodes[nid].vibration += contrib

        # Step 3: Dampen and collect top resonant nodes
        results = []
        for node in self._nodes.values():
            results.append({
                "particle_id": node.particle_id,
                "content": node.content[:100],
                "vibration": round(node.vibration, 6),
                "mass": round(node.mass, 4),
            })
            node.dampen()

        results.sort(key=lambda x: x["vibration"], reverse=True)
        return results[:top_k]

    def stats(self) -> Dict[str, Any]:
        total_threads = sum(len(n.neighbors) for n in self._nodes.values()) // 2
        return {
            "node_count": len(self._nodes),
            "thread_count": total_threads,
            "avg_degree": round(total_threads * 2 / max(1, len(self._nodes)), 2),
        }