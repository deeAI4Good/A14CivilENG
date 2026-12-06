"""Level 4: Production Guardrails, Regression Evals, Audit Trail & PE Sign-Off Gate."""

import hashlib
import json
from typing import Dict, List

from skyline_models import (
    ALLOWED_CONCRETE_GRADES,
    ALLOWED_REBAR_DIAMETERS_MM,
    GuardrailViolationError,
    MAX_LAP_STEEL_RATIO,
    MIN_DRIVEWAY_HEADROOM_M,
    SlabProposal,
)


def enforce_guardrails(proposal: SlabProposal) -> None:
    """Deterministic runtime assertions blocking unsafe or non-standard parameters."""
    if proposal.concrete_grade not in ALLOWED_CONCRETE_GRADES:
        raise GuardrailViolationError(
            f"Invalid concrete grade '{proposal.concrete_grade}'. "
            f"Allowed: {ALLOWED_CONCRETE_GRADES}"
        )
    if proposal.rebar_dia_mm not in ALLOWED_REBAR_DIAMETERS_MM:
        raise GuardrailViolationError(
            f"Non-standard rebar diameter {proposal.rebar_dia_mm}mm rejected. "
            f"Allowed: {ALLOWED_REBAR_DIAMETERS_MM}"
        )
    if proposal.steel_ratio > MAX_LAP_STEEL_RATIO:
        raise GuardrailViolationError(
            f"Steel ratio {proposal.steel_ratio:.3f} exceeds IS 456 Cl. 26.5.1 "
            f"maximum {MAX_LAP_STEEL_RATIO:.2f} (4%) congestion limit."
        )
    if proposal.clear_headroom_m < MIN_DRIVEWAY_HEADROOM_M:
        raise GuardrailViolationError(
            f"Clearance {proposal.clear_headroom_m:.2f}m violates "
            f"minimum {MIN_DRIVEWAY_HEADROOM_M:.2f}m driveway headroom."
        )


def run_eval_benchmark(historical_projects: List[Dict[str, float]]) -> Dict[str, object]:
    """
    Regression Eval Harness: verifies BOQ variance <= 1.5% and clash recall >= 96%
    against completed historical projects before allowing live deployment.
    """
    max_boq_variance_pct = max(
        abs(p["ai_boq"] - p["actual_bill"]) / p["actual_bill"] * 100.0
        for p in historical_projects
    )
    total_known_clashes = sum(p["known_clashes"] for p in historical_projects)
    total_caught_clashes = sum(p["caught_clashes"] for p in historical_projects)
    clash_recall_pct = (total_caught_clashes / total_known_clashes) * 100.0

    passed = (max_boq_variance_pct <= 1.5) and (clash_recall_pct >= 96.0)
    return {
        "projects_evaluated": len(historical_projects),
        "max_boq_variance_pct": round(max_boq_variance_pct, 2),
        "clash_recall_pct": round(clash_recall_pct, 2),
        "eval_passed": passed,
    }


def pe_signoff_gate(proposal: SlabProposal, pe_license_id: str) -> Dict[str, str]:
    """
    Mandatory Human-in-the-Loop Professional Engineer (PE) Gate.
    AI cannot issue GFC; only a licensed PE signature transitions status to GFC.
    """
    enforce_guardrails(proposal)
    if not pe_license_id.strip():
        raise GuardrailViolationError("PE License ID is required to release GFC.")

    proposal.status = "GFC"
    proposal.pe_signed_by = pe_license_id
    payload = json.dumps(
        {
            "proposal_id": proposal.proposal_id,
            "grade": proposal.concrete_grade,
            "volume_m3": proposal.concrete_volume_m3,
            "rebar_dia_mm": proposal.rebar_dia_mm,
            "pe_signed_by": pe_license_id,
            "status": proposal.status,
        },
        sort_keys=True,
    )
    audit_hash = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    return {"status": proposal.status, "pe_signed_by": pe_license_id, "audit_sha256": audit_hash}
