"""
Cognitive Physics Engine — Intent Field
========================================
Tracks the current intent/goal state of the cognitive universe.
"""

from __future__ import annotations
import time
from typing import Any, Dict, List, Optional
import numpy as np
from core.field import CognitiveField


class IntentField(CognitiveField):
    def __init__(self):
        super().__init__("intent_field")
        self.current_intent: Optional[str] = None
        self.intent_embedding: Optional[np.ndarray] = None
        self.intent_history: List[Dict[str, Any]] = []

    def field_type(self) -> str:
        return "intent"

    def set_intent(self, query: str, embedding: np.ndarray) -> None:
        self.current_intent = query
        self.intent_embedding = embedding
        self.intent_history.append({
            "query": query[:120],
            "timestamp": time.time(),
        })
        if len(self.intent_history) > 100:
            self.intent_history = self.intent_history[-50:]

    def intent_alignment(self, embedding: np.ndarray) -> float:
        if self.intent_embedding is None:
            return 0.0
        from core.physics import semantic_distance
        return 1.0 - semantic_distance(self.intent_embedding, embedding)