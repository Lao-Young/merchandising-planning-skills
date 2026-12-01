# Retail Merchandising Planning Skills

**English** | [简体中文](./README.zh-CN.md)

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-Claude%20%7C%20Codex%20%7C%20Cursor%20%7C%20Antigravity-emerald)](https://agentskills.io)
[![Sample Workbook](https://img.shields.io/badge/Sample%20Excel-6%20Live%20Tabs-0F766E)](./examples/acme_activewear_2027_plan.xlsx)

**Turn AI into a disciplined merchandising planner that delivers boardroom-ready Excel workbooks, stock-cover schedules, and pricing audits—not guesswork.**

Built for multi-channel retail and apparel teams (DTC, marketplaces, social commerce, wholesale, and brick-and-mortar), this open-source skill pack covers the full seasonal planning cycle from **market signal review** to **financial & OTB lock** to **style-level quarterly worklists**—using your own data, zero paid APIs, and zero external Python packages.

![Acme Activewear 2027 Annual Plan — Executive Health Readout](./assets/executive_summary_preview.svg)

> **Try it in 60 seconds:** Download the interactive synthetic workbook [**`acme_activewear_2027_plan.xlsx`**](./examples/acme_activewear_2027_plan.xlsx) (6 tabs with live Excel formulas for fictional brand *Acme Activewear*). Edit any yellow cell—change the forward-cover floor, type `"REM"` or `"余"` in a merchant worklist month, or lower a channel price—and watch the stockout alerts, pre-launch blocks, and MAP flags update automatically.

---

## What You Can Ask Your AI (Prompt → Deliverable)

Once installed, ask your AI assistant in plain English or Chinese—each request maps to a concrete merchandising deliverable:

| What You Ask | Deliverable Produced | Sample Tab |
|---|---|---|
| *"Review our trend decks, search curves, and 1–3 star reviews before setting 2027 targets."* | **Market Signal Brief** separating aligned demand from social-only hype, flagging stale reports | [Tab 06](./examples/acme_activewear_2027_plan.xlsx) |
| *"Should we rebuild declining style ACME-LEG-OLD01 or redirect that OTB to a new style?"* | **3-Gate Rebuild Decision Card** (`REBUILD` vs. `HARVEST TO NET-NEW` vs. `EXIT`) | [Tab 06](./examples/acme_activewear_2027_plan.xlsx) |
| *"Check whether our annual arrival plan will stock out mid-year inside the same budget."* | **12-Month Forward-Cover Receipt Schedule** eliminating stockout dips without raising OTB | [Tab 02](./examples/acme_activewear_2027_plan.xlsx) |
| *"Turn our approved Top-Down plan into Q1 worklists our merchants can edit weekly."* | **15-Column Quarterly Merchant Worklist** with yellow input cells, pre-launch lock, and open gaps | [Tab 03](./examples/acme_activewear_2027_plan.xlsx) |
| *"Audit Amazon and Social net prices against DTC to catch margin-eroding promos."* | **Standalone Cross-Channel MAP Governance Sheet** flagging `<80%` floor breaches | [Tab 04](./examples/acme_activewear_2027_plan.xlsx) |
| *"Find excess warehouse stock we can shift to fast-selling channels before markdowns."* | **5-Criterion Stock Transfer Shortlist** with exact units and inventory cost to move | [Tab 05](./examples/acme_activewear_2027_plan.xlsx) |

---

## Four Everyday Retail Decisions This Solves

### 1. Annual OTB & Inventory Planning — Stop Mid-Year Stockouts Inside the Same Budget
Splitting annual receipts into two static drops (50% Spring / 50% Fall) routinely drains stock ahead of seasonal peaks. Planning receipts forward from next-month sales keeps beginning stock healthy every month without adding a single dollar to the buying cap.

![Monthly Stock Cover: Static 50/50 Receipts vs. Forward-Cover Schedule](./assets/forward_cover_comparison.svg)

- **Before (Static 50/50 receipts)**: Month 3 falls to `0.37x` cover, Month 8 drops to `0.42x`, and Month 9 hits `-0.52x` (negative stock).
- **After (Forward-cover at `1.80x` floor)**: **Zero stockout months all year** inside the exact same `$1.24M` buying cap and `$120K` year-end inventory. *(See `02_TopDown_ForwardCover` in [acme_activewear_2027_plan.xlsx](./examples/acme_activewear_2027_plan.xlsx) or run [`forward_cover_receipts.py`](./skills/merch-topdown-plan/scripts/forward_cover_receipts.py).)*

---

### 2. Quarterly Style Execution — Clean Merchant Sheets Without Fake 100% Allocation
Generic AI spreadsheets cram 40 columns onto one sheet and invent numbers for inactive styles just to hit 100% fill. These skills lock a consistent **15-column daily worklist** (`+4` hidden formula columns) where merchants only touch yellow cells and genuine growth gaps stay visibly open.

![Q1 Merchant Worklist — 15-Column Daily Input Grid](./assets/merchant_worklist_preview.svg)

- **Pre-launch auto-lock**: An accidental `$2,500` January input on a February launch (`NEW-27Q1-01`) is automatically zeroed and flagged—never leaking into Q1 revenue.
- **Auto-remainder (`"REM"` / `"余"`)**: Type `"REM"` or `"余"` in any single month to auto-fill the exact remaining quarter budget; typing it twice triggers an instant error flag.
- **Hard 90% clearance cap & honest open gaps**: Clearance stays strictly within on-hand stock (`$5,325.66` cap on `ACME-CLR-01`), and `NEW-27Q1-OPEN` stays `$0` so human merchants choose what fills the `$102K` open Q1 gap.

---

### 3. Multi-Channel Pricing Discipline & Excess Inventory Reallocation
When marketplace or social-commerce promos undercut DTC, full-price conversion collapses—yet burying pricing checks and warehouse transfers inside a buyer's daily sheet ruins usability. Both live on **dedicated governance tabs** ready for leadership sign-off.

![Cross-Channel MAP Pricing Floor & 5-Criterion Stock Transfer Governance](./assets/governance_pricing_transfer.svg)

- **MAP Pricing Monitor (`Tab 04`)**: Anchors every channel against DTC realized net price (`≥80%` floor). Immediately flags `ACME-CORE-01` (`$27.00 / 60.0%` on Social — `-$9.00` below floor) and `ACME-SHRT-03` (`72.1%` — `-$2.70` below floor) before stacked creator coupons erode margin.
- **5-Criterion Stock Transfer Shortlist (`Tab 05`)**: Filters excess stock through 5 strict commercial gates (`≥200` units, `≥$1,500` cost, `≥6.0` months cover, active continuing target, `≥$10K` target YTD sales)—clearing **`700 units` (`$5,680` cost)** to move before markdown season while holding low-value or exiting styles.

---

### 4. Rebuild vs. Net-New Triage — Stop Burning OTB on Fading Legacy Styles
When a former bestseller drops, teams often assume a quick restock will bring sales back. The Market Signal & 3-Gate Triage checks internal root cause, current trend direction, and cannibalization by newer styles before any rebuild budget is approved.

![Market Signal Brief & 3-Gate Legacy Rebuild Triage](./assets/market_rebuild_triage.svg)

- **Separates real demand from social hype**: Flags `TREND-02` (Social `RISING` vs. Marketplace `FLAT`) as a **Channel Lag Warning → Test Capsule Only**, preventing premature mass-market overbuys.
- **3-Gate Rebuild discipline**: Approves `ACME-BRA-CORE04` (`3/3 PASS` — dip caused by an 11-week size stockout), while blocking `ACME-LEG-OLD01` (`$135K` — fading contrast-mesh aesthetic cannibalized by clean-seam leggings) and `ACME-TOP-OLD07` (`$48K` — poor fit returns), protecting **`$183,000` in OTB** for rising net-new slots.

---

## How the Three Stages Fit Together

```mermaid
flowchart LR
    M["1. Market & Trend Signal\n(merch-market-insights)"] --> TD["2. Top-Down Plan\n(merch-topdown-plan)"]
    M --> BU["3. Bottom-Up Execution\n(merch-bottomup-plan)"]
    TD --> BU
    M --- M1["Trends · Seasonality · Competitor Pricing · Customer Feedback · 3-Gate Rebuild"]
    TD --- TD1["Revenue & Margin · Category Mix · Price Bands · Monthly Stock Cover"]
    BU --- BU1["15-Col Worklists · Cross-Channel MAP Pricing · 5-Gate Stock Transfers"]
    BU --> A["Independent Review & Visual Sheet Check"]
    A --> O["Unit-Cost Check & Order Meeting"]
```

| Skill | Core Deliverables & Checks | When to Use It | Guide |
|---|---|---|---|
| **1. Market & Trend Insights** | Evidence-graded trend brief, freshness & channel-lag checks, competitor price-tier white space, customer defect mining, 3-Gate Rebuild triage | Before setting seasonal targets, or when deciding what new styles fill open budget gaps | [`merch-market-insights`](./skills/merch-market-insights/SKILL.md) |
| **2. Top-Down Planning** | Annual/seasonal revenue & margin spine, role-based category mix, price-band grids, monthly forward-cover receipt schedules | Before assigning individual styles, so finance and inventory guardrails are locked first | [`merch-topdown-plan`](./skills/merch-topdown-plan/SKILL.md) |
| **3. Bottom-Up Planning** | Executive YoY summary, 15-column quarterly merchant worklists, standalone MAP pricing monitor, 5-criterion stock transfer shortlist, visual QA | Once Top-Down targets are signed off and teams need weekly execution workbooks | [`merch-bottomup-plan`](./skills/merch-bottomup-plan/SKILL.md) |

### Why Teams Adopt This Over Generic AI Spreadsheets
- **Bring your own data, zero paid API lock-in**: Works with any CSV, Excel export, PDF trend deck, search curve, or review export you already own.
- **Zero heavy setup (Windows & macOS)**: All included calculators and auditors run on standard Python 3.10+ with no external packages to install.
- **Unbranded, stakeholder-clean deliverables**: No tool watermarks or promo footers injected into executive sheets; inherited financial tabs stay untouched and verified before sign-off.

---

## Getting Started

### 1. Install Into Your AI Assistant
Works across **Claude Code, Codex, Cursor, Antigravity**, and other Agent Skills tools:

```bash
npx skills add Lao-Young/merchandising-planning-skills
```

Or copy the skill folders manually:

```bash
git clone https://github.com/Lao-Young/merchandising-planning-skills.git
cp -r merchandising-planning-skills/skills/merch-market-insights <your-workspace>/.agents/skills/
cp -r merchandising-planning-skills/skills/merch-topdown-plan    <your-workspace>/.agents/skills/
cp -r merchandising-planning-skills/skills/merch-bottomup-plan   <your-workspace>/.agents/skills/
```

### 2. Inspect the Sample Workbook or Run the Calculators (Optional)
- **Excel Sample**: Open [`examples/acme_activewear_2027_plan.xlsx`](./examples/acme_activewear_2027_plan.xlsx) directly in Excel, LibreOffice, or Google Sheets.
- **Command-line Calculators** (standard Python 3.10+, zero extra packages):

```bash
# Compare static 50/50 receipts against a forward-cover schedule
python skills/merch-topdown-plan/scripts/forward_cover_receipts.py \
  --input skills/merch-topdown-plan/examples/sample_mfp_case.json

# Audit a market brief for stale sources, channel conflicts, and 3-gate rebuild rules
python skills/merch-market-insights/scripts/audit_market_brief.py \
  --input skills/merch-market-insights/examples/sample_activewear_signal.json

# Verify garment taxonomy rules, 90% clearance caps, MAP floors, and transfer gates
python skills/merch-bottomup-plan/scripts/classify_taxonomy.py --demo
python skills/merch-bottomup-plan/scripts/verify_bu_math.py \
  --input skills/merch-bottomup-plan/examples/sample_reallocation_case.json
```

<details>
<summary><b>Repository layout and automated test suite (for developers)</b></summary>

```text
merchandising-planning-skills/
├── README.md                                  # English overview
├── README.zh-CN.md                            # Simplified Chinese overview
├── LICENSE
├── assets/                                    # EN + ZH boardroom SVG previews & social banner
├── examples/
│   └── acme_activewear_2027_plan.xlsx         # 6-tab interactive synthetic Excel sample
├── skills/
│   ├── merch-market-insights/                 # Market & trend review (guide, templates, auditor)
│   ├── merch-topdown-plan/                    # Top-down financial & stock plan (guide, calculator)
│   └── merch-bottomup-plan/                   # Bottom-up workbooks & pricing rules (guide, checkers)
└── tests/
    └── test_skills_suite.py                   # Run: python -m unittest discover -s tests -v
```
</details>

---

## Scope & Decision Boundary

These skills help retail teams organize market evidence, financial targets, style worklists, and pricing/transfer checks for planning meetings. Every sample dataset and workbook in this repository uses **100% synthetic data**. Passing any automated check never replaces commercial sign-off, supplier costing, or purchase order approval.

## License

[MIT License](./LICENSE)
