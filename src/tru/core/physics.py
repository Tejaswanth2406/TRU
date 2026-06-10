"""
Cognitive Physics Engine — Physics Constants & Equations
=========================================================
Defines the mathematical substrate of the cognitive universe.
"""

from __future__ import annotations
import math
from dataclasses import dataclass
from typing import List, Tuple
import numpy as np


# ─── Universal Constants ──────────────────────────────────────────────────────

COGNITIVE_PLANCK = 6.626e-5          # Minimum quantum of cognitive action
CURIOSITY_CONSTANT = 1.618           # Golden ratio — drives exploration
ENTROPY_DECAY_RATE = 0.001           # Natural forgetting per time step
ENTANGLEMENT_THRESHOLD = 0.75        # Min resonance to form entanglement
GRAVITY_WELL_THRESHOLD = 0.90        # Min mass to become attractor
TUNNELING_PROBABILITY_BASE = 0.05    # Base probability of quantum tunneling
FIELD_COUPLING_STRENGTH = 0.42       # Inter-field interaction strength
SUPERPOSITION_COLLAPSE_THRESHOLD = 0.85  # Evidence level to collapse state
MAX_SIMULTANEOUS_PATHS = 16          # Path integral max concurrent paths
WORMHOLE_DISTANCE_THRESHOLD = 0.30   # Max semantic distance for wormhole


# ─── Quantum State ─────────────────────────────────────────────────────────────

@dataclass
class QuantumState:
    """
    A probabilistic superposition over possible knowledge states.

    Before observation, a concept exists as a distribution.
    Observation (e.g., MCP tool execution) collapses it.
    """
    states: List[Tuple[str, float]]  # [(label, probability), ...]
    collapsed: bool = False
    collapse_evidence: float = 0.0

    def __post_init__(self):
        total = sum(p for _, p in self.states)
        if not math.isclose(total, 1.0, rel_tol=1e-6):
            self.states = [(s, p / total) for s, p in self.states]

    def dominant(self) -> Tuple[str, float]:
        return max(self.states, key=lambda x: x[1])

    def entropy(self) -> float:
        return -sum(p * math.log2(p + 1e-12) for _, p in self.states)

    def collapse(self, evidence: float) -> str:
        """Collapse superposition given new evidence level."""
        self.collapse_evidence += evidence
        if self.collapse_evidence >= SUPERPOSITION_COLLAPSE_THRESHOLD:
            self.collapsed = True
        label, _ = self.dominant()
        return label

    def observe(self, observation_strength: float) -> "QuantumState":
        """MCP tool execution creates an observation event."""
        new_states = []
        dominant_label, dominant_p = self.dominant()
        for label, p in self.states:
            if label == dominant_label:
                new_p = p + (1.0 - p) * observation_strength
            else:
                new_p = p * (1.0 - observation_strength)
            new_states.append((label, new_p))
        # Renormalize
        total = sum(p for _, p in new_states)
        self.states = [(l, p / total) for l, p in new_states]
        self.collapse_evidence += observation_strength
        return self


# ─── Field Equations ──────────────────────────────────────────────────────────

def cognitive_gravity(mass_a: float, mass_b: float, distance: float) -> float:
    """
    Gravitational attraction between two cognitive objects.
    Large concepts (high mass) create gravity wells that attract nearby ideas.
    """
    if distance < 1e-9:
        return float("inf")
    return (COGNITIVE_PLANCK * mass_a * mass_b) / (distance ** 2)


def field_curvature(concept_mass: float, field_radius: float) -> float:
    """
    A heavy concept warps the cognitive field around it.
    Analogous to spacetime curvature in general relativity.
    """
    return concept_mass * math.exp(-field_radius / (concept_mass + 1e-9))


def resonance_amplitude(freq_a: float, freq_b: float, coupling: float) -> float:
    """
    Two cognitive objects resonate when their activation frequencies align.
    This models the spider-web vibration: query creates disturbance, resonance emerges.
    """
    delta = abs(freq_a - freq_b)
    return coupling * math.exp(-(delta ** 2) / (2 * (coupling + 1e-9) ** 2))


def tunneling_probability(distance: float, energy: float) -> float:
    """
    Quantum tunneling allows retrieval to jump across distant concepts.
    Higher particle energy → higher tunneling probability.
    """
    barrier = distance / (energy + 1e-9)
    return TUNNELING_PROBABILITY_BASE * math.exp(-barrier)


def curiosity_force(known_density: float, unknown_density: float, relevance: float) -> float:
    """
    Curiosity = tension at the boundary of known/unknown regions.
    Drives the system toward high uncertainty + high relevance zones.
    """
    uncertainty_gradient = abs(unknown_density - known_density)
    return uncertainty_gradient * relevance * CURIOSITY_CONSTANT


def entropy_decay(current_energy: float, age: float) -> float:
    """
    Unused memories lose energy over time.
    If energy → 0, the memory shrinks and may become dormant.
    """
    return current_energy * math.exp(-ENTROPY_DECAY_RATE * age)


def path_integral_weight(path_evidence: float, path_length: int) -> float:
    """
    Weight of a reasoning path in the path integral planner.
    Evidence accumulates; long paths with weak evidence fade.
    """
    return path_evidence / (math.log(path_length + 1) + 1e-9)


def entanglement_strength(co_activation_count: int, total_activations: int) -> float:
    """
    Two concepts become entangled when they co-activate frequently.
    Updating one shifts the probability field of the other.
    """
    if total_activations == 0:
        return 0.0
    return co_activation_count / total_activations


# ─── Vector Operations ────────────────────────────────────────────────────────

def semantic_distance(vec_a: np.ndarray, vec_b: np.ndarray) -> float:
    """Cosine distance between two semantic embedding vectors."""
    norm_a = np.linalg.norm(vec_a)
    norm_b = np.linalg.norm(vec_b)
    if norm_a < 1e-9 or norm_b < 1e-9:
        return 1.0
    return 1.0 - float(np.dot(vec_a, vec_b) / (norm_a * norm_b))


def field_perturbation(query_vec: np.ndarray, field_vecs: np.ndarray) -> np.ndarray:
    """
    A query perturbs the cognitive field.
    Returns perturbation magnitudes for each field vector.
    """
    distances = np.array([semantic_distance(query_vec, fv) for fv in field_vecs])
    perturbations = np.exp(-distances / (FIELD_COUPLING_STRENGTH + 1e-9))
    return perturbations / (perturbations.sum() + 1e-9)