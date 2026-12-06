"""Shared engineering data models and Skyline Enclave baseline parameters."""

from dataclasses import dataclass, field
from typing import Dict, List, Literal, Tuple


# Illustrative baseline constants for "Skyline Enclave" (14F + 2B RCC Complex)
ALLOWED_CONCRETE_GRADES = ("M25", "M30", "M35", "M40", "M50")
ALLOWED_REBAR_DIAMETERS_MM = (8, 10, 12, 16, 20, 25, 32)
MIN_DRIVEWAY_HEADROOM_M = 2.40
MAX_LAP_STEEL_RATIO = 0.04

# Illustrative ERP unit rates (INR)
RMC_M40_RATE_PER_M3 = 8750.0  # INR per m3 (approx)
FORMWORK_DELTA_INR = 180000.0  # Extra formwork cost for inverted upstand beam


class GuardrailViolationError(ValueError):
    """Raised when a deterministic engineering guardrail or schema check fails."""


@dataclass(frozen=True)
class ColumnSpec:
    element_id: str
    level: str
    x_m: float
    y_m: float
    axial_load_kn: float


@dataclass
class SlabProposal:
    proposal_id: str
    description: str
    concrete_grade: str
    slab_thickness_mm: int
    concrete_volume_m3: float
    rebar_dia_mm: int
    steel_ratio: float
    hvac_duct_depth_mm: int
    clear_headroom_m: float
    status: Literal["DRAFT", "GFC"] = "DRAFT"
    pe_signed_by: str = ""


@dataclass
class ProjectMemory:
    """4-Tier Agentic Memory for Skyline Enclave."""
    working_state: Dict[str, str] = field(default_factory=dict)
    episodic_logs: List[str] = field(default_factory=list)
    semantic_codes: Dict[str, str] = field(default_factory=dict)
    spatial_graph: Dict[str, List[str]] = field(default_factory=dict)
