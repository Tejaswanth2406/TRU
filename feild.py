"""
Cognitive Physics Engine — CognitiveField Base Class
====================================================
All cognitive fields inherit from this base.

Fields continuously influence one another.
Queries perturb fields. Responses emerge through resonance.
"""

from __future__ import annotations
import time
import uuid
from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional
import numpy as np
from core.physics import field_perturbation, resonance_amplitude, FIELD_COUPLING_STRENGTH


class CognitiveField(ABC):
    """
    Abstract base for all cognitive fields.

    A field is not a database. It is a living medium through which
    cognitive objects interact, attract, repel, and resonate.
    """

    def __init__(self, name: str):
        self.field_id = str(uuid.uuid4())
        self.name = name
        self.created_at = time.time()
        self._particles: Dict[str, Any] = {}
        self._embeddings: Optional[np.ndarray] = None  # (N, D) matrix
        self._particle_ids: List[str] = []

    def add(self, particle: Any) -> None:
        """Add a particle to this field and update the embedding matrix."""
        self._particles[particle.particle_id] = particle
        self._particle_ids.append(particle.particle_id)
        self._rebuild_matrix()

    def remove(self, particle_id: str) -> None:
        if particle_id in self._particles:
            del self._particles[particle_id]
            self._particle_ids = [p for p in self._particle_ids if p != particle_id]
            self._rebuild_matrix()

    def _rebuild_matrix(self) -> None:
        if not self._particles:
            self._embeddings = None
            return
        vecs = []
        self._particle_ids = []
        for pid, p in self._particles.items():
            if hasattr(p, "embedding") and p.embedding is not None:
                vecs.append(p.embedding)
                self._particle_ids.append(pid)
        self._embeddings = np.array(vecs, dtype=np.float32) if vecs else None

    def perturb(self, query_embedding: np.ndarray) -> np.ndarray:
        """
        Query perturbs the field.
        Returns perturbation magnitudes for each particle.
        """
        if self._embeddings is None or len(self._embeddings) == 0:
            return np.array([])
        return field_perturbation(query_embedding, self._embeddings)

    def resonate(self, query_embedding: np.ndarray, top_k: int = 10) -> List[Any]:
        """
        Find particles that resonate with the query embedding.
        Returns top_k particles ordered by resonance amplitude.
        """
        if self._embeddings is None or len(self._embeddings) == 0:
            return []
        perturbations = self.perturb(query_embedding)
        top_indices = np.argsort(-perturbations)[:top_k]
        result = []
        for idx in top_indices:
            if idx < len(self._particle_ids):
                pid = self._particle_ids[idx]
                if pid in self._particles:
                    result.append(self._particles[pid])
        return result

    @abstractmethod
    def field_type(self) -> str:
        ...

    def stats(self) -> Dict[str, Any]:
        return {
            "field_id": self.field_id,
            "name": self.name,
            "type": self.field_type(),
            "particle_count": len(self._particles),
        }

    def __len__(self) -> int:
        return len(self._particles)

    def __repr__(self) -> str:
        return f"<{self.__class__.__name__} name={self.name} particles={len(self)}>"