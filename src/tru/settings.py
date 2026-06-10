"""
Cognitive Physics Engine — REST API
=====================================
FastAPI application exposing the cognitive universe over HTTP.
"""

from __future__ import annotations

import asyncio
import logging
from contextlib import asynccontextmanager
from typing import Any, Dict, List, Optional

from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from core.universe import CognitiveUniverse
from mcp.brane import ArXivBrane, GitHubBrane, DatabaseBrane
from mcp.orchestrator import CognitiveOrchestrator

logger = logging.getLogger(__name__)

# ── Global Universe ───────────────────────────────────────────────────────────
universe: Optional[CognitiveUniverse] = None
orchestrator: Optional[CognitiveOrchestrator] = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    global universe, orchestrator
    logger.info("Initializing Cognitive Universe...")
    universe = CognitiveUniverse()
    orchestrator = CognitiveOrchestrator(universe)

    # Register default branes
    for brane in [ArXivBrane(), GitHubBrane(), DatabaseBrane()]:
        orchestrator.register_brane(brane)
        universe.register_brane(brane.name, brane)

    logger.info("Cognitive Universe online. ID: %s", universe.universe_id)
    yield
    logger.info("Cognitive Universe shutting down.")


app = FastAPI(
    title="Cognitive Physics Engine",
    description=(
        "A next-generation AI cognition system where knowledge behaves like matter, "
        "reasoning behaves like dynamics, tools behave like sensory organs, "
        "and intelligence emerges from the evolution of a living cognitive field."
    ),
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


# ── Request/Response Schemas ──────────────────────────────────────────────────

class QueryRequest(BaseModel):
    query: str = Field(..., min_length=1, max_length=2000)
    n_paths: int = Field(default=4, ge=1, le=16)
    activate_branes: bool = Field(default=False)

class IngestRequest(BaseModel):
    content: str = Field(..., min_length=1, max_length=10000)
    source: str = Field(default="user")
    confidence: float = Field(default=0.8, ge=0.0, le=1.0)
    tags: List[str] = Field(default_factory=list)

class HypothesisRequest(BaseModel):
    content: str = Field(..., min_length=1)
    confidence: float = Field(default=0.3, ge=0.0, le=1.0)


# ── Routes ────────────────────────────────────────────────────────────────────

@app.get("/", tags=["Meta"])
async def root() -> Dict[str, Any]:
    return {
        "name": "Cognitive Physics Engine",
        "status": "online",
        "universe_id": universe.universe_id if universe else None,
    }


@app.get("/stats", tags=["Meta"])
async def get_stats() -> Dict[str, Any]:
    if not universe:
        raise HTTPException(503, "Universe not initialized")
    stats = universe.stats()
    stats["orchestrator"] = orchestrator.orchestrator_stats() if orchestrator else {}
    stats["ecosystem"] = universe.ecosystem.ecosystem_stats()
    stats["simulator"] = universe.simulator.simulator_stats()
    return stats


@app.post("/query", tags=["Cognitive"])
async def query(request: QueryRequest,
                background_tasks: BackgroundTasks) -> Dict[str, Any]:
    if not universe:
        raise HTTPException(503, "Universe not initialized")

    # Optionally activate branes to gather evidence first
    if request.activate_branes and orchestrator:
        await orchestrator.sense(request.query)

    result = await universe.query(request.query, n_paths=request.n_paths)
    return result


@app.post("/ingest", tags=["Cognitive"])
async def ingest(request: IngestRequest) -> Dict[str, Any]:
    if not universe:
        raise HTTPException(503, "Universe not initialized")
    m = universe.ingest(
        content=request.content,
        source=request.source,
        confidence=request.confidence,
    )
    m.tags = request.tags
    return m.to_dict()


@app.post("/hypothesis", tags=["Cognitive"])
async def add_hypothesis(request: HypothesisRequest) -> Dict[str, Any]:
    if not universe:
        raise HTTPException(503, "Universe not initialized")
    h = universe.add_hypothesis(request.content, request.confidence)
    return h.to_dict()


@app.post("/ecosystem/cycle", tags=["Evolution"])
async def run_ecosystem_cycle() -> Dict[str, Any]:
    if not universe:
        raise HTTPException(503, "Universe not initialized")
    return universe.ecosystem.run_cycle()


@app.get("/curiosity", tags=["Cognitive"])
async def get_curiosity_frontier() -> Dict[str, Any]:
    if not universe:
        raise HTTPException(503, "Universe not initialized")
    return {
        "frontier": universe.get_curiosity_frontier(),
        "queue_depth": len(universe.curiosity_queue),
    }


@app.get("/gravity-wells", tags=["Cognitive"])
async def get_gravity_wells() -> Dict[str, Any]:
    if not universe:
        raise HTTPException(503, "Universe not initialized")
    wells = universe.memory_field.get_gravity_wells()
    return {
        "count": len(wells),
        "wells": [w.to_dict() for w in wells],
    }


@app.get("/entanglement", tags=["Cognitive"])
async def get_entanglement_map() -> Dict[str, Any]:
    if not universe:
        raise HTTPException(503, "Universe not initialized")
    pairs = []
    seen = set()
    for pid, partners in universe.entanglement_map.items():
        for partner_id in partners:
            key = tuple(sorted([pid, partner_id]))
            if key not in seen:
                seen.add(key)
                pa = universe.memoryons.get(pid)
                pb = universe.memoryons.get(partner_id)
                pairs.append({
                    "a_id": pid[:8],
                    "b_id": partner_id[:8],
                    "a_content": pa.content[:50] if pa else "?",
                    "b_content": pb.content[:50] if pb else "?",
                })
    return {"pair_count": len(pairs), "pairs": pairs[:50]}