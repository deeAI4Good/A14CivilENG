"""Level 1: Hybrid RAG & Statutory Code Grounding (Read-Only)."""

from typing import Dict, List, Tuple


STATUTORY_KNOWLEDGE_BASE: Dict[str, str] = {
    "IS 456:2000 Cl. 31.6.1": (
        "Critical section for two-way (punching) shear in slabs shall be taken "
        "at a distance d/2 from the periphery of the column/concentrated load."
    ),
    "IS 456:2000 Cl. 40.2.3": (
        "Maximum shear stress tau_c_max for M40 concrete = 4.0 N/mm2. "
        "Nominal shear stress tau_v must not exceed tau_c_max."
    ),
    "IS 456:2000 Table 11": (
        "Minimum period before striking formwork: props to slabs spanning > 4.5m "
        "require 14 days; props to beams spanning > 6m require 21 days."
    ),
    "NBC 2016 Part 4 Table 7": (
        "High-rise residential (>15m height): minimum fire staircase clear width "
        "1.25m, minimum tread 250mm, maximum riser 190mm."
    ),
    "Geotech Report BH-02": (
        "Safe Bearing Capacity (SBC) = 280 kN/m2 at 6.0m depth below EGL; "
        "Seismic Zone III per IS 1893:2016."
    ),
}


def retrieve_clauses(query: str, top_k: int = 3) -> List[Tuple[str, str]]:
    """Simple keyword-scored retrieval simulating BM25 + vector hybrid search."""
    tokens = set(query.lower().replace(",", "").replace(".", "").split())
    scored: List[Tuple[int, str, str]] = []
    for clause_id, text in STATUTORY_KNOWLEDGE_BASE.items():
        haystack = f"{clause_id} {text}".lower()
        score = sum(1 for t in tokens if t in haystack)
        scored.append((score, clause_id, text))
    scored.sort(key=lambda item: item[0], reverse=True)
    return [(cid, txt) for _, cid, txt in scored[:top_k]]


def run_level1_audit(query: str, has_geometry_access: bool = False) -> Dict[str, object]:
    """Produce a clause-cited audit, abstaining if 3D geometry is unavailable."""
    citations = retrieve_clauses(query, top_k=3)
    if not has_geometry_access:
        finding = (
            "INSUFFICIENT GEOMETRIC DATA: Level 1 RAG can cite IS 456 Cl. 31.6.1 "
            "and Geotech BH-02 (SBC 280 kN/m2), but cannot read IFC/CAD coordinates "
            "or run deterministic punching shear calculations."
        )
    else:
        finding = "Clauses retrieved for downstream deterministic tool execution."
    return {
        "level": "Level 1 (Domain RAG)",
        "citations": citations,
        "finding": finding,
    }
