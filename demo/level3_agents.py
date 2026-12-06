"""Level 3: Multi-Agent Engineering Debate, 4-Tier Memory & Site DPR-to-EVM."""

from typing import Dict, List

from skyline_models import (
    FORMWORK_DELTA_INR,
    MIN_DRIVEWAY_HEADROOM_M,
    ProjectMemory,
    RMC_M40_RATE_PER_M3,
    SlabProposal,
)


def run_multi_agent_podium_debate(memory: ProjectMemory) -> Dict[str, object]:
    """
    Simulates structured cross-discipline negotiation between:
    Structural Agent, MEP Coordination Agent, QS/Cost Agent, and Site PM Agent.
    """
    transcript: List[str] = []

    # Turn 1: Structural Agent proposes 1,200mm solid transfer slab
    solid_slab = SlabProposal(
        proposal_id="OPT-1",
        description="1,200mm solid transfer slab across Grids 3-6",
        concrete_grade="M40",
        slab_thickness_mm=1200,
        concrete_volume_m3=312.0,
        rebar_dia_mm=25,
        steel_ratio=0.028,
        hvac_duct_depth_mm=500,
        clear_headroom_m=2.10,  # 3.80m floor-to-floor - 1.20m slab - 0.50m duct
    )
    transcript.append(
        f"[Structural Agent] Proposes {solid_slab.description} "
        f"({solid_slab.concrete_volume_m3} m3 M40) to resist 13,440 kNm."
    )

    # Turn 2: MEP Agent queries spatial clearance and vetoes OPT-1
    if solid_slab.clear_headroom_m < MIN_DRIVEWAY_HEADROOM_M:
        transcript.append(
            f"[MEP Coord Agent] VETO: {solid_slab.clear_headroom_m:.2f}m headroom "
            f"violates {MIN_DRIVEWAY_HEADROOM_M:.2f}m municipal drive-aisle rule."
        )

    # Turn 3: Structural Agent proposes inverted upstand transfer beam compromise
    upstand_beam = SlabProposal(
        proposal_id="OPT-2",
        description="1,500mm inverted upstand transfer beam along corridor + 300mm slab",
        concrete_grade="M40",
        slab_thickness_mm=300,
        concrete_volume_m3=184.0,
        rebar_dia_mm=25,
        steel_ratio=0.032,
        hvac_duct_depth_mm=500,
        clear_headroom_m=3.00,  # 3.80m - 0.30m slab - 0.50m duct
    )
    transcript.append(
        f"[Structural Agent] Compromise: {upstand_beam.description}. "
        f"Clearance restored to {upstand_beam.clear_headroom_m:.2f}m."
    )

    # Turn 4: QS Agent computes net financial saving
    concrete_saved_m3 = solid_slab.concrete_volume_m3 - upstand_beam.concrete_volume_m3
    concrete_savings_inr = concrete_saved_m3 * RMC_M40_RATE_PER_M3
    net_savings_inr = concrete_savings_inr - FORMWORK_DELTA_INR
    transcript.append(
        f"[QS / Cost Agent] Concrete drops {solid_slab.concrete_volume_m3} -> "
        f"{upstand_beam.concrete_volume_m3} m3. Net saving: INR {net_savings_inr:,.0f}."
    )

    # Turn 5: Site PM Agent logs mass concrete curing constraint into Episodic Memory
    pm_note = (
        "1,500mm upstand beam flagged as mass concrete pour: "
        "mandate thermocouples (delta-T <= 20C per IS 10262) + 4 curing days."
    )
    memory.episodic_logs.append(pm_note)
    memory.working_state["active_podium_option"] = upstand_beam.proposal_id
    transcript.append(f"[Site PM Agent] {pm_note}")

    return {
        "final_proposal": upstand_beam,
        "net_savings_inr": round(net_savings_inr, 2),
        "transcript": transcript,
    }


def parse_site_dpr_to_evm(
    planned_value_cr: float,
    earned_value_cr: float,
    actual_cost_cr: float,
    rmc_delay_minutes: int,
) -> Dict[str, object]:
    """Converts site progress & RMC transit logs into EVM metrics and QA risk flags."""
    spi = round(earned_value_cr / planned_value_cr, 2)
    cpi = round(earned_value_cr / actual_cost_cr, 2)
    cold_joint_risk = rmc_delay_minutes >= 40
    return {
        "SPI": spi,
        "CPI": cpi,
        "schedule_status": "BEHIND SCHEDULE" if spi < 1.0 else "ON TRACK",
        "cost_status": "OVER BUDGET" if cpi < 1.0 else "WITHIN BUDGET",
        "cold_joint_alert": cold_joint_risk,
        "qa_action": (
            f"HOLD & INSPECT: {rmc_delay_minutes} min RMC delay exceeds 40-min threshold."
            if cold_joint_risk
            else "Normal curing protocol."
        ),
    }
