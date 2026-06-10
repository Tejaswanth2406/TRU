"""
Cognitive Physics Engine — MCP Brane
======================================
MCP servers are not tools. They are information branes.

In string theory, branes are higher-dimensional objects
through which strings (context) are attached.

Each MCP brane is a sensory organ of the cognitive universe.
"""

from __future__ import annotations

import asyncio
import time
import uuid
from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional


class InfoBrane(ABC):
    """
    Abstract base for all MCP branes.

    Branes are connected through dynamic context strings.
    A context string stores: trust, frequency, uncertainty,
    latency, historical success, semantic resonance.
    """

    def __init__(self, name: str, sensory_role: str = "general_sense"):
        self.brane_id = str(uuid.uuid4())
        self.name = name
        self.sensory_role = sensory_role
        self.created_at = time.time()
        self.activation_count = 0
        self.success_count = 0
        self.total_latency_ms = 0.0
        self.context_strings: List["ContextString"] = []

    @abstractmethod
    async def sense(self, query: str, **kwargs) -> Dict[str, Any]:
        """
        Primary sensing method. Returns evidence from the external world.
        This creates an Evidon when called.
        """
        ...

    async def activate(self, query: str, **kwargs) -> Dict[str, Any]:
        """
        Wrapped activation: records timing, updates context strings.
        """
        t0 = time.perf_counter()
        self.activation_count += 1
        try:
            result = await self.sense(query, **kwargs)
            latency_ms = (time.perf_counter() - t0) * 1000
            self.total_latency_ms += latency_ms
            self.success_count += 1
            self._update_strings(success=True, latency_ms=latency_ms)
            result["_brane_meta"] = {
                "brane_id": self.brane_id,
                "name": self.name,
                "latency_ms": round(latency_ms, 2),
                "success": True,
            }
            return result
        except Exception as e:
            latency_ms = (time.perf_counter() - t0) * 1000
            self._update_strings(success=False, latency_ms=latency_ms)
            return {
                "error": str(e),
                "_brane_meta": {
                    "brane_id": self.brane_id,
                    "name": self.name,
                    "latency_ms": round(latency_ms, 2),
                    "success": False,
                },
            }

    def _update_strings(self, success: bool, latency_ms: float) -> None:
        for cs in self.context_strings:
            cs.record_interaction(success, latency_ms)

    def trust_score(self) -> float:
        if self.activation_count == 0:
            return 0.8  # Prior trust
        return self.success_count / self.activation_count

    def avg_latency(self) -> float:
        if self.activation_count == 0:
            return 0.0
        return self.total_latency_ms / self.activation_count

    def to_dict(self) -> Dict[str, Any]:
        return {
            "brane_id": self.brane_id,
            "name": self.name,
            "sensory_role": self.sensory_role,
            "activation_count": self.activation_count,
            "trust_score": round(self.trust_score(), 4),
            "avg_latency_ms": round(self.avg_latency(), 2),
            "uptime_seconds": round(time.time() - self.created_at, 1),
        }


class ContextString:
    """
    A dynamic connection between two branes or between a brane and a concept.

    Unlike static edges, context strings evolve continuously:
    - Strengthen with successful co-activations
    - Weaken with failures or disuse
    - Carry semantic resonance scores
    """

    def __init__(self, endpoint_a: str, endpoint_b: str):
        self.string_id = str(uuid.uuid4())
        self.endpoint_a = endpoint_a
        self.endpoint_b = endpoint_b
        self.trust: float = 0.5
        self.frequency: int = 0
        self.uncertainty: float = 0.5
        self.avg_latency_ms: float = 0.0
        self.historical_success: float = 0.5
        self.semantic_resonance: float = 0.5
        self.created_at = time.time()
        self._success_window: List[bool] = []

    def record_interaction(self, success: bool, latency_ms: float = 0.0) -> None:
        self.frequency += 1
        self._success_window.append(success)
        if len(self._success_window) > 50:
            self._success_window = self._success_window[-50:]

        self.historical_success = sum(self._success_window) / len(self._success_window)
        alpha = 0.15
        self.avg_latency_ms = (1 - alpha) * self.avg_latency_ms + alpha * latency_ms

        if success:
            self.trust = min(1.0, self.trust + 0.03)
            self.uncertainty = max(0.0, self.uncertainty - 0.02)
        else:
            self.trust = max(0.0, self.trust - 0.07)
            self.uncertainty = min(1.0, self.uncertainty + 0.04)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "string_id": self.string_id[:8],
            "endpoints": [self.endpoint_a, self.endpoint_b],
            "trust": round(self.trust, 4),
            "frequency": self.frequency,
            "uncertainty": round(self.uncertainty, 4),
            "avg_latency_ms": round(self.avg_latency_ms, 2),
            "historical_success": round(self.historical_success, 4),
            "semantic_resonance": round(self.semantic_resonance, 4),
        }


# ─── Stub Branes for Testing ─────────────────────────────────────────────────

class ArXivBrane(InfoBrane):
    """Vision brane — scans scientific literature."""

    def __init__(self):
        super().__init__("arxiv", sensory_role="vision")

    async def sense(self, query: str, **kwargs) -> Dict[str, Any]:
        # In production: connect to ArXiv API
        await asyncio.sleep(0.01)  # Simulate network
        return {
            "source": "arxiv",
            "query": query,
            "results": [
                {"title": f"[Stub] Paper on {query[:30]}", "relevance": 0.85},
            ],
        }


class GitHubBrane(InfoBrane):
    """Motor cortex brane — executes and modifies code."""

    def __init__(self):
        super().__init__("github", sensory_role="motor_cortex")

    async def sense(self, query: str, **kwargs) -> Dict[str, Any]:
        await asyncio.sleep(0.01)
        return {
            "source": "github",
            "query": query,
            "results": [
                {"repo": f"[Stub] Repo for {query[:30]}", "stars": 0},
            ],
        }


class DatabaseBrane(InfoBrane):
    """Long-term memory brane — persistent structured storage."""

    def __init__(self):
        super().__init__("database", sensory_role="long_term_memory")

    async def sense(self, query: str, **kwargs) -> Dict[str, Any]:
        await asyncio.sleep(0.005)
        return {
            "source": "database",
            "query": query,
            "results": [],
        }