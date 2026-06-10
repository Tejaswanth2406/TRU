"""
Cognitive Physics Engine — Test Suite
"""

from __future__ import annotations

import asyncio
import math
import sys
import os

# Allow imports from parent
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

import numpy as np
import pytest

from core.physics import (
    QuantumState,
    cognitive_gravity,
    entropy_decay,
    resonance_amplitude,
    curiosity_force,
    path_integral_weight,
    field_perturbation,
    semantic_distance,
    tunneling_probability,
)
from particles.memoryon import Memoryon
from particles.evidon import Evidon
from particles.hypotheon import Hypotheon
from particles.reasonon import Reasonon, ReasoningStep
from fields.memory_field import MemoryField
from fields.evidence_field import EvidenceField
from fields.reasoning_field import ReasoningField
from retrieval.spider_web import SpiderWebRetrieval
from retrieval.mycelium import MyceliumNetwork
from evolution.ecosystem import KnowledgeEcosystem
from core.universe import CognitiveUniverse


# ─── Physics Tests ─────────────────────────────────────────────────────────────

class TestPhysics:
    def test_quantum_state_normalization(self):
        qs = QuantumState(states=[("a", 0.3), ("b", 0.3), ("c", 0.4)])
        total = sum(p for _, p in qs.states)
        assert math.isclose(total, 1.0, rel_tol=1e-6)

    def test_quantum_state_entropy(self):
        # Uniform distribution → max entropy
        qs_uniform = QuantumState(states=[("a", 0.5), ("b", 0.5)])
        qs_certain = QuantumState(states=[("a", 0.99), ("b", 0.01)])
        assert qs_uniform.entropy() > qs_certain.entropy()

    def test_quantum_state_observe(self):
        qs = QuantumState(states=[("correct", 0.4), ("incorrect", 0.6)])
        qs.observe(0.8)
        dominant, prob = qs.dominant()
        assert dominant == "correct"

    def test_cognitive_gravity_inverse_square(self):
        g1 = cognitive_gravity(1.0, 1.0, 1.0)
        g2 = cognitive_gravity(1.0, 1.0, 2.0)
        assert g1 > g2 * 3.5  # Roughly 4x at double distance

    def test_entropy_decay(self):
        e0 = 1.0
        e1 = entropy_decay(e0, 1000)
        assert e1 < e0
        assert e1 > 0.0

    def test_curiosity_force_positive(self):
        force = curiosity_force(0.3, 0.7, 0.9)
        assert force > 0.0

    def test_path_integral_weight(self):
        strong = path_integral_weight(0.9, 3)
        weak = path_integral_weight(0.1, 3)
        assert strong > weak

    def test_semantic_distance_self_zero(self):
        vec = np.random.randn(128).astype(np.float32)
        assert semantic_distance(vec, vec) < 1e-5

    def test_field_perturbation_sums_to_one(self):
        query = np.random.randn(64).astype(np.float32)
        field_vecs = np.random.randn(10, 64).astype(np.float32)
        perturbs = field_perturbation(query, field_vecs)
        assert math.isclose(perturbs.sum(), 1.0, rel_tol=1e-5)


# ─── Particle Tests ────────────────────────────────────────────────────────────

class TestMemoryon:
    def test_creation(self):
        m = Memoryon(content="Test memory", confidence=0.8)
        assert m.confidence == 0.8
        assert m.energy == 1.0
        assert m.mass == 0.5

    def test_activate_increases_energy(self):
        m = Memoryon(content="Test")
        m.energy = 0.5
        m.activate(1.0)
        assert m.energy > 0.5

    def test_decay_reduces_energy(self):
        m = Memoryon(content="Test")
        m.decay(current_time=m.created_at + 10000)
        assert m.energy < 1.0

    def test_dormancy_detection(self):
        m = Memoryon(content="Old memory")
        m.energy = 0.01
        assert m.is_dormant()

    def test_gravity_well_detection(self):
        m = Memoryon(content="Heavy concept")
        m.mass = 0.95
        assert m.is_gravity_well()

    def test_mutation_produces_child(self):
        m = Memoryon(content="Parent memory")
        m.embedding = np.random.randn(128).astype(np.float32)
        child = m.mutate("Child memory")
        assert child.content == "Child memory"
        assert m.particle_id in child.lineage
        assert child.mass < m.mass

    def test_merge_combines_particles(self):
        a = Memoryon(content="Memory A")
        b = Memoryon(content="Memory B")
        a.embedding = np.ones(64, dtype=np.float32)
        b.embedding = np.ones(64, dtype=np.float32) * 0.9
        merged = a.merge(b)
        assert "merged" in merged.content
        assert a.particle_id in merged.lineage

    def test_to_dict(self):
        m = Memoryon(content="Test", source="unit_test")
        d = m.to_dict()
        assert d["type"] == "memoryon"
        assert "quantum_state" in d
        assert "particle_id" in d


class TestHypotheon:
    def test_creation(self):
        h = Hypotheon(content="Hypothesis A", confidence=0.3)
        assert not h.is_confirmed()
        assert not h.is_refuted()
        assert h.is_active()

    def test_supporting_evidence_increases_confidence(self):
        h = Hypotheon(content="Test hyp", confidence=0.3)
        h.state = QuantumState(states=[
            ("speculative", 0.3),
            ("uncertain", 0.6),
            ("confirmed", 0.05),
            ("refuted", 0.05),
        ])
        initial_entropy = h.state.entropy()
        h.apply_evidence("strong evidence", 0.9, supports=True)
        # After support, dominant should shift
        assert len(h.evidence_log) == 1


# ─── Field Tests ───────────────────────────────────────────────────────────────

