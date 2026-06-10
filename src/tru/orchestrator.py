"""
Cognitive Physics Engine — Cognitive Orchestrator
===================================================
The orchestrator is not a workflow engine.
It is the brain of the cognitive universe.

It decides which branes to activate based on:
  - Current intent field
  - Curiosity force
  - Trust scores of context strings
  - Quantum state uncertainty levels
"""

from __future__ import annotations

import asyncio
import logging
import time
from typing import Any, Dict, List, Optional

from mcp.brane import InfoBrane, ContextString

logger = logging.getLogger(__name__)


class CognitiveOrchestrator:
    """
    Brain of the cognitive universe.

    Responsibilities:
    - Decide which branes to activate
    - Manage observation event flow
    - Maintain context strings between branes
    - Route evidence back to the universe
    """

    def __init__(self, universe: Any):
        self.universe = universe
        self._branes: Dict[str, InfoBrane] = {}
        self._context_strings: Dict[str, ContextString] = {}
        self._activation_log: List[Dict[str, Any]] = []

    def register_brane(self, brane: InfoBrane) -> None:
        self._branes[brane.name] = brane
        # Create context strings to all existing branes
        for existing_name, existing_brane in self._branes.items():
            if existing_name != brane.name:
                cs = ContextString(brane.name, existing_name)
                key = f"{brane.name}::{existing_name}"
                self._context_strings[key] = cs
                brane.context_strings.append(cs)
        logger.info("Brane registered: %s (%s)", brane.name, brane.sensory_role)

    async def sense(self, query: str, intent: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        Activate appropriate branes for the query.
        Returns list of evidence dicts (will become Evidons).
        """
        if not self._branes:
            return []

        selected = self._select_branes(query, intent)
        logger.info("Activating branes: %s", [b.name for b in selected])

        # Activate selected branes concurrently
        tasks = [brane.activate(query) for brane in selected]
        results = await asyncio.gather(*tasks, return_exceptions=True)

        evidence_list = []
        for brane, result in zip(selected, results):
            if isinstance(result, Exception):
                logger.warning("Brane %s error: %s", brane.name, result)
                continue
            if result.get("_brane_meta", {}).get("success", False):
                # Ingest evidence into the universe
                evidon = self.universe.add_evidence(
                    content=str(result.get("results", result))[:500],
                    source_brane=brane.name,
                )
                evidence_list.append({
                    "evidon_id": evidon.particle_id,
                    "brane": brane.name,
                    "content": evidon.content[:200],
                    "latency_ms": result["_brane_meta"]["latency_ms"],
                })
                self._activation_log.append({
                    "brane": brane.name,
                    "query": query[:80],
                    "success": True,
                    "timestamp": time.time(),
                })

        return evidence_list

    def _select_branes(self, query: str, intent: Optional[str] = None,
                        max_branes: int = 3) -> List[InfoBrane]:
        """
        Select which branes to activate.
        Prioritizes high-trust branes that match the query intent.
        """
        query_lower = query.lower()
        intent_lower = (intent or "").lower()
        scored = []

        for name, brane in self._branes.items():
            score = brane.trust_score()
            # Boost if brane name appears in query
            if name.lower() in query_lower or name.lower() in intent_lower:
                score += 0.3
            # Penalize slow branes slightly
            avg_lat = brane.avg_latency()
            if avg_lat > 1000:
                score -= 0.1
            scored.append((score, brane))

        scored.sort(reverse=True, key=lambda x: x[0])
        return [b for _, b in scored[:max_branes]]

    def orchestrator_stats(self) -> Dict[str, Any]:
        return {
            "registered_branes": len(self._branes),
            "context_strings": len(self._context_strings),
            "total_activations": len(self._activation_log),
            "branes": [b.to_dict() for b in self._branes.values()],
        }