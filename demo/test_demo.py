"""Unit tests for the Skyline Enclave Levels 1-4 reference demo."""

import unittest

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


class TestEngineeredAIDemo(unittest.TestCase):
    def test_level1_abstains_without_geometry(self):
        res = run_level1_audit("IS 456 punching shear", has_geometry_access=False)
        self.assertIn("INSUFFICIENT GEOMETRIC DATA", res["finding"])
        self.assertEqual(len(res["citations"]), 3)

    def test_level2_eccentricity_and_shear(self):
        c4 = ColumnSpec("C4", "L1", 12.40, 18.20, 8400.0)
        bc2 = ColumnSpec("BC2", "B1", 10.80, 18.20, 8400.0)
        ecc = detect_column_eccentricity(c4, bc2)
        self.assertEqual(ecc, 1.6)
        shear = check_punching_shear(8400.0, ecc, slab_thickness_mm=750)
        self.assertEqual(shear["transfer_moment_knm"], 13440.0)
        self.assertFalse(shear["passes_without_drop"])

    def test_level2_bbs_and_cpm(self):
        bbs = optimize_bbs_12m([7.4, 7.4, 7.4, 7.4, 4.5, 4.5, 4.5, 4.5, 8.1, 8.1, 8.1, 8.1, 3.8, 3.8, 3.8, 3.8])
        self.assertLess(bbs["waste_pct"], 2.5)
        cpm = compute_cpm_schedule([
            ("A1", 14, []),
            ("A2", 10, []),
            ("A3", 91, ["A1", "A2"]),
        ])
        self.assertEqual(cpm["project_duration_days"], 105)
        self.assertEqual(cpm["critical_path"], ["A1", "A3"])

    def test_level3_debate_and_evm(self):
        mem = ProjectMemory()
        res = run_multi_agent_podium_debate(mem)
        self.assertEqual(res["net_savings_inr"], 940000.0)
        self.assertEqual(res["final_proposal"].proposal_id, "OPT-2")
        self.assertGreaterEqual(res["final_proposal"].clear_headroom_m, 2.40)

        evm = parse_site_dpr_to_evm(4.20, 3.86, 4.05, 45)
        self.assertEqual(evm["SPI"], 0.92)
        self.assertTrue(evm["cold_joint_alert"])

    def test_level4_guardrails_evals_and_pe_gate(self):
        bad_rebar = SlabProposal(
            "BAD", "bad", "M40", 300, 184.0, rebar_dia_mm=30,
            steel_ratio=0.03, hvac_duct_depth_mm=500, clear_headroom_m=3.0,
        )
        with self.assertRaises(GuardrailViolationError):
            enforce_guardrails(bad_rebar)

        eval_res = run_eval_benchmark([
            {"ai_boq": 310.0, "actual_bill": 312.0, "known_clashes": 25, "caught_clashes": 25},
            {"ai_boq": 186.0, "actual_bill": 184.0, "known_clashes": 25, "caught_clashes": 24},
        ])
        self.assertTrue(eval_res["eval_passed"])

        good = SlabProposal(
            "OPT-2", "upstand", "M40", 300, 184.0, rebar_dia_mm=25,
            steel_ratio=0.032, hvac_duct_depth_mm=500, clear_headroom_m=3.0,
        )
        signed = pe_signoff_gate(good, "PE-12345")
        self.assertEqual(signed["status"], "GFC")
        self.assertEqual(good.pe_signed_by, "PE-12345")


if __name__ == "__main__":
    unittest.main()
