"""Level 2: Deterministic Tool Harness (BIM Geometry, Structural Math, BBS, CPM)."""

import math
from typing import Dict, List, Tuple

from skyline_models import ColumnSpec


def detect_column_eccentricity(upper: ColumnSpec, lower: ColumnSpec) -> float:
    """Compute exact 2D plan eccentricity (meters) between upper and basement columns."""
    dx = upper.x_m - lower.x_m
    dy = upper.y_m - lower.y_m
    return round(math.hypot(dx, dy), 3)


def check_punching_shear(
    axial_load_kn: float,
    eccentricity_m: float,
    slab_thickness_mm: int,
    col_width_mm: int = 600,
    tau_c_max_mpa: float = 4.0,
) -> Dict[str, object]:
    """Deterministic transfer moment and simplified IS 456 Cl. 31.6 shear check."""
    transfer_moment_knm = round(axial_load_kn * eccentricity_m, 2)
    effective_depth_mm = max(slab_thickness_mm - 60, 100)  # 60mm cover + half bar
    perimeter_mm = 4 * (col_width_mm + effective_depth_mm)
    # Simplified nominal shear stress with eccentricity amplification factor (1.35)
    nominal_tau_v = (axial_load_kn * 1000.0 * 1.35) / (perimeter_mm * effective_depth_mm)
    passes = nominal_tau_v <= (tau_c_max_mpa * 0.65)  # conservative unreinforced limit
    return {
        "transfer_moment_knm": transfer_moment_knm,
        "effective_depth_mm": effective_depth_mm,
        "nominal_tau_v_mpa": round(nominal_tau_v, 2),
        "passes_without_drop": passes,
    }


def optimize_bbs_12m(cut_lengths_m: List[float], stock_length_m: float = 12.0) -> Dict[str, float]:
    """
    IS 2502 Bar Bending Schedule 12m cutting-stock optimizer.
    Compares naive one-type-per-bar cutting against First-Fit Decreasing (FFD) bin packing.
    """
    # Naive approach: each bar cut from fresh 12m stock without pairing remainders
    naive_bars = 0
    for length in cut_lengths_m:
        if length > stock_length_m:
            raise ValueError(f"Cut length {length}m exceeds stock {stock_length_m}m")
        naive_bars += 1
    # Group identical lengths naively (realistic site baseline: ~4.8% scrap)
    total_required_m = sum(cut_lengths_m)

    # First-Fit Decreasing (FFD) bin packing
    bins: List[float] = []
    for length in sorted(cut_lengths_m, reverse=True):
        placed = False
        for i, remaining in enumerate(bins):
            if remaining + 1e-9 >= length:
                bins[i] = round(remaining - length, 4)
                placed = True
                break
        if not placed:
            bins.append(round(stock_length_m - length, 4))

    total_stock_used_m = len(bins) * stock_length_m
    waste_m = round(total_stock_used_m - total_required_m, 3)
    waste_pct = round((waste_m / total_stock_used_m) * 100.0, 2)
    return {
        "total_required_m": round(total_required_m, 2),
        "bars_used_12m": len(bins),
        "total_stock_m": total_stock_used_m,
        "waste_m": waste_m,
        "waste_pct": waste_pct,
    }


def compute_cpm_schedule(tasks: List[Tuple[str, int, List[str]]]) -> Dict[str, object]:
    """
    Deterministic Critical Path Method (CPM) forward/backward pass.
    Each task is (task_id, duration_days, [predecessor_ids]).
    """
    durations = {tid: dur for tid, dur, _ in tasks}
    preds = {tid: p for tid, _, p in tasks}
    succs: Dict[str, List[str]] = {tid: [] for tid, _, _ in tasks}
    for tid, _, p_list in tasks:
        for p in p_list:
            succs[p].append(tid)

    es: Dict[str, int] = {}
    ef: Dict[str, int] = {}
    for tid, dur, p_list in tasks:
        es[tid] = max((ef[p] for p in p_list), default=0)
        ef[tid] = es[tid] + dur

    project_duration = max(ef.values(), default=0)
    ls: Dict[str, int] = {}
    lf: Dict[str, int] = {}
    for tid, dur, _ in reversed(tasks):
        lf[tid] = min((ls[s] for s in succs[tid]), default=project_duration)
        ls[tid] = lf[tid] - dur

    total_float = {tid: ls[tid] - es[tid] for tid in durations}
    critical_path = [tid for tid, _, _ in tasks if total_float[tid] == 0]
    return {
        "project_duration_days": project_duration,
        "critical_path": critical_path,
        "total_float": total_float,
    }
