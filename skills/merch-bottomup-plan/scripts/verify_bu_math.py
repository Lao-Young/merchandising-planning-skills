#!/usr/bin/env python3
"""Bottom-Up planning math verifier (zero dependencies).

Verifies four critical Bottom-Up invariants:
1. Exact whole-cent ROUND_FLOOR 90% physical-stock clearance cap (0 fractional-cent breaches)
2. Pre-launch "余" remainder sibling-blocking Excel logic
3. Cross-channel >=80% MAP net-price floor governance
4. 5-criterion physical stock transfer eligibility gate
"""

from __future__ import annotations

import argparse
import json
from decimal import Decimal, ROUND_FLOOR
from pathlib import Path
from typing import Any


def clearance_cap_90pct_floor(avail_units: int, net_price_usd: str | float | Decimal) -> Decimal:
    """Return exact 90% physical-stock clearance cap rounded DOWN to whole cents."""
    if avail_units <= 0:
        return Decimal("0.00")
    max_rev = Decimal(str(avail_units)) * Decimal(str(net_price_usd))
    raw_cap = max_rev * Decimal("0.90")
    return raw_cap.quantize(Decimal("0.01"), rounding=ROUND_FLOOR)


def evaluate_yu_quarter(
    role: str,
    launch_ym: int,
    quarter_months: tuple[int, int, int],
    quarter_cap: float,
    month_inputs: tuple[Any, Any, Any],
) -> dict[str, Any]:
    """Mirror the Excel pre-launch '余' sibling-blocking effective formula."""
    yu_count = sum(1 for v in month_inputs if v == "余")

    def is_blocked(idx: int) -> bool:
        return role == "NEW" and launch_ym > quarter_months[idx]

    def num_val(idx: int) -> float:
        if is_blocked(idx):
            return 0.0
        v = month_inputs[idx]
        if v in (None, "", "余"):
            return 0.0
        return float(v)

    effective: list[float | str] = []
    for i in range(3):
        if is_blocked(i):
            effective.append(0.0)
        elif month_inputs[i] == "余":
            if yu_count > 1:
                effective.append("ERR")
            else:
                other_sum = sum(num_val(j) for j in range(3) if j != i)
                effective.append(round(max(0.0, float(quarter_cap) - other_sum), 2))
        else:
            effective.append(round(num_val(i), 2))

    has_error = any(x == "ERR" for x in effective)
    total = None if has_error else round(sum(float(x) for x in effective), 2)
    return {"effective": effective, "has_error": has_error, "quarter_total": total}


def check_map_floor(dtc_net_price: float, channel_net_price: float, floor_ratio: float = 0.80) -> dict[str, Any]:
    """Check whether a channel's realized historical net price respects the >=80% DTC MAP floor."""
    if dtc_net_price <= 0:
        raise ValueError("dtc_net_price must be positive.")
    floor_price = round(dtc_net_price * floor_ratio, 2)
    ratio = channel_net_price / dtc_net_price
    return {
        "dtc_net_price": round(dtc_net_price, 2),
        "channel_net_price": round(channel_net_price, 2),
        "map_floor_price": floor_price,
        "price_ratio": round(ratio, 4),
        "status": "PASS" if ratio >= floor_ratio - 1e-9 else "BREACH",
    }


def check_stock_transfer_gate(
    source_avail_units: int,
    source_stock_cost_usd: float,
    source_months_of_cover: float,
    target_is_active_continuing: bool,
    target_ytd_revenue_usd: float,
) -> dict[str, Any]:
    """Evaluate the 5-criterion physical stock transfer shortlist gate."""
    checks = {
        "avail_ge_200": source_avail_units >= 200,
        "cost_ge_1000": source_stock_cost_usd >= 1000.0,
        "cover_ge_6m": source_months_of_cover >= 6.0,
        "target_active_continuing": bool(target_is_active_continuing),
        "target_ytd_ge_5000": target_ytd_revenue_usd >= 5000.0,
    }
    eligible = all(checks.values())
    transferable_ratio = max(0.0, (source_months_of_cover - 4.0) / source_months_of_cover) if source_months_of_cover > 0 else 0.0
    recommended_units = int(source_avail_units * transferable_ratio) if eligible else 0
    return {"eligible": eligible, "recommended_units": recommended_units, "checks": checks}


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify Bottom-Up clearance, '余', MAP, and transfer math.")
    parser.add_argument("--input", required=True, help="Path to JSON case file.")
    args = parser.parse_args()

    data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    print(f"Case: {data.get('case_name', 'Unnamed')}\n")

    print("1. Whole-Cent ROUND_FLOOR 90% Physical-Stock Clearance Cap:")
    for item in data.get("clearance_items", []):
        cap = clearance_cap_90pct_floor(item["avail_units"], item["clear_net_price_usd"])
        planned = Decimal(str(item["planned_clearance_usd"]))
        ok = planned <= cap
        print(f"   {item['spu']}: avail={item['avail_units']}, price=${item['clear_net_price_usd']}, cap=${cap}, planned=${planned} -> {'PASS' if ok else 'BREACH'}")

    print("\n2. Pre-Launch '余' Remainder Blocking Matrix:")
    for sc in data.get("yu_scenarios", []):
        res = evaluate_yu_quarter(
            sc["role"],
            sc["launch_ym"],
            tuple(sc["quarter_months"]),
            sc["quarter_cap"],
            tuple(sc["month_inputs"]),
        )
        print(f"   {sc['label']}: inputs={sc['month_inputs']} -> effective={res['effective']} (total={res['quarter_total']})")

    print("\n3. Cross-Channel >=80% MAP Floor Checks:")
    for row in data.get("map_checks", []):
        res = check_map_floor(row["dtc_net_price"], row["channel_net_price"])
        print(f"   {row['spu']} ({row['channel']}): ${res['channel_net_price']} vs floor ${res['map_floor_price']} ({res['price_ratio']*100:.1f}%) -> {res['status']}")

    print("\n4. 5-Criterion Stock Transfer Gate:")
    for tr in data.get("transfer_candidates", []):
        res = check_stock_transfer_gate(
            tr["source_avail_units"],
            tr["source_stock_cost_usd"],
            tr["source_months_of_cover"],
            tr["target_is_active_continuing"],
            tr["target_ytd_revenue_usd"],
        )
        print(f"   {tr['spu']}: eligible={res['eligible']}, recommended_units={res['recommended_units']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
