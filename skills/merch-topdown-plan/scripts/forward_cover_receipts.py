#!/usr/bin/env python3
"""Oracle MFP Forward-Cover BOM receipt derivation calculator (zero dependencies).

Given monthly planned COGS, opening stock (F), fixed annual OTB receipt cap (E),
and a Forward-Cover BOM floor (T), derives non-negative monthly planned receipts
that eliminate mid-year stockout troughs (< 1.0x) while preserving exact annual
receipt totals (sum == E) and exact year-end closing stock (Dec EOM == F + E - sum(COGS)).
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def simulate_monthly_inventory(
    monthly_cogs: list[float],
    opening_stock: float,
    monthly_receipts: list[float],
) -> list[dict[str, float]]:
    """Simulate monthly BOM, EOM, and BOM Stock-to-Sales ratio."""
    if len(monthly_cogs) != 12 or len(monthly_receipts) != 12:
        raise ValueError("monthly_cogs and monthly_receipts must each have 12 monthly values.")

    rows: list[dict[str, float]] = []
    bom = float(opening_stock)
    for m in range(12):
        cogs = float(monthly_cogs[m])
        rec = float(monthly_receipts[m])
        eom = bom + rec - cogs
        bom_sts = (bom / cogs) if cogs > 0 else 0.0
        avg_sts = (((bom + eom) / 2.0) / cogs) if cogs > 0 else 0.0
        rows.append(
            {
                "month": m + 1,
                "bom": round(bom, 2),
                "receipts": round(rec, 2),
                "cogs": round(cogs, 2),
                "eom": round(eom, 2),
                "bom_sts": round(bom_sts, 3),
                "avg_sts": round(avg_sts, 3),
            }
        )
        bom = eom
    return rows


def derive_forward_cover_receipts(
    monthly_cogs: list[float],
    opening_stock: float,
    annual_otb_cap: float,
    forward_cover_floor: float = 1.8,
    baseline_receipts: list[float] | None = None,
) -> dict[str, Any]:
    """Derive Forward-Cover monthly receipts preserving exact sum == annual_otb_cap."""
    if len(monthly_cogs) != 12:
        raise ValueError("monthly_cogs must contain 12 monthly values.")
    if annual_otb_cap < 0:
        raise ValueError("annual_otb_cap must be non-negative.")

    base = baseline_receipts if baseline_receipts is not None else [0.0] * 12
    if len(base) != 12:
        raise ValueError("baseline_receipts must contain 12 monthly values.")

    cum_cogs: list[float] = []
    running_c = 0.0
    for c in monthly_cogs:
        running_c += float(c)
        cum_cogs.append(running_c)

    cum_base: list[float] = []
    running_b = 0.0
    for b in base:
        running_b += float(b)
        cum_base.append(running_b)

    f_open = float(opening_stock)
    e_cap = float(annual_otb_cap)
    t_floor = float(forward_cover_floor)

    cum_new: list[float] = [0.0] * 12
    prev = 0.0
    for m in range(11):
        next_cogs = float(monthly_cogs[m + 1])
        need_non_neg_eom = cum_cogs[m] - f_open
        need_forward_bom = cum_cogs[m] + t_floor * next_cogs - f_open
        candidate = max(prev, cum_base[m], need_non_neg_eom, need_forward_bom)
        cum_new[m] = min(e_cap, candidate)
        prev = cum_new[m]
    cum_new[11] = e_cap

    arr = [cum_new[0]] + [cum_new[m] - cum_new[m - 1] for m in range(1, 12)]
    schedule = simulate_monthly_inventory(monthly_cogs, f_open, arr)

    expected_dec_eom = f_open + e_cap - sum(monthly_cogs)
    below_1x_months = [r["month"] for r in schedule if r["cogs"] > 0 and r["bom_sts"] < 1.0]
    min_bom_sts = min((r["bom_sts"] for r in schedule if r["cogs"] > 0), default=0.0)

    return {
        "forward_cover_floor": t_floor,
        "opening_stock": round(f_open, 2),
        "annual_otb_cap": round(e_cap, 2),
        "total_receipts": round(sum(arr), 2),
        "expected_dec_eom": round(expected_dec_eom, 2),
        "actual_dec_eom": schedule[-1]["eom"],
        "min_receipt": round(min(arr), 4),
        "min_eom": min(r["eom"] for r in schedule),
        "min_bom_sts": min_bom_sts,
        "below_1x_months": below_1x_months,
        "conservation_pass": (
            abs(sum(arr) - e_cap) <= 1e-6
            and abs(schedule[-1]["eom"] - round(expected_dec_eom, 2)) <= 0.02
            and min(arr) >= -1e-9
        ),
        "schedule": schedule,
    }


def _print_comparison(case: dict[str, Any]) -> None:
    cogs = case["monthly_cogs"]
    f_open = case["opening_stock"]
    e_cap = case["annual_otb_cap"]
    static_arr = case["static_baseline_receipts"]
    floor_t = case.get("forward_cover_floor", 1.8)

    base_sched = simulate_monthly_inventory(cogs, f_open, static_arr)
    base_below = [r["month"] for r in base_sched if r["cogs"] > 0 and r["bom_sts"] < 1.0]
    fc = derive_forward_cover_receipts(cogs, f_open, e_cap, forward_cover_floor=floor_t)

    print(f"Case: {case.get('case_name', 'Unnamed')} (Floor T = {floor_t}x)")
    print(
        f"Opening Stock F = ${f_open:,.2f} | Annual OTB Cap E = ${e_cap:,.2f} | "
        f"Annual COGS = ${sum(cogs):,.2f} | Dec EOM = ${fc['actual_dec_eom']:,.2f}"
    )
    print(f"Static Baseline <1.0x months : {base_below or 'None'}")
    print(
        f"Forward-Cover  <1.0x months : {fc['below_1x_months'] or 'None'} "
        f"(min BOM STS = {fc['min_bom_sts']:.2f}x, conservation={fc['conservation_pass']})"
    )
    print("\nMonth |     COGS | Static Rec | Static BOM_STS | FC Rec     | FC BOM_STS |   FC EOM")
    print("-" * 86)
    for b, n in zip(base_sched, fc["schedule"]):
        print(
            f"  M{b['month']:02d} | {b['cogs']:8,.0f} | {b['receipts']:10,.0f} | "
            f"{b['bom_sts']:13.2f}x | {n['receipts']:10,.0f} | {n['bom_sts']:9.2f}x | {n['eom']:8,.0f}"
        )


def main() -> int:
    parser = argparse.ArgumentParser(description="Oracle MFP Forward-Cover receipt calculator.")
    parser.add_argument("--input", required=True, help="Path to JSON case file.")
    parser.add_argument("--json", action="store_true", help="Emit JSON result instead of table.")
    args = parser.parse_args()

    case = json.loads(Path(args.input).read_text(encoding="utf-8"))
    if args.json:
        result = derive_forward_cover_receipts(
            case["monthly_cogs"],
            case["opening_stock"],
            case["annual_otb_cap"],
            forward_cover_floor=case.get("forward_cover_floor", 1.8),
        )
        print(json.dumps(result, indent=2))
    else:
        _print_comparison(case)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
