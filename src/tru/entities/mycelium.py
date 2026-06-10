"""
Cognitive Physics Engine — Mycelium Retrieval
==============================================
Inspired by fungal mycelium networks.

Mycelium grows slowly toward nutrient-rich zones (relevant knowledge).
It shares resources (information) across the network.
New pathways form where information flows most frequently.

Unlike the spider web (vibration), mycelium uses chemical gradients:
  - High-frequency access = nutrient gradient
  - Growth follows gradients
  - Redundant pathways form naturally
"""

from __future__ import annotations

import math
import time
from typing import Any, Dict, List, Optional

import numpy as np


class MyceliumNode:
    def __init__(self, particle_id: str, embedding: np.ndarray,
                 content: str, nutrient: float = 0.5):
        self.particle_id = particle_id
        self.embedding = embedding
        self.content = content
        self.nutrient = nutrient          # Information richness
        self.nutrient_flux: float = 0.0   # Change in nutrient level
        self.hyphae: Dict[str, float] = {}  # neighbor_id → connection strength
        self.last_accessed: float = time.time()

    def absorb(self, amount: float) -> None:
        """Absorb nutrients (accessed frequently = nutrient rich)."""
        self.nutrient = min(1.0, self.nutrient + amount)
        self.nutrient_flux += amount
        self.last_accessed = time.time()

    def decay_nutrient(self, rate: float = 0.01) -> None:
        old = self.nutrient
        self.nutrient = max(0.0, self.nutrient - rate)
        self.nutrient_flux = self.nutrient - old


class MyceliumNetwork:
    """
    Mycelium-inspired retrieval network.

    The network grows toward information-rich zones.
    Pathways that carry frequent traffic become stronger.
    Unused pathways atrophy.
    """

    def __init__(self, growth_rate: float = 0.1, atrophy_rate: float = 0.02):
        self.growth_rate = growth_rate
        self.atrophy_rate = atrophy_rate
        self._nodes: Dict[str, MyceliumNode] = {}

    def grow(self, particle_id: str, embedding: np.ndarray,
             content: str, nutrient: float = 0.5) -> MyceliumNode:
        """Add a new node and grow hyphae toward nutrient-rich neighbors."""
        node = MyceliumNode(particle_id, embedding, content, nutrient)
        self._nodes[particle_id] = node
        self._extend_hyphae(node)
        return node

    def _extend_hyphae(self, node: MyceliumNode, max_connections: int = 6) -> None:
        """Grow hyphae toward nutrient-rich nearby nodes."""
        from core.physics import semantic_distance
        scored = []
        for nid, other in self._nodes.items():
            if nid == node.particle_id:
                continue
            dist = semantic_distance(node.embedding, other.embedding)
            # Growth prefers: close in semantic space + high nutrient
            growth_score = other.nutrient / (dist + 0.1)
            scored.append((growth_score, nid))
        scored.sort(reverse=True)

        for score, nid in scored[:max_connections]:
            strength = math.tanh(score * self.growth_rate)
            node.hyphae[nid] = strength
            self._nodes[nid].hyphae[node.particle_id] = strength

    def query(self, query_embedding: np.ndarray, top_k: int = 10) -> List[Dict[str, Any]]:
        """
        Find the most nutrient-rich nodes reachable from the query gradient.
        Uses gradient ascent through the nutrient field.
        """
        if not self._nodes:
            return []

        from core.physics import semantic_distance

        # Compute initial scores: proximity × nutrient
        scored = []
        for nid, node in self._nodes.items():
            dist = semantic_distance(query_embedding, node.embedding)
            score = node.nutrient / (dist + 0.1)
            scored.append((score, nid, node))

        scored.sort(reverse=True)

        # Absorb nutrients along path (simulates flow)
        results = []
        visited = set()
        frontier = scored[:top_k * 2]

        for score, nid, node in frontier:
            if nid in visited:
                continue
            visited.add(nid)
            node.absorb(0.05)  # Accessing this node feeds it

            # Follow hyphae to richer neighbors
            hypha_contributions = []
            for neighbor_id, strength in node.hyphae.items():
                if neighbor_id in self._nodes:
                    neighbor = self._nodes[neighbor_id]
                    hypha_contributions.append(neighbor.nutrient * strength)

            connected_richness = sum(hypha_contributions) / max(1, len(hypha_contributions))

            results.append({
                "particle_id": nid,
                "content": node.content[:100],
                "nutrient": round(node.nutrient, 4),
                "connected_richness": round(connected_richness, 4),
                "hyphae_count": len(node.hyphae),
                "score": round(score, 6),
            })

        # Strengthen heavily-used hyphae
        self._reinforce_hyphae(scored[:5])

        return sorted(results, key=lambda x: x["score"], reverse=True)[:top_k]

    def _reinforce_hyphae(self, top_nodes: list) -> None:
        for score, nid, node in top_nodes:
            for neighbor_id in node.hyphae:
                if neighbor_id in self._nodes:
                    node.hyphae[neighbor_id] = min(1.0, node.hyphae[neighbor_id] + 0.01)

    def atrophy(self) -> int:
        """Decay nutrient levels. Returns count of starved nodes."""
        starved = 0
        for node in self._nodes.values():
            node.decay_nutrient(self.atrophy_rate)
            if node.nutrient < 0.05:
                starved += 1
        return starved

    def stats(self) -> Dict[str, Any]:
        if not self._nodes:
            return {"nodes": 0, "total_hyphae": 0}
        nutrients = [n.nutrient for n in self._nodes.values()]
        total_hyphae = sum(len(n.hyphae) for n in self._nodes.values()) // 2
        return {
            "nodes": len(self._nodes),
            "total_hyphae": total_hyphae,
            "avg_nutrient": round(sum(nutrients) / len(nutrients), 4),
            "max_nutrient": round(max(nutrients), 4),
        }   