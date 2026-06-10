"""
Cognitive Physics Engine — Tool Field
=======================================
MCP branes are not tools. They are sensory organs.

ArXiv MCP      → Vision
GitHub MCP     → Motor Cortex  
Database MCP   → Long-Term Memory
Browser MCP    → Perception
Simulation MCP → Imagination
"""

from __future__ import annotations

import time
from typing import Any, Dict, List, Optional

from core.field import CognitiveField


BRANE_ROLES = {
    "arxiv": "vision",
    "github": "motor_cortex",
    "database": "long_term_memory",
    "browser": "perception",
    "simulation": "imagination",
    "filesystem": "touch",
    "email": "communication",
    "calendar": "temporal_sense",
}


class ToolField(CognitiveField):
    """
    The tool field manages registered MCP branes and their context strings.
    """

    def __init__(self):
        super().__init__("tool_field")
        self._branes: Dict[str, Any] = {}
        self._context_strings: Dict[str, "ContextString"] = {}

    def field_type(self) -> str:
        return "tool"

    def register(self, name: str, brane: Any) -> None:
        self._branes[name] = brane
        role = BRANE_ROLES.get(name.lower().split("_")[0], "general_sense")
        self._context_strings[name] = ContextString(brane_name=name, role=role)

    def get_brane(self, name: str) -> Optional[Any]:
        return self._branes.get(name)

    def update_context_string(self, brane_name: str, success: bool,
                               latency_ms: float) -> None:
        cs = self._context_strings.get(brane_name)
        if cs:
            cs.record_interaction(success, latency_ms)

    def best_brane_for(self, intent: str) -> Optional[str]:
        """Return the brane best suited for a given intent keyword."""
        intent_lower = intent.lower()
        for brane_name in self._branes:
            if any(kw in intent_lower for kw in brane_name.lower().split("_")):
                return brane_name
        # Fall back to highest-trust brane
        if self._context_strings:
            return max(self._context_strings, key=lambda k: self._context_strings[k].trust)
        return None

    def field_stats(self) -> List[Dict[str, Any]]:
        return [cs.to_dict() for cs in self._context_strings.values()]


class ContextString:
    """
    A dynamic context string connecting two cognitive objects (or a brane).

    Stores: trust, frequency, uncertainty, latency, historical success,
    semantic resonance.
    """

    def __init__(self, brane_name: str, role: str):
        self.brane_name = brane_name
        self.role = role
        self.trust: float = 0.8
        self.frequency: int = 0
        self.uncertainty: float = 0.2
        self.avg_latency_ms: float = 0.0
        self.success_count: int = 0
        self.fail_count: int = 0
        self.created_at: float = time.time()

    def record_interaction(self, success: bool, latency_ms: float) -> None:
        self.frequency += 1
        alpha = 0.1  # exponential moving average
        self.avg_latency_ms = (1 - alpha) * self.avg_latency_ms + alpha * latency_ms
        if success:
            self.success_count += 1
            self.trust = min(1.0, self.trust + 0.02)
            self.uncertainty = max(0.0, self.uncertainty - 0.01)
        else:
            self.fail_count += 1
            self.trust = max(0.0, self.trust - 0.05)
            self.uncertainty = min(1.0, self.uncertainty + 0.05)

    def to_dict(self) -> Dict[str, Any]:
        total = self.success_count + self.fail_count
        return {
            "brane_name": self.brane_name,
            "role": self.role,
            "trust": round(self.trust, 4),
            "frequency": self.frequency,
            "uncertainty": round(self.uncertainty, 4),
            "avg_latency_ms": round(self.avg_latency_ms, 2),
            "success_rate": round(self.success_count / max(1, total), 4),
        }