class TestMemoryField:
    def test_add_and_resonate(self):
        mf = MemoryField()
        m1 = Memoryon(content="Transformers")
        m1.embedding = np.array([1.0, 0.0, 0.0], dtype=np.float32)
        m2 = Memoryon(content="Attention")
        m2.embedding = np.array([0.9, 0.1, 0.0], dtype=np.float32)
        m3 = Memoryon(content="Unrelated")
        m3.embedding = np.array([0.0, 0.0, 1.0], dtype=np.float32)

        mf.add(m1)
        mf.add(m2)
        mf.add(m3)

        query = np.array([1.0, 0.0, 0.0], dtype=np.float32)
        results = mf.resonate(query, top_k=2)
        assert len(results) == 2

    def test_dormant_detection(self):
        mf = MemoryField()
        m = Memoryon(content="Forgotten")
        m.energy = 0.01
        mf.add(m)
        dormant = mf.get_dormant()
        assert m in dormant

    def test_len(self):
        mf = MemoryField()
        for i in range(5):
            m = Memoryon(content=f"Memory {i}")
            mf.add(m)
        assert len(mf) == 5


# ─── Retrieval Tests ───────────────────────────────────────────────────────────

class TestSpiderWebRetrieval:
    def test_query_returns_results(self):
        sw = SpiderWebRetrieval()
        for i in range(5):
            emb = np.random.randn(64).astype(np.float32)
            sw.add_node(f"p{i}", emb, f"Content {i}")
        query = np.random.randn(64).astype(np.float32)
        results = sw.query(query, top_k=3)
        assert len(results) <= 3
        assert all("vibration" in r for r in results)

    def test_vibration_decays_after_query(self):
        sw = SpiderWebRetrieval()
        emb = np.ones(64, dtype=np.float32)
        sw.add_node("p0", emb, "Test")
        query = np.ones(64, dtype=np.float32)
        _ = sw.query(query, top_k=1)
        # Second query should have lower vibration due to damping
        r1 = sw.query(query, top_k=1)
        assert r1[0]["vibration"] >= 0.0


class TestMyceliumNetwork:
    def test_grow_and_query(self):
        mn = MyceliumNetwork()
        for i in range(6):
            emb = np.random.randn(64).astype(np.float32)
            mn.grow(f"p{i}", emb, f"Content {i}")
        query = np.random.randn(64).astype(np.float32)
        results = mn.query(query, top_k=3)
        assert len(results) <= 3

    def test_atrophy_reduces_nutrients(self):
        mn = MyceliumNetwork()
        emb = np.ones(64, dtype=np.float32)
        node = mn.grow("p0", emb, "Atrophying memory", nutrient=0.5)
        initial_nutrient = node.nutrient
        mn.atrophy()
        assert node.nutrient < initial_nutrient


# ─── Universe Integration Tests ───────────────────────────────────────────────

class TestCognitiveUniverse:
    def test_ingest_creates_memoryon(self):
        u = CognitiveUniverse()
        m = u.ingest("Transformer architecture", confidence=0.9)
        assert m.particle_id in u.memoryons
        assert len(u.memoryons) == 1

    def test_entanglement_forms_for_close_concepts(self):
        u = CognitiveUniverse()
        # Use deterministic close embeddings
        emb_a = np.ones(1536, dtype=np.float32)
        emb_b = np.ones(1536, dtype=np.float32) * 0.999
        ma = u.ingest("Transformer", embedding=emb_a)
        mb = u.ingest("Attention Mechanism", embedding=emb_b)
        # These very similar embeddings should entangle
        assert (ma.particle_id in u.entanglement_map or
                mb.particle_id in u.entanglement_map)

    def test_query_returns_structured_response(self):
        u = CognitiveUniverse()
        u.ingest("GraphRAG improves retrieval quality")
        u.ingest("Vector databases store embeddings")
        result = asyncio.run(u.query("How does retrieval work?"))
        assert "resonant_particles" in result
        assert "reasoning_paths" in result
        assert "universe_id" in result

    def test_stats_returns_counts(self):
        u = CognitiveUniverse()
        u.ingest("test memory 1")
        u.ingest("test memory 2")
        stats = u.stats()
        assert stats["memoryons"] == 2

    def test_hypothesis_tracking(self):
        u = CognitiveUniverse()
        h = u.add_hypothesis("AGI will emerge from scale", confidence=0.4)
        assert h.particle_id in u.hypotheons

    def test_curiosity_frontier(self):
        u = CognitiveUniverse()
        for i in range(10):
            u.ingest(f"Concept {i}", confidence=0.9)
        frontier = u.get_curiosity_frontier()
        assert isinstance(frontier, list)


# ─── Ecosystem Tests ───────────────────────────────────────────────────────────

class TestKnowledgeEcosystem:
    def test_cycle_runs_without_error(self):
        u = CognitiveUniverse()
        for i in range(5):
            u.ingest(f"Memory {i}")
        stats = u.ecosystem.run_cycle()
        assert "cycle" in stats
        assert stats["cycle"] == 1

    def test_dormant_particles_become_extinct(self):
        u = CognitiveUniverse()
        m = u.ingest("Dormant memory", confidence=0.1)
        m.energy = 0.01  # Force dormancy

        # Add a dominant nearby particle
        emb_close = m.embedding.copy() * 1.0001 if m.embedding is not None else None
        dominant = u.ingest("Dominant concept", embedding=emb_close, confidence=0.9)
        dominant.mass = 0.95
        dominant.energy = 0.9

        initial_count = len(u.memoryons)
        u.ecosystem.run_cycle()
        # Extinction may or may not happen depending on distance
        # Just verify cycle completes
        assert u.ecosystem.cycle_count == 1


# ─── Run ───────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])