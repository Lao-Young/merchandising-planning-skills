---
name: merch-bottomup-plan
description: >-
  Build, visually verify, and seal multi-channel Bottom-Up seasonal merchandising
  workbooks (15-column merchant quarterly worklists, YoY channel & brand summaries,
  standalone cross-channel MAP pricing & physical stock transfer governance tabs)
  on top of a sealed Top-Down workbook. Use after merch-topdown-plan (TD-6.2+) is
  sealed and before style-level profit verification or order-meeting PO execution.
  Do NOT use for Top-Down financial/inventory modeling (use merch-topdown-plan),
  single-style unit-profit calculations, SPU market research, or PO approvals.
---

# Merchandising Bottom-Up Planning (`BU-1` → `BU-5`)

Turn a sealed Top-Down workbook (`TD-6.2+`) and verified sales/inventory data into an audited, merchant-ready multi-channel Bottom-Up planning suite (standalone channel workbooks + unified multi-channel master workbook) **without altering a single cell on any inherited Top-Down sheet**.

## 1. Prerequisites & Authority Check

1. Read your workspace's planning guide / topic entrance (if present, e.g., `docs/workspace/topics/planning-strategy.md`) and the brand's `ACTIVE_STATE.json` to load workspace-specific database connections, sealed Top-Down workbook SHA-256, spine validators, and downstream skills.
2. Pin the untouched sealed Top-Down workbook SHA-256 before writing code. Isolate every milestone under its own directory (`bu1/`, `bu2_<ch1>/`, `bu3_<ch2>/`, `bu4_<ch3>/`, `bu5_unified/`) with separate `author/` and `audit/` folders.
3. Query product-brand ownership (`product_brand`) rather than performance-attribution brand when determining continuing SPU eligibility, clearance stock pools, realized net selling prices, and product taxonomy.

## 2. Five-Milestone Workflow (`BU-1` → `BU-5`)

| Milestone | Scope | Mandatory Exit Gate |
|---|---|---|
| **BU-1** | **Master SPU Eligibility, Taxonomy & Governance Registry**: brand-verified continuing candidates, physical clearance pools, prior-year realized net prices (`rev / qty`), US/regional available stock, real product taxonomy (`0` blanket fallback defaults), and 5-criterion physical stock transfer shortlist. | `100%` taxonomy mapped from product master (`0` blind `"Other"` defaults); `0` zero-stock SPUs in active pools; deterministic JSON ledger with SHA-256. |
| **BU-2 / BU-3 / BU-4** | **Standalone Channel Full-Year Workbooks** (e.g., DTC, marketplaces, social commerce, wholesale/retail): inherit all sealed Top-Down sheets untouched + append `4` quarterly 15-col merchant worklists + `1` YoY `<CH>` Executive Summary + `2` standalone governance tabs (Cross-Channel MAP Pricing & Stock Transfer Recommendations). | `0` diffs on all inherited Top-Down sheets; `100%` `"余"` remainder matrix PASS; `0` formula errors; `0` `#` visual overflows on PNG previews. |
| **BU-5** | **Unified Multi-Channel Master Workbook**: combine all untouched Top-Down sheets + Brand Full-Year Executive Summary + every channel's summary & 4 quarterly worklists + unified Cross-Channel MAP Pricing & Stock Transfer tabs. | `0` value/formula diffs vs. standalone channel workbooks; exact cent Brand = Sum(Channels) tie-out; independent cross-provider R4 audit `PASS` (`0` P0/P1/P2). |

## 3. Bundled References, Tools & Templates

- **Contracts & Audit Gates**: [references/bu_workbook_spec.md](./references/bu_workbook_spec.md) · [references/reallocation_and_audit_gates.md](./references/reallocation_and_audit_gates.md)
- **Runnable Utilities**:
  - [scripts/classify_taxonomy.py](./scripts/classify_taxonomy.py) — garment taxonomy classifier enforcing one-piece → short-length → long-pants precedence.
  - [scripts/verify_bu_math.py](./scripts/verify_bu_math.py) — verifies whole-cent `ROUND_FLOOR` `90%` clearance caps, `"余"` pre-launch remainder blocking, `80%` MAP floor checks, and 5-criterion stock transfer gating.
- **Schema & Worked Example**: [assets/worklist_15col_schema.csv](./assets/worklist_15col_schema.csv) · [examples/sample_reallocation_case.json](./examples/sample_reallocation_case.json)

## 4. Non-Negotiable Merchant & Engineering Guardrails

1. **Pure merchant-facing UI (`15` visible columns `A:O`, hidden helpers `P:S`)**: Never display baseline technical references, internal database/engine labels, or developer jargon in visible cells. Leave editable yellow merchant notes (`Col M`) strictly blank on all NEW and continuing rows.
2. **Pre-launch `"余"` sibling blocking**: In quarterly worklists, wrap monthly sibling references in a launch-month gate so pre-launch months evaluate to `0` inside `"余"` remainder calculations, and flag duplicate `"余"` entries (`>1`) as errors.
3. **Zero proxy prices in Cross-Channel MAP Pricing**: Historical channel net-price columns must contain **strictly verified historical realized prices** (`rev / qty`). Never mix planned/clearance discounted prices into historical MAP breach checks.
4. **Taxonomy precedence**: Classify one-piece/bodysuits across both product name and category first, then short-length bottoms (shorts/biker/mini-length) before long pants, and apply category overrides consistently across worklists, pricing, and stock transfers.
5. **Zero clearance double-counting & exact rounding**: Exclude planned clearance from standard category `SUMIFS` so clearance sits exclusively on its dedicated row. Never apply premature rounding to quarterly/monthly historical intermediates; apply `ROUND(SUM(...), 6)` only on final summary totals for `$0.00` literal tie-out.
6. **First-principles reallocation (never fabricate 100% fill)**: Only allocate active, in-stock SPUs inside positive open `category × month` room (`0` new overspends, `0` continuing × clearance overlap). Cap physical-stock clearance at `90%` using exact whole-cent `ROUND_FLOOR`, and label conditional future-supply clearance explicitly.
7. **Headless Excel COM two-pass build & independent R4 audit**: Create all worksheets in Pass 1 before writing formulas in Pass 2; verify rendered PNG previews visually; run an independent cross-provider audit (different model provider than author) and automated spine validation (`G1–G5`) before sealing.

## 5. Downstream Handoff (After BU-5 Seal)

Bottom-Up seals seasonal SPU allocations, open revenue targets, and MAP pricing guardrails (`待定统一MSRP` on upcoming new positions). Downstream work routes to separate specialized skills:
- **Early named-style MSRP / unit-profit stress test (optional)**: For named early-season NEW styles that already have factory quotes and bulk SPU codes, invoke your workspace's unit-profit calculator at both **Unified MSRP** and the **`80%` MAP floor** across channels before locking MSRP.
- **Batch order-meeting review & PO approval**: Hand off mature development batches to your workspace's order-review workflow (`order-review`). Neither `BU-5` nor a technical `PASS` grants PO purchasing authority.
