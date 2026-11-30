# Retail Merchandising Planning Skills

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-Claude%20%7C%20Codex%20%7C%20Cursor%20%7C%20Antigravity-emerald)](https://agentskills.io)
[![Zero Dependencies](https://img.shields.io/badge/Python-3.10%2B%20Stdlib%20Only-green)](./tests/test_skills_suite.py)

Battle-tested **Agent Skills**, reference contracts, and zero-dependency Python utilities for **multi-channel apparel & retail seasonal merchandising planning**—from annual Top-Down financial & inventory modeling (`TD-1` → `TD-6.2`) to Bottom-Up SPU allocation, cross-channel MAP pricing governance, and physical stock transfer planning (`BU-1` → `BU-5`).

Built from real multi-channel e-commerce operations (DTC/Shopify, Amazon FBA, and Social Commerce) to eliminate spreadsheet drift, static-arrival stockouts, fabricated 100%-fill allocations, and silent Excel COM corruption.

---

## End-to-End Architecture

```mermaid
flowchart LR
    A["Historical Actuals & Inventory"] --> B["merch-topdown-plan (TD-1 to TD-6.2)"]
    B --> B1["Revenue, COGS, GM% & Role Mix"]
    B --> B2["Oracle MFP Forward-Cover BOM Floors"]
    B --> B3["Price-Band Parity & Sealed SHA-256"]
    B3 --> C["merch-bottomup-plan (BU-1 to BU-5)"]
    C --> C1["15-Col Merchant Quarterly Worklists"]
    C --> C2["Cross-Channel MAP Pricing Governance"]
    C --> C3["5-Criterion Stock Transfer Shortlist"]
    C1 --> D["Cross-Provider R4 Audit & PNG Gate"]
    C2 --> D
    C3 --> D
    D --> E["Downstream Unit-Profit & Order Review"]
```

---

## Skills Catalog

| Skill | Scope | Included Tools & Templates | When to Use |
|---|---|---|---|
| **[`merch-topdown-plan`](./skills/merch-topdown-plan/SKILL.md)** | Annual & seasonal Top-Down financial, category mix, price-band, and inventory plan (`TD-1` → `TD-6.2`) | • [Oracle MFP Forward-Cover Calculator](./skills/merch-topdown-plan/scripts/forward_cover_receipts.py)<br>• [TD Gate Checklist JSON](./skills/merch-topdown-plan/assets/td_gate_checklist.json)<br>• [Synthetic MFP Worked Case](./skills/merch-topdown-plan/examples/sample_mfp_case.json)<br>• [MFP Benchmarks](./skills/merch-topdown-plan/references/mfp_forward_cover.md) & [Excel COM Hygiene](./skills/merch-topdown-plan/references/excel_com_hygiene.md) | Building or refreshing a brand's seasonal financial & OTB inventory plan before SPU-level allocation. |
| **[`merch-bottomup-plan`](./skills/merch-bottomup-plan/SKILL.md)** | Multi-channel Bottom-Up SPU workbooks, YoY summaries, MAP pricing & stock transfer governance (`BU-1` → `BU-5`) | • [Garment Taxonomy Classifier](./skills/merch-bottomup-plan/scripts/classify_taxonomy.py)<br>• [Clearance 90% Cap & `"余"` Remainder Verifier](./skills/merch-bottomup-plan/scripts/verify_bu_math.py)<br>• [15-Col Worklist Schema CSV](./skills/merch-bottomup-plan/assets/worklist_15col_schema.csv)<br>• [Synthetic Reallocation & MAP Case](./skills/merch-bottomup-plan/examples/sample_reallocation_case.json)<br>• [Workbook Spec](./skills/merch-bottomup-plan/references/bu_workbook_spec.md) & [Reallocation/Audit Gates](./skills/merch-bottomup-plan/references/reallocation_and_audit_gates.md) | Turning a sealed Top-Down plan into merchant-ready quarterly worklists, channel rollups, and governance tabs without touching inherited Top-Down sheets. |

---

## Core Design Principles

1. **Oracle MFP Forward-Cover Over Static `50/50` Splits** — Derive monthly receipts directly from next-month COGS (`1.5×` NEW / `1.8×` Continuing BOM floors) inside fixed annual OTB caps and year-end stock targets, eliminating mid-year `< 1.0×` stockout troughs.
2. **Evidence-Bounded Reallocation (Zero Synthetic Fill)** — Never blindly copy prior-year shares to fake 100% workbook fill. Allocate only active, in-stock SPUs inside positive open `category × month` room, cap physical-stock clearance at `90%` with whole-cent `ROUND_FLOOR`, and preserve genuine growth gaps for human merchants.
3. **Cross-Channel MAP & Transfer Governance Separate from Worklists** — Keep daily merchant quarterly worklists clean (`15` visible columns + `4` hidden helpers) while isolating Unified MSRP / `≥80%` MAP floor monitoring and 5-criterion physical stock transfer shortlists on standalone governance tabs.
4. **Non-Vacuous Gates & Cross-Provider R4 Audit** — Every milestone requires pinned SHA-256 hashes, `0` diffs on untouched inherited sheets, rendered PNG visual inspection, and an independent audit run on a **different model provider** than the author (`0` P0 / `0` P1 / `0` P2).
5. **Clean Separation of Methodology & Private Workspace Bindings** — These skills stay 100% brand- and schema-agnostic; workspace-specific database tables, brand codes, and proprietary calculators stay in your private workspace's local docs.

---

## Quick Start

### Install Into Your AI Agent Workspace
Copy either or both skill folders into your agent's skills directory (`.agents/skills/`, `.claude/skills/`, or `.cursor/skills/`):

```bash
git clone https://github.com/Lao-Young/merchandising-planning-skills.git
cp -r merchandising-planning-skills/skills/merch-topdown-plan  <your-workspace>/.agents/skills/
cp -r merchandising-planning-skills/skills/merch-bottomup-plan <your-workspace>/.agents/skills/
```

### Run the Included Zero-Dependency Python Utilities
All scripts use Python's standard library only (Python 3.10+, no `pip install` required):

```bash
# 1. Compare static 50/50 arrivals vs Oracle MFP Forward-Cover BOM floors on the synthetic case
python skills/merch-topdown-plan/scripts/forward_cover_receipts.py \
  --input skills/merch-topdown-plan/examples/sample_mfp_case.json

# 2. Run the garment taxonomy precedence classifier (one-piece -> shorts -> pants)
python skills/merch-bottomup-plan/scripts/classify_taxonomy.py --demo

# 3. Verify 90% whole-cent ROUND_FLOOR clearance cap, 80% MAP floor, and "余" remainder blocking
python skills/merch-bottomup-plan/scripts/verify_bu_math.py \
  --input skills/merch-bottomup-plan/examples/sample_reallocation_case.json

# 4. Run the full test & skill-hygiene validation suite
python -m unittest discover -s tests -v
```

---

## Repository Structure

```text
merchandising-planning-skills/
├── README.md
├── LICENSE
├── skills/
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

These skills produce **financial planning guardrails, SPU allocation drafts, and governance diagnostics**. Passing technical validation gates (`G1–G5` / `R4`) never substitutes for human commercial sign-off, factory quote verification, or purchase order approval.

## License

[MIT License](./LICENSE)
