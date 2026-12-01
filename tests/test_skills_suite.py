"""Automated validation suite for merchandising-planning-skills (zero external deps)."""

from __future__ import annotations

import copy
import csv
import importlib.util
import json
import re
import subprocess
import sys
import unittest
import xml.etree.ElementTree as ET
import zipfile
from decimal import Decimal
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
MI_SCRIPT = REPO_ROOT / "skills/merch-market-insights/scripts/audit_market_brief.py"
TD_SCRIPT = REPO_ROOT / "skills/merch-topdown-plan/scripts/forward_cover_receipts.py"
TAX_SCRIPT = REPO_ROOT / "skills/merch-bottomup-plan/scripts/classify_taxonomy.py"
BU_SCRIPT = REPO_ROOT / "skills/merch-bottomup-plan/scripts/verify_bu_math.py"


def _load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestMarketInsightsAuditor(unittest.TestCase):
    def setUp(self) -> None:
        self.mod = _load_module("audit_market_brief", MI_SCRIPT)
        self.case_path = REPO_ROOT / "skills/merch-market-insights/examples/sample_activewear_signal.json"
        self.brief = json.loads(self.case_path.read_text(encoding="utf-8"))

    def test_valid_sample_brief_passes_with_conflict_tracked(self) -> None:
        res = self.mod.audit_market_brief(self.brief)
        self.assertEqual(res["status"], "PASS", res["issues"])
        self.assertEqual(res["stale_sources"], [])
        self.assertEqual(len(res["detected_conflicts"]), 1)
        self.assertEqual(res["detected_conflicts"][0]["theme_id"], "TREND-02")

    def test_catches_stale_source_and_rebuild_violations(self) -> None:
        bad = copy.deepcopy(self.brief)
        # Age forecast deck beyond 180d TTL and approve REBUILD on failed gates
        bad["sources"][2]["captured_date"] = "2026-01-01"
        bad["rebuild_candidates"][0]["verdict"] = "REBUILD"
        bad["rebuild_candidates"][1]["gate2_source_ids"] = ["SRC_FORECAST_2027"]
        # Unflagged Social=RISING vs Marketplace=FLAT conflict
        bad["trend_themes"][1]["conflict_status"] = "ALIGNED_GROWTH"
        # Ungrounded >$50K lift
        bad["claims"][1]["empirical_sample_n"] = 5
        bad["claims"][1]["named_comparable"] = ""

        res = self.mod.audit_market_brief(bad)
        self.assertEqual(res["status"], "FAIL")
        self.assertIn("SRC_FORECAST_2027", res["stale_sources"])
        codes = {i["code"] for i in res["issues"]}
        self.assertIn("REBUILD_GATE_VIOLATION", codes)
        self.assertIn("REBUILD_STALE_TREND_SOURCE", codes)
        self.assertIn("UNFLAGGED_CHANNEL_LAG", codes)
        self.assertIn("UNGROUNDED_LIFT", codes)

    def test_cli_runs_cleanly(self) -> None:
        r = subprocess.run(
            [sys.executable, str(MI_SCRIPT), "--input", str(self.case_path)],
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("AUDIT STATUS: PASS", r.stdout)


class TestTopDownForwardCover(unittest.TestCase):
    def setUp(self) -> None:
        self.mod = _load_module("forward_cover_receipts", TD_SCRIPT)
        self.case_path = REPO_ROOT / "skills/merch-topdown-plan/examples/sample_mfp_case.json"
        self.case = json.loads(self.case_path.read_text(encoding="utf-8"))

    def test_static_dip_eliminated_with_exact_conservation(self) -> None:
        base = self.mod.simulate_monthly_inventory(
            self.case["monthly_cogs"],
            self.case["opening_stock"],
            self.case["static_baseline_receipts"],
        )
        base_below_1x = [r["month"] for r in base if r["bom_sts"] < 1.0]
        self.assertTrue(len(base_below_1x) > 0, "Synthetic static 50/50 case should exhibit a <1.0x dip")

        fc = self.mod.derive_forward_cover_receipts(
            self.case["monthly_cogs"],
            self.case["opening_stock"],
            self.case["annual_otb_cap"],
            forward_cover_floor=self.case["forward_cover_floor"],
        )
        self.assertTrue(fc["conservation_pass"])
        self.assertEqual(fc["below_1x_months"], [])
        self.assertGreaterEqual(fc["min_bom_sts"], 1.0)
        self.assertGreaterEqual(fc["min_receipt"], 0.0)
        self.assertAlmostEqual(fc["total_receipts"], self.case["annual_otb_cap"], places=2)

    def test_cli_runs_cleanly(self) -> None:
        r = subprocess.run(
            [sys.executable, str(TD_SCRIPT), "--input", str(self.case_path)],
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("conservation=True", r.stdout)


class TestBottomUpUtilities(unittest.TestCase):
    def setUp(self) -> None:
        self.tax = _load_module("classify_taxonomy", TAX_SCRIPT)
        self.bu = _load_module("verify_bu_math", BU_SCRIPT)
        self.case_path = REPO_ROOT / "skills/merch-bottomup-plan/examples/sample_reallocation_case.json"

    def test_taxonomy_precedence_and_override(self) -> None:
        self.assertEqual(self.tax.classify_garment("S1", "Sculpt Bodysuit Legging", "长裤"), "连体衣")
        self.assertEqual(self.tax.classify_garment("S2", "高腰四分裤运动打底", "运动长裤"), "短裤")
        self.assertEqual(self.tax.classify_garment("S3", "High-Waist Yoga Legging", "瑜伽裤"), "长裤")
        self.assertEqual(self.tax.classify_garment("S4", "Miscoded Item", "长裤", {"S4": "短裤"}), "短裤")

    def test_clearance_90pct_round_floor(self) -> None:
        # 333 * 17.77 * 0.90 = 5325.669 -> must floor to 5325.66 (never 5325.67)
        cap = self.bu.clearance_cap_90pct_floor(333, "17.77")
        self.assertEqual(cap, Decimal("5325.66"))
        self.assertEqual(self.bu.clearance_cap_90pct_floor(0, "20.00"), Decimal("0.00"))

    def test_yu_prelaunch_sibling_blocking_and_duplicate_err(self) -> None:
        res = self.bu.evaluate_yu_quarter(
            role="NEW",
            launch_ym=202702,
            quarter_months=(202701, 202702, 202703),
            quarter_cap=10000.0,
            month_inputs=(2500.0, 4000.0, "余"),
        )
        self.assertFalse(res["has_error"])
        self.assertEqual(res["effective"], [0.0, 4000.0, 6000.0])
        self.assertEqual(res["quarter_total"], 10000.0)

        dup = self.bu.evaluate_yu_quarter(
            role="CONT",
            launch_ym=202601,
            quarter_months=(202701, 202702, 202703),
            quarter_cap=10000.0,
            month_inputs=(2000.0, "余", "余"),
        )
        self.assertTrue(dup["has_error"])
        self.assertIsNone(dup["quarter_total"])

    def test_map_floor_and_stock_transfer_gate(self) -> None:
        self.assertEqual(self.bu.check_map_floor(45.0, 38.5)["status"], "PASS")
        self.assertEqual(self.bu.check_map_floor(45.0, 27.0)["status"], "BREACH")

        ok = self.bu.check_stock_transfer_gate(600, 4800.0, 8.0, True, 18500.0)
        self.assertTrue(ok["eligible"])
        self.assertEqual(ok["recommended_units"], 300)

        fail = self.bu.check_stock_transfer_gate(150, 900.0, 7.5, True, 9000.0)
        self.assertFalse(fail["eligible"])
        self.assertEqual(fail["recommended_units"], 0)

    def test_clis_run_cleanly(self) -> None:
        r1 = subprocess.run([sys.executable, str(TAX_SCRIPT), "--demo"], capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(r1.returncode, 0, r1.stderr)
        r2 = subprocess.run([sys.executable, str(BU_SCRIPT), "--input", str(self.case_path)], capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(r2.returncode, 0, r2.stderr)


class TestRepoHygieneAndContracts(unittest.TestCase):
    def test_skill_frontmatter_and_relative_links(self) -> None:
        skills_dir = REPO_ROOT / "skills"
        skill_dirs = sorted(d for d in skills_dir.iterdir() if d.is_dir())
        self.assertEqual(
            [d.name for d in skill_dirs],
            ["merch-bottomup-plan", "merch-market-insights", "merch-topdown-plan"],
        )

        for sd in skill_dirs:
            sm = (sd / "SKILL.md").read_text(encoding="utf-8")
            m = re.match(r"^---\r?\n(.*?)\r?\n---", sm, re.S)
            self.assertIsNotNone(m, f"Missing YAML frontmatter in {sd.name}/SKILL.md")
            fm = m.group(1)
            self.assertRegex(fm, rf"(?m)^name:\s+{re.escape(sd.name)}\s*$")
            self.assertRegex(fm, r"(?m)^description:")

        for md in REPO_ROOT.rglob("*.md"):
            txt = md.read_text(encoding="utf-8")
            for match in re.finditer(r"\[[^\]]+\]\((\.\.?/[^)#]+)\)", txt):
                target = (md.parent / match.group(1)).resolve()
                self.assertTrue(target.exists(), f"Broken link in {md.relative_to(REPO_ROOT)}: {match.group(1)}")

    def test_assets_and_examples_parse(self) -> None:
        for jf in REPO_ROOT.rglob("*.json"):
            json.loads(jf.read_text(encoding="utf-8"))
        schema_csv = REPO_ROOT / "skills/merch-bottomup-plan/assets/worklist_15col_schema.csv"
        with schema_csv.open(encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 19)
        self.assertEqual(sum(1 for r in rows if r["visibility"] == "Visible"), 15)
        self.assertEqual(sum(1 for r in rows if r["visibility"] == "Hidden"), 4)

    def test_sample_workbook_and_visual_gallery(self) -> None:
        wb_path = REPO_ROOT / "examples/acme_activewear_2027_plan.xlsx"
        self.assertTrue(wb_path.exists(), "Missing sample Excel workbook")

        expected_sheets = [
            "01_Executive_Summary",
            "02_TopDown_ForwardCover",
            "03_Merchant_Worklist_Q1",
            "04_MAP_Pricing_Governance",
            "05_Stock_Transfer_Shortlist",
            "06_Market_Rebuild_Triage",
        ]
        excel_errors = {"#REF!", "#DIV/0!", "#VALUE!", "#NAME?", "#N/A", "#NUM!", "#NULL!"}
        formula_count = 0
        found_errors = []

        with zipfile.ZipFile(wb_path, "r") as zf:
            wb_xml = ET.fromstring(zf.read("xl/workbook.xml"))
            sheet_names = [
                el.attrib["name"]
                for el in wb_xml.iter()
                if el.tag.endswith("}sheet") and "name" in el.attrib
            ]
            self.assertEqual(sheet_names, expected_sheets)

            for fn in zf.namelist():
                if fn.startswith("xl/worksheets/sheet") and fn.endswith(".xml"):
                    root = ET.fromstring(zf.read(fn))
                    for el in root.iter():
                        if el.tag.endswith("}f"):
                            formula_count += 1
                        elif el.tag.endswith("}c") and el.attrib.get("t") == "e":
                            found_errors.append(f"{fn}:{el.attrib.get('r')}")
                        elif el.tag.endswith("}v") and el.text and el.text.strip() in excel_errors:
                            found_errors.append(f"{fn}:{el.text}")

        self.assertGreaterEqual(formula_count, 50, f"Expected live formulas in workbook, got {formula_count}")
        self.assertEqual(found_errors, [], f"Excel formula errors found: {found_errors}")

        expected_assets = [
            "assets/executive_summary_preview.svg",
            "assets/executive_summary_preview.zh-CN.svg",
            "assets/forward_cover_comparison.svg",
            "assets/forward_cover_comparison.zh-CN.svg",
            "assets/merchant_worklist_preview.svg",
            "assets/merchant_worklist_preview.zh-CN.svg",
            "assets/governance_pricing_transfer.svg",
            "assets/governance_pricing_transfer.zh-CN.svg",
            "assets/market_rebuild_triage.svg",
            "assets/market_rebuild_triage.zh-CN.svg",
            "assets/social_preview.png",
        ]
        for rel in expected_assets:
            p = REPO_ROOT / rel
            self.assertTrue(p.exists(), f"Missing visual gallery asset: {rel}")
            if p.suffix == ".svg":
                ET.fromstring(p.read_text(encoding="utf-8"))

    def test_zero_private_leaks(self) -> None:
        leak_rules = [
            ("PRIVATE_LAN_IP", re.compile(r"\b192\.168\.\d+\.\d+\b|\b10\.\d+\.\d+\.\d+\b")),
            ("LOCAL_WIN_PATH", re.compile(r"[A-Za-z]:\\")),
            ("BEARER_OR_KEY", re.compile(r"(?i)(ghp_[a-z0-9]{20,}|sk-[a-z0-9]{20,}|bearer\s+(?!<)[a-z0-9_\-\.]{16,})")),
        ]
        binary_exts = {".png", ".jpg", ".jpeg", ".gif", ".ico", ".webp", ".pdf"}
        for p in REPO_ROOT.rglob("*"):
            if not p.is_file() or ".git" in p.parts or "__pycache__" in p.parts:
                continue
            self.assertFalse(p.name.endswith(".env") and not p.name.endswith(".example"), f"Real .env file found: {p}")
            if p.name == "test_skills_suite.py" or p.suffix.lower() in binary_exts:
                continue
            if p.suffix.lower() == ".xlsx":
                with zipfile.ZipFile(p, "r") as zf:
                    for member in zf.namelist():
                        if member.endswith((".xml", ".rels")):
                            txt = zf.read(member).decode("utf-8", errors="ignore")
                            for label, pat in leak_rules:
                                self.assertIsNone(
                                    pat.search(txt),
                                    f"Public leak [{label}] detected in {p.relative_to(REPO_ROOT)}::{member}",
                                )
                continue
            txt = p.read_text(encoding="utf-8", errors="ignore")
            for label, pat in leak_rules:
                self.assertIsNone(
                    pat.search(txt),
                    f"Public leak [{label}] detected in {p.relative_to(REPO_ROOT)}",
                )


if __name__ == "__main__":
    unittest.main()
