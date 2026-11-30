# Retail Merchandising Planning Skills

**English** | [简体中文](./README.zh-CN.md)

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-Claude%20%7C%20Codex%20%7C%20Cursor%20%7C%20Antigravity-emerald)](https://agentskills.io)
[![Zero Dependencies](https://img.shields.io/badge/Python-3.10%2B%20Stdlib%20Only-green)](./tests/test_skills_suite.py)

Battle-tested **Agent Skills**, governance contracts, and zero-dependency Python utilities for **end-to-end multi-channel retail & apparel merchandising planning**—from pluggable external **Market & Trend Signal** (`M1` → `M5`), to annual **Top-Down Financial & Oracle MFP Forward-Cover Inventory Modeling** (`TD-1` → `TD-6.2`), to **Bottom-Up SPU Workbooks, Cross-Channel MAP Pricing & Stock Transfer Governance** (`BU-1` → `BU-5`).

Built from real multi-channel retail and e-commerce operations (e.g., DTC, marketplaces, social commerce, and wholesale/retail) to eliminate spreadsheet drift, static-arrival stockouts, ungrounded trend hype, fabricated 100%-fill allocations, and silent Excel COM corruption.

---

## End-to-End 3-Pillar Architecture

```mermaid
flowchart LR
    M["1. merch-market-insights (M1-M5)"] --> TD["2. merch-topdown-plan (TD-1 to TD-6.2)"]
    M --> BU["3. merch-bottomup-plan (BU-1 to BU-5)"]
    TD --> BU
    M --- M1["M1 Trending · M2 Seasonality · M3 Price Tiers · M4 VoC · M5 3-Gate Rebuild"]
    TD --- TD1["Revenue/GM% · Role Mix · Price-Band Parity · Oracle MFP Forward-Cover"]
    BU --- BU1["15-Col Worklists · Cross-Channel MAP Pricing · Stock Transfers"]
    BU --> A["Cross-Provider R4 Audit & PNG Visual Gate"]
    A --> O["Downstream Unit-Profit & Order Review"]
```

---

## Skills Catalog

| Skill | Scope | Included Tools & Templates | When to Use |
|---|---|---|---|
| **[`merch-market-insights`](./skills/merch-market-insights/SKILL.md)** | Pluggable external **Trend Intelligence (`M1`)**, seasonality (`M2`), competitor price tiers (`M3`), VoC pain points (`M4`), and **3-Gate Rebuild Triage (`M5`)** | • [Market Brief Auditor CLI](./skills/merch-market-insights/scripts/audit_market_brief.py)<br>• [Pluggable Source Registry Template](./skills/merch-market-insights/assets/source_registry_template.json)<br>• [Market Brief Schema](./skills/merch-market-insights/assets/market_signal_brief_template.json) & [Worked Example](./skills/merch-market-insights/examples/sample_activewear_signal.json)<br>• [Source Grading](./skills/merch-market-insights/references/source_governance_and_grading.md) & [3-Gate Rebuild](./skills/merch-market-insights/references/rebuild_three_gate.md) | Validating category trends, MSRP ceilings, customer pain points, and rebuild vs. net-new decisions before `TD` or when filling `BU` open gaps. |
| **[`merch-topdown-plan`](./skills/merch-topdown-plan/SKILL.md)** | Annual & seasonal Top-Down financial, category mix, price-band, and inventory plan (`TD-1` → `TD-6.2`) | • [Oracle MFP Forward-Cover Calculator](./skills/merch-topdown-plan/scripts/forward_cover_receipts.py)<br>• [TD Gate Checklist JSON](./skills/merch-topdown-plan/assets/td_gate_checklist.json)<br>• [Synthetic MFP Worked Case](./skills/merch-topdown-plan/examples/sample_mfp_case.json)<br>• [MFP Benchmarks](./skills/merch-topdown-plan/references/mfp_forward_cover.md) & [Excel COM Hygiene](./skills/merch-topdown-plan/references/excel_com_hygiene.md) | Building or refreshing a brand's seasonal financial & OTB inventory plan before SPU-level allocation. |
| **[`merch-bottomup-plan`](./skills/merch-bottomup-plan/SKILL.md)** | Multi-channel Bottom-Up SPU workbooks, YoY summaries, MAP pricing & stock transfer governance (`BU-1` → `BU-5`) | • [Garment Taxonomy Classifier](./skills/merch-bottomup-plan/scripts/classify_taxonomy.py)<br>• [Clearance 90% Cap & `"余"` Remainder Verifier](./skills/merch-bottomup-plan/scripts/verify_bu_math.py)<br>• [15-Col Worklist Schema CSV](./skills/merch-bottomup-plan/assets/worklist_15col_schema.csv)<br>• [Synthetic Reallocation & MAP Case](./skills/merch-bottomup-plan/examples/sample_reallocation_case.json)<br>• [Workbook Spec](./skills/merch-bottomup-plan/references/bu_workbook_spec.md) & [Reallocation/Audit Gates](./skills/merch-bottomup-plan/references/reallocation_and_audit_gates.md) | Turning a sealed Top-Down plan into merchant-ready quarterly worklists, channel rollups, and governance tabs without touching inherited Top-Down sheets. |

---

## Pluggable Source Model (`merch-market-insights`)

Users never need a fixed paid tool stack. Register any mix of free, paid, or local research sources in `source_registry_template.json`—the skill normalizes them, enforces freshness TTLs, applies `T1`–`T4` reliability weighting, and flags cross-channel conflicts explicitly:

| Reliability Tier | Example Sources Users Can Plug In | Commercial Role |
|---|---|---|
| **`T1` Hard Panels** | Marketplace BSR/sales panels (Helium 10, Jungle Scout, Circana), Google Trends 3-yr indices | Seasonality timing, price-tier distribution, mass-market demand confirmation |
| **`T2` Curated Forecasts** | WGSN, Edited, Trendalytics, NotebookLM trend packs, structured competitor catalog scrapes | 6–18m silhouette/fabric/color lifecycle (`M1`) & MSRP ceiling benchmarks |
| **`T3` Social & VoC** | TikTok Creative Center, Pinterest Trends, Reddit, YouTube comments, 1–3★ reviews | Leading-edge trend signals & product-spec pain points (never sizes marketplace OTB alone) |
| **`T4` Anecdotal** | Single articles, creator videos, trade-show notes | Early `HYPOTHESIS` only; requires `T1`/`T2` corroboration before budget commitment |

---

## Live Tool Output Previews

<details>
<summary><b>Preview 1 — Oracle MFP Forward-Cover Eliminating Mid-Year Stockout Dips (<code>forward_cover_receipts.py</code>)</b></summary>

```text
Case: Acme Activewear - Continuing Cohort (Synthetic Example) (Floor T = 1.8x)
Opening Stock F = $220,000.00 | Annual OTB Cap E = $1,240,000.00 | Annual COGS = $1,340,000.00 | Dec EOM = $120,000.00
Static Baseline <1.0x months : [3, 8, 9]
Forward-Cover  <1.0x months : None (min BOM STS = 1.80x, conservation=True)

Month |     COGS | Static Rec | Static BOM_STS | FC Rec     | FC BOM_STS |   FC EOM
--------------------------------------------------------------------------------------
  M01 |   85,000 |          0 |          2.59x |     30,600 |      2.59x |  165,600
  M03 |  115,000 |    620,000 |          0.37x |    142,000 |      1.80x |  234,000
  M08 |   95,000 |          0 |          0.42x |    113,000 |      1.80x |  189,000
  M09 |  105,000 |    620,000 |         -0.52x |    114,000 |      1.80x |  198,000
  M12 |  105,000 |          0 |          2.14x |     36,000 |      1.80x |  120,000
```
*Same `$1.24M` annual OTB cap and `$120K` year-end closing stock—zero stockout troughs.*
</details>

<details>
<summary><b>Preview 2 — Auditing Pluggable Market Signals, Channel-Lag Conflicts & 3-Gate Rebuilds (<code>audit_market_brief.py</code>)</b></summary>

```text
Brief: Acme Activewear - 2027 H1 Market Signal Brief (Synthetic Example) (as_of=2026-11-30)
Sources: 5 (stale=0) | Claims: 2 | Themes: 3 | Rebuild Checks: 2
Detected Channel-Lag Conflicts: 1
AUDIT STATUS: PASS
```
*Automatically catches stale sources (`STALE_REFERENCE`), `T3` Social vs. `T1` Marketplace divergence (`CHANNEL_LAG_OR_HYPE`), unlabeled or single-source `DATA-BACKED` claims, ungrounded `>$50K` lift estimates, and `REBUILD` approvals that fail any of the 3 gates.*
</details>

---

## Core Design Principles

1. **Graded, Pluggable Market Signals (Zero Trend Hype)** — Separate leading social velocity (`T3`) from mass-marketplace reality (`T1`), auto-flag stale decks, require counter-evidence on `DATA-BACKED` claims, and enforce the **3-Gate Rebuild Check** before reviving declining styles.
2. **Oracle MFP Forward-Cover Over Static `50/50` Splits** — Derive monthly receipts directly from next-month COGS (`1.5×` NEW / `1.8×` Continuing BOM floors) inside fixed annual OTB caps and year-end stock targets.
3. **Evidence-Bounded Reallocation (Zero Synthetic Fill)** — Allocate only active, in-stock SPUs inside positive open `category × month` room, cap physical-stock clearance at `90%` with whole-cent `ROUND_FLOOR`, and preserve genuine growth gaps for human merchants.
4. **Standalone Cross-Channel MAP & Transfer Governance** — Keep daily merchant quarterly worklists clean (`15` visible columns + `4` hidden helpers) while isolating Unified MSRP / `≥80%` MAP floor checks and 5-criterion physical stock transfers on dedicated tabs.
5. **Non-Vacuous Gates & Cross-Provider R4 Audit** — Every milestone requires pinned SHA-256 hashes, `0` diffs on untouched inherited sheets, PNG visual inspection, and an independent audit on a **different model provider** than the author (`0` P0 / `0` P1 / `0` P2).

---

## Quick Start

### Install Into Your AI Agent Workspace
Copy any or all skill folders into your agent's skills directory (`.agents/skills/`, `.claude/skills/`, or `.cursor/skills/`):

```bash
git clone https://github.com/Lao-Young/merchandising-planning-skills.git
cp -r merchandising-planning-skills/skills/merch-market-insights <your-workspace>/.agents/skills/
cp -r merchandising-planning-skills/skills/merch-topdown-plan    <your-workspace>/.agents/skills/
cp -r merchandising-planning-skills/skills/merch-bottomup-plan   <your-workspace>/.agents/skills/
```

### Run the Included Zero-Dependency Python Utilities
All scripts use Python's standard library only (Python 3.10+, no `pip install` required):

```bash
# 1. Audit a pluggable market-signal brief (M1-M5, staleness, conflicts, 3-gate rebuilds)
python skills/merch-market-insights/scripts/audit_market_brief.py \
  --input skills/merch-market-insights/examples/sample_activewear_signal.json

# 2. Compare static 50/50 arrivals vs Oracle MFP Forward-Cover BOM floors
python skills/merch-topdown-plan/scripts/forward_cover_receipts.py \
  --input skills/merch-topdown-plan/examples/sample_mfp_case.json

# 3. Run the garment taxonomy precedence classifier (one-piece -> shorts -> pants)
python skills/merch-bottomup-plan/scripts/classify_taxonomy.py --demo

# 4. Verify 90% whole-cent ROUND_FLOOR clearance cap, 80% MAP floor, and "余" remainder blocking
python skills/merch-bottomup-plan/scripts/verify_bu_math.py \
  --input skills/merch-bottomup-plan/examples/sample_reallocation_case.json

# 5. Run the full test & public-hygiene validation suite
python -m unittest discover -s tests -v
```

---

## Repository Structure

```text
merchandising-planning-skills/
├── README.md
├── LICENSE
├── skills/
│   ├── merch-market-insights/
│   │   ├── SKILL.md
│   │   ├── references/
│   │   │   ├── source_governance_and_grading.md
│   │   │   └── rebuild_three_gate.md
│   │   ├── scripts/
│   │   │   └── audit_market_brief.py
│   │   ├── assets/
│   │   │   ├── source_registry_template.json
│   │   │   └── market_signal_brief_template.json
│   │   └── examples/
│   │       └── sample_activewear_signal.json
│   ├── merch-topdown-plan/
│   │   ├── SKILL.md
│   │   ├── references/
│   │   │   ├── mfp_forward_cover.md
│   │   │   └── excel_com_hygiene.md
│   │   ├── scripts/
│   │   │   └── forward_cover_receipts.py
│   │   ├── assets/
│   │   │   └── td_gate_checklist.json
│   │   └── examples/
│   │       └── sample_mfp_case.json
│   └── merch-bottomup-plan/
│       ├── SKILL.md
│       ├── references/
│       │   ├── bu_workbook_spec.md
│       │   └── reallocation_and_audit_gates.md
│       ├── scripts/
│       │   ├── classify_taxonomy.py
│       │   └── verify_bu_math.py
│       ├── assets/
│       │   └── worklist_15col_schema.csv
│       └── examples/
│           └── sample_reallocation_case.json
└── tests/
    └── test_skills_suite.py
```

---

## Commercial Boundary

These skills produce **graded market briefs, financial planning guardrails, SPU allocation drafts, and governance diagnostics**. Passing technical validation gates (`G1–G5` / `R4`) never substitutes for human commercial sign-off, factory quote verification, or purchase order approval.

## License

[MIT License](./LICENSE)
