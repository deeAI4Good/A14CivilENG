"""
End-to-End Reference Demo: Engineered AI Progression (Levels 0 -> 4)
Case Study: 'Skyline Enclave' (14-Story + 2B RCC Complex)

DISCLAIMER: Educational reference demo only. Not for structural design or GFC release.
"""

from level1_rag import run_level1_audit
from level2_tools import (
    check_punching_shear,
    compute_cpm_schedule,
    detect_column_eccentricity,
    optimize_bbs_12m,
)
from level3_agents import parse_site_dpr_to_evm, run_multi_agent_podium_debate
from level4_guardrails import enforce_guardrails, pe_signoff_gate, run_eval_benchmark
from skyline_models import ColumnSpec, GuardrailViolationError, ProjectMemory, SlabProposal


def main() -> None:
    print("=" * 72)
    print("SKYLINE ENCLAVE (14F + 2B) — ENGINEERED AI PROGRESSION DEMO (LEVELS 0->4)")
    print("=" * 72)

    # LEVEL 0
    print("\n[LEVEL 0] Naive Single-Shot Prompt:")
    print("  -> Output: Guesses 750mm slab, '120 m3 concrete', generic codes.")
    print("  -> Status: REJECTED (Zero geometry, zero math, unsafe).")

    # LEVEL 1
    print("\n[LEVEL 1] Domain RAG (Statutory & Geotech Grounding):")
    l1 = run_level1_audit("punching shear transfer slab IS 456 Geotech BH-02", has_geometry_access=False)
    for cid, txt in l1["citations"]:
        print(f"  -> Cited [{cid}]: {txt}")
    print(f"  -> Finding: {l1['finding']}")

    # LEVEL 2
    print("\n[LEVEL 2] Deterministic Tool Harness (BIM + Python Math + BBS + CPM):")
    upper_c4 = ColumnSpec("C4", "Level 1", x_m=12.40, y_m=18.20, axial_load_kn=8400.0)
    lower_bc2 = ColumnSpec("BC2", "Basement 1", x_m=10.80, y_m=18.20, axial_load_kn=8400.0)
    ecc = detect_column_eccentricity(upper_c4, lower_bc2)
    shear_750 = check_punching_shear(upper_c4.axial_load_kn, ecc, slab_thickness_mm=750)
    print(f"  -> IFC Eccentricity (C4 vs BC2): {ecc} m")
    print(f"  -> Transfer Moment M = P * e: {shear_750['transfer_moment_knm']} kNm")
    print(f"  -> 750mm Slab Punching Shear Pass? {shear_750['passes_without_drop']} (tau_v={shear_750['nominal_tau_v_mpa']} MPa)")

    bbs_sample = [7.4, 7.4, 7.4, 7.4, 4.5, 4.5, 4.5, 4.5, 8.1, 8.1, 8.1, 8.1, 3.8, 3.8, 3.8, 3.8]
    bbs_res = optimize_bbs_12m(bbs_sample)
    print(f"  -> IS 2502 BBS Optimizer: {bbs_res['bars_used_12m']}x12m bars, Waste = {bbs_res['waste_pct']}%")

    cpm_res = compute_cpm_schedule([
        ("A1_Podium_Pour_Cure", 14, []),
        ("A2_Mivan_Mockup", 10, []),
        ("A3_Typical_Floors_2_14", 91, ["A1_Podium_Pour_Cure", "A2_Mivan_Mockup"]),
        ("A4_MEP_Risers", 78, ["A1_Podium_Pour_Cure"]),
    ])
    print(f"  -> CPM Duration: {cpm_res['project_duration_days']} days | Critical Path: {cpm_res['critical_path']}")

    # LEVEL 3
    print("\n[LEVEL 3] Multi-Agent Debate + 4-Tier Memory + Site EVM:")
    memory = ProjectMemory(
        semantic_codes={"IS 456": "Cl. 31.6, Cl. 40.2.3, Table 11"},
        spatial_graph={"Col_C4": ["Beam_B12", "Slab_S1"], "Basement_1": ["HVAC_Trunk_800x500"]},
    )
    debate = run_multi_agent_podium_debate(memory)
    for line in debate["transcript"]:
        print(f"  {line}")
    evm = parse_site_dpr_to_evm(planned_value_cr=4.20, earned_value_cr=3.86, actual_cost_cr=4.05, rmc_delay_minutes=45)
    print(f"  -> Site EVM: SPI={evm['SPI']} ({evm['schedule_status']}), CPI={evm['CPI']} | QA: {evm['qa_action']}")

    # LEVEL 4
    print("\n[LEVEL 4] Production Guardrails, Regression Evals & PE Sign-Off:")
    bad_proposal = SlabProposal(
        proposal_id="BAD-1", description="Hallucinated 30mm rebar",
        concrete_grade="M40", slab_thickness_mm=300, concrete_volume_m3=184.0,
        rebar_dia_mm=30, steel_ratio=0.032, hvac_duct_depth_mm=500, clear_headroom_m=3.00,
    )
    try:
        enforce_guardrails(bad_proposal)
    except GuardrailViolationError as exc:
        print(f"  -> Guardrail Blocked Bad Output: {exc}")

    eval_res = run_eval_benchmark([
        {"ai_boq": 310.0, "actual_bill": 312.0, "known_clashes": 25, "caught_clashes": 25},
        {"ai_boq": 186.0, "actual_bill": 184.0, "known_clashes": 25, "caught_clashes": 24},
    ])
    print(f"  -> Eval Harness: Recall={eval_res['clash_recall_pct']}%, Max BOQ Var={eval_res['max_boq_variance_pct']}%, Passed={eval_res['eval_passed']}")

    signed = pe_signoff_gate(debate["final_proposal"], pe_license_id="PE-MH-STRUCT-4821")
    print(f"  -> PE Sign-Off Gate: Status={signed['status']}, SignedBy={signed['pe_signed_by']}, AuditSHA={signed['audit_sha256']}")
    print("=" * 72)


if __name__ == "__main__":
    main()
