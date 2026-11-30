#!/usr/bin/env python3
"""Pluggable Market Insights Brief Auditor (zero external dependencies).

Validates a structured market-signal brief (M1-M5) against five hard gates:
1. Source registry & freshness TTL compliance (flags STALE_REFERENCE sources)
2. Claim labeling & independent multi-source corroboration + counter-evidence
3. Explicit conflict detection (T3 Social RISING vs T1 Marketplace FLAT/DECLINING -> CHANNEL_LAG_OR_HYPE)
4. Empirical lift discipline (material lifts >= $50K require N>=30 distribution or named comp)
5. 3-Gate Rebuild completeness (any REBUILD verdict must pass all 3 gates with fresh M1 trend)
"""

from __future__ import annotations

import argparse
import json
from datetime import date
from pathlib import Path
from typing import Any

VALID_TIERS = {"T1", "T2", "T3", "T4"}
VALID_LABELS = {"DATA-BACKED", "INFERRED", "HYPOTHESIS", "CONTRADICTED", "NO_CLOSE_MATCH", "NOT_PROVIDED"}
VALID_LIFECYCLES = {"EMERGING", "RISING", "PEAK", "SATURATING", "DECLINING"}
VALID_REBUILD_VERDICTS = {"REBUILD", "CLEAR_REMOVE", "HARVEST_TO_NET_NEW"}


def _parse_iso_date(raw: str) -> date:
    return date.fromisoformat(raw[:10])


