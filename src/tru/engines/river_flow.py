"""
Cognitive Physics Engine — River Flow & Swarm Retrieval
========================================================

River Flow: Abstracts from specific facts to general principles.
  Fact → Theory → Model → Principle (knowledge conservation)
  
Swarm: Multiple agents explore in parallel, share discoveries.
"""

from __future__ import annotations

import random
import time
from typing import Any, Dict, List, Optional, Tuple

import numpy as np


# ─── River Flow ──────────────────────────────────────────────────────────────

class RiverNode:
    """A node in the river abstraction hierarchy."""

    LEVELS = ["fact", "observation", "theory", "model", "principle"]

    def __init__(self, particle_id: str, embedding: np.ndarray,
                 content: str, level: str = "fact"):
        self.particle_id = particle_id
        self.embedding = embedding
        self.content = content
        self.level = level
        self.level_idx = self.LEVELS.index(level) if level in self.LEVELS else 0
        self.tributaries: List[str] = []   # Lower-level inputs
        self.downstream: Optional[str] = None  # Higher-level abstraction


class RiverFlowRetrieval:
    """
    River-flow abstraction: knowledge flows from specific facts upstream
    toward more abstract principles downstream.

    A query at any level receives results from that level and below,
    then optionally flows upward toward generalizations.
    """

    def __init__(self):
        self._nodes: Dict[str, RiverNode] = {}
        self._by_level: Dict[str, List[str]] = {l: [] for l in RiverNode.LEVELS}

    def add(self, particle_id: str, embedding: np.ndarray,
            content: str, level: str = "fact") -> RiverNode:
        node = RiverNode(particle_id, embedding, content, level)
        self._nodes[particle_id] = node
        self._by_level[level].append(particle_id)
        self._connect_tributaries(node)
        return node

    def _connect_tributaries(self, node: RiverNode) -> None:
        """Find lower-level nodes that feed into this one."""
        from core.physics import semantic_distance
        if node.level_idx == 0:
            return
        lower_level = RiverNode.LEVELS[node.level_idx - 1]
        for nid in self._by_level[lower_level]:
            lower = self._nodes[nid]
            dist = semantic_distance(node.embedding, lower.embedding)
            if dist < 0.4:
                node.tributaries.append(nid)
                lower.downstream = node.particle_id

    def query(self, query_embedding: np.ndarray,
              level: str = "fact", flow_up: bool = True,
              top_k: int = 10) -> List[Dict[str, Any]]:
        """
        Find relevant nodes at the specified level.
        If flow_up=True, also return higher-level abstractions.
        """
        from core.physics import semantic_distance

        results = []
        levels_to_search = RiverNode.LEVELS[RiverNode.LEVELS.index(level):]

        for search_level in levels_to_search:
            if not flow_up and search_level != level:
                break
            for nid in self._by_level[search_level]:
                node = self._nodes[nid]
                dist = semantic_distance(query_embedding, node.embedding)
                results.append({
                    "particle_id": nid,
                    "content": node.content[:100],
                    "level": node.level,
                    "level_idx": node.level_idx,
                    "distance": round(dist, 6),
                    "tributary_count": len(node.tributaries),
                })

        results.sort(key=lambda x: x["distance"])
        return results[:top_k]

    def stats(self) -> Dict[str, Any]:
        return {level: len(ids) for level, ids in self._by_level.items()}


# ─── Swarm Retrieval ──────────────────────────────────────────────────────────

class SwarmAgent:
    """A single explorer agent in the swarm."""

    def __init__(self, agent_id: int, start_embedding: np.ndarray):
        self.agent_id = agent_id
        self.position = start_embedding.copy()
        self.visited: List[str] = []
        self.best_finds: List[Tuple[float, str]] = []  # (score, particle_id)
        self.pheromone_trail: Dict[str, float] = {}

    def deposit_pheromone(self, particle_id: str, strength: float) -> None:
        self.pheromone_trail[particle_id] = (
            self.pheromone_trail.get(particle_id, 0.0) + strength
        )


class SwarmRetrieval:
    """
    Swarm-intelligence retrieval.

    Multiple agents explore the cognitive field simultaneously.
    They deposit pheromones on valuable discoveries.
    Other agents follow pheromone trails.
    Emergent: the most valuable nodes get reinforced by collective intelligence.
    """

    def __init__(self, n_agents: int = 8, evaporation_rate: float = 0.1):
        self.n_agents = n_agents
        self.evaporation_rate = evaporation_rate
        self._nodes: Dict[str, Dict[str, Any]] = {}
        self._pheromone_map: Dict[str, float] = {}

    def add(self, particle_id: str, embedding: np.ndarray,
            content: str, value: float = 0.5) -> None:
        self._nodes[particle_id] = {
            "embedding": embedding,
            "content": content,
            "value": value,
        }
        self._pheromone_map[particle_id] = 0.0

    def query(self, query_embedding: np.ndarray, top_k: int = 10) -> List[Dict[str, Any]]:
        """
        Deploy swarm of agents. Each explores and deposits pheromones.
        Aggregate discoveries weighted by pheromone density.
        """
        if not self._nodes:
            return []

        from core.physics import semantic_distance

        # Deploy agents
        agents = [SwarmAgent(i, query_embedding) for i in range(self.n_agents)]

        # Each agent explores
        for agent in agents:
            # Find candidates based on current position + pheromone bias
            candidates = []
            for nid, node_data in self._nodes.items():
                dist = semantic_distance(agent.position, node_data["embedding"])
                pheromone_bonus = self._pheromone_map.get(nid, 0.0)
                score = (1.0 - dist) * node_data["value"] + pheromone_bonus * 0.3
                candidates.append((score, nid, node_data))

            # Agent visits top candidates
            candidates.sort(reverse=True)
            for score, nid, node_data in candidates[:5]:
                if nid not in agent.visited:
                    agent.visited.append(nid)
                    agent.best_finds.append((score, nid))
                    pheromone_strength = score * node_data["value"]
                    agent.deposit_pheromone(nid, pheromone_strength)

        # Aggregate pheromone trails across all agents
        for agent in agents:
            for nid, strength in agent.pheromone_trail.items():
                self._pheromone_map[nid] = self._pheromone_map.get(nid, 0.0) + strength

        # Evaporate pheromones
        for nid in self._pheromone_map:
            self._pheromone_map[nid] *= (1.0 - self.evaporation_rate)

        # Return top nodes by combined score + pheromone
        results = []
        for nid, node_data in self._nodes.items():
            dist = semantic_distance(query_embedding, node_data["embedding"])
            combined_score = (1.0 - dist) + self._pheromone_map.get(nid, 0.0)
            results.append({
                "particle_id": nid,
                "content": node_data["content"][:100],
                "value": round(node_data["value"], 4),
                "pheromone": round(self._pheromone_map.get(nid, 0.0), 6),
                "combined_score": round(combined_score, 6),
            })

        results.sort(key=lambda x: x["combined_score"], reverse=True)
        return results[:top_k]

    def stats(self) -> Dict[str, Any]:
        total_pheromone = sum(self._pheromone_map.values())
        return {
            "node_count": len(self._nodes),
            "n_agents": self.n_agents,
            "total_pheromone": round(total_pheromone, 4),
        }