def audit_market_brief(brief: dict[str, Any]) -> dict[str, Any]:
    """Audit a structured market-insights brief and return findings + pass status."""
    issues: list[dict[str, str]] = []
    warnings: list[dict[str, str]] = []

    as_of = _parse_iso_date(brief["as_of_date"])
    sources_by_id: dict[str, dict[str, Any]] = {}
    stale_sources: list[str] = []

    # 1. Source registry & freshness TTL checks
    for src in brief.get("sources", []):
        sid = src["source_id"]
        tier = src.get("tier")
        if tier not in VALID_TIERS:
            issues.append({"code": "INVALID_TIER", "ref": sid, "detail": f"Tier '{tier}' not in {sorted(VALID_TIERS)}"})
        captured = _parse_iso_date(src["captured_date"])
        age_days = (as_of - captured).days
        ttl = int(src.get("freshness_ttl_days", 60))
        is_stale = age_days > ttl
        if is_stale:
            stale_sources.append(sid)
            warnings.append(
                {
                    "code": "STALE_REFERENCE",
                    "ref": sid,
                    "detail": f"Source age {age_days}d exceeds TTL {ttl}d (captured {captured}, as_of {as_of})",
                }
            )
        sources_by_id[sid] = {**src, "age_days": age_days, "is_stale": is_stale}

    # 2. Claims grading, source corroboration, counter-evidence, and empirical lift checks
    for cl in brief.get("claims", []):
        cid = cl["claim_id"]
        label = cl.get("label")
        if label not in VALID_LABELS:
            issues.append({"code": "INVALID_LABEL", "ref": cid, "detail": f"Label '{label}' invalid"})
        sids = cl.get("source_ids", [])
        missing_sids = [s for s in sids if s not in sources_by_id]
        if missing_sids:
            issues.append({"code": "UNKNOWN_SOURCE", "ref": cid, "detail": f"Unregistered sources: {missing_sids}"})

        valid_sids = [s for s in sids if s in sources_by_id]
        fresh_sids = [s for s in valid_sids if not sources_by_id[s]["is_stale"]]
        tiers_used = {sources_by_id[s]["tier"] for s in fresh_sids}

        if label == "DATA-BACKED":
            if len(fresh_sids) < 2:
                issues.append(
                    {
                        "code": "THIN_DATA_BACKED",
                        "ref": cid,
                        "detail": f"DATA-BACKED claim requires >=2 fresh independent sources (found {len(fresh_sids)})",
                    }
                )
            if not (tiers_used & {"T1", "T2"}):
                issues.append(
                    {
                        "code": "NO_T1_T2_ANCHOR",
                        "ref": cid,
                        "detail": f"DATA-BACKED claim has only {sorted(tiers_used)} sources; requires >=1 T1 or T2 anchor",
                    }
                )
            if not str(cl.get("counter_evidence", "")).strip():
                issues.append(
                    {
                        "code": "MISSING_COUNTER_EVIDENCE",
                        "ref": cid,
                        "detail": "DATA-BACKED claim must explicitly document a counter-evidence check",
                    }
                )

        # Empirical lift discipline (> $50,000)
        lift = float(cl.get("proposed_lift_usd") or 0.0)
        if lift > 50000.0:
            emp_n = int(cl.get("empirical_sample_n") or 0)
            named_comp = str(cl.get("named_comparable") or "").strip()
            if emp_n < 30 and not named_comp:
                issues.append(
                    {
                        "code": "UNGROUNDED_LIFT",
                        "ref": cid,
                        "detail": f"Proposed lift ${lift:,.0f} > $50K requires empirical N>=30 or a named comparable",
                    }
                )

    # 3. Trend themes & cross-tier conflict detection (M1)
    detected_conflicts: list[dict[str, str]] = []
    for th in brief.get("trend_themes", []):
        tid = th["theme_id"]
        lc = th.get("lifecycle")
        if lc not in VALID_LIFECYCLES:
            issues.append({"code": "INVALID_LIFECYCLE", "ref": tid, "detail": f"Lifecycle '{lc}' invalid"})
        social_dir = str(th.get("social_direction", "")).upper()
        mkt_dir = str(th.get("marketplace_direction", "")).upper()
        declared_status = str(th.get("conflict_status", "")).upper()
        if social_dir == "RISING" and mkt_dir in {"FLAT", "DECLINING"}:
            detected_conflicts.append({"theme_id": tid, "expected_status": "CHANNEL_LAG_OR_HYPE"})
            if declared_status != "CHANNEL_LAG_OR_HYPE":
                issues.append(
                    {
                        "code": "UNFLAGGED_CHANNEL_LAG",
                        "ref": tid,
                        "detail": "Social=RISING vs Marketplace=FLAT/DECLINING must be tagged CHANNEL_LAG_OR_HYPE",
                    }
                )

    # 4. 3-Gate Rebuild triage checks (M5)
    for rb in brief.get("rebuild_candidates", []):
        spu = rb["spu"]
        verdict = rb.get("verdict")
        if verdict not in VALID_REBUILD_VERDICTS:
            issues.append({"code": "INVALID_REBUILD_VERDICT", "ref": spu, "detail": f"Verdict '{verdict}' invalid"})
            continue
        g1 = bool(rb.get("gate1_internal_root_cause_pass"))
        g2 = bool(rb.get("gate2_m1_trend_pass"))
        g3 = bool(rb.get("gate3_no_sister_cannibalization_pass"))
        g2_sources = rb.get("gate2_source_ids", [])
        g2_all_stale = bool(g2_sources) and all(
            s in sources_by_id and sources_by_id[s]["is_stale"] for s in g2_sources
        )
        if verdict == "REBUILD":
            if not (g1 and g2 and g3):
                issues.append(
                    {
                        "code": "REBUILD_GATE_VIOLATION",
                        "ref": spu,
                        "detail": f"REBUILD approved despite failed gates (G1={g1}, G2={g2}, G3={g3})",
                    }
                )
            if g2_all_stale:
                issues.append(
                    {
                        "code": "REBUILD_STALE_TREND_SOURCE",
                        "ref": spu,
                        "detail": f"REBUILD Gate 2 relies solely on stale sources: {g2_sources}",
                    }
                )

    return {
        "brief_name": brief.get("brief_name", "Unnamed"),
        "as_of_date": brief["as_of_date"],
        "sources_count": len(sources_by_id),
        "stale_sources": stale_sources,
        "claims_count": len(brief.get("claims", [])),
        "trend_themes_count": len(brief.get("trend_themes", [])),
        "detected_conflicts": detected_conflicts,
        "rebuild_candidates_count": len(brief.get("rebuild_candidates", [])),
        "issues": issues,
        "warnings": warnings,
        "status": "PASS" if len(issues) == 0 else "FAIL",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit a structured market-insights brief.")
    parser.add_argument("--input", required=True, help="Path to JSON market-signal brief.")
    parser.add_argument("--json", action="store_true", help="Print JSON output.")
    args = parser.parse_args()

    brief = json.loads(Path(args.input).read_text(encoding="utf-8"))
    res = audit_market_brief(brief)

    if args.json:
        print(json.dumps(res, indent=2))
    else:
        print(f"Brief: {res['brief_name']} (as_of={res['as_of_date']})")
        print(
            f"Sources: {res['sources_count']} (stale={len(res['stale_sources'])}) | "
            f"Claims: {res['claims_count']} | Themes: {res['trend_themes_count']} | "
            f"Rebuild Checks: {res['rebuild_candidates_count']}"
        )
        print(f"Detected Channel-Lag Conflicts: {len(res['detected_conflicts'])}")
        for w in res["warnings"]:
            print(f"  [WARN] {w['code']} ({w['ref']}): {w['detail']}")
        for err in res["issues"]:
            print(f"  [FAIL] {err['code']} ({err['ref']}): {err['detail']}")
        print(f"AUDIT STATUS: {res['status']}")
    return 0 if res["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
