---
name: merch-topdown-plan
description: >-
  Build, verify, and seal an annual/seasonal Top-Down merchandising planning workbook
  (TD-1 through TD-6.2: revenue, margin, cohort/role category mix, deduplicated SPU/SKC
  unions, price-depth grids, and Oracle MFP Forward-Cover monthly stock-to-sales).
  Use when constructing or refreshing a brand's seasonal Top-Down financial & inventory
  plan before Bottom-Up SPU execution. Do NOT use for Bottom-Up SPU allocation
  (use merch-bottomup-plan), single-style unit-profit calculation, market research,
  or order-meeting PO approvals.
---

# Seasonal Top-Down Merchandising Plan (`TD-1` → `TD-6.2`)

Executable runbook for multi-channel Top-Down seasonal financial and inventory planning (`B1`–`B5` / `R1`–`R5` / `G1`–`G5`).

## 1. Prerequisites & Authority Check (R1 Frame)

1. Read your workspace's planning guide / topic entrance (if present, e.g., `docs/workspace/topics/planning-strategy.md`) and the target brand's active state (`ACTIVE_STATE.json`) to load workspace-specific database schemas, workbook anchors, spine validators, and downstream skills.
2. Pin the untouched parent workbook and its SHA-256 before writing any code. Never overwrite a sealed milestone workbook; create an isolated milestone folder (`td1/`, `td2/`, …, `td6_2/`) with separate `author/` and `audit/` directories.
3. Verify the local system date before writing timestamps into receipts, checkpoints, or notes.
4. Confirm database brand semantics before querying history:
   - **Sales**: strictly separate *performance-attribution brand* from *product-brand ownership*. Never substitute one for the other.
   - **Inventory**: strictly separate *inventory-attribution brand* from *actual product-brand ownership*. Preserve and disclose `NULL` product-brand records explicitly on source/history tabs rather than guessing.

## 2. Six-Milestone Pipeline (`TD-1` → `TD-6.2`)

| Milestone | Scope | Mandatory Exit Gate |
|---|---|---|
| **TD-1** | Clean operating base (strip legacy template residue, repair formula errors) | `0` cached formula errors across all sheets |
| **TD-2** | Calibrated annual top-down base (Revenue, COGS, GM%, Markup, FX) | Exact tie to approved annual target |
| **TD-3 / 3.1** | Cohort/monthly revenue split + executive summary + prior-year actual history + annual stock bridge (`G4`) | Cohort monthly sum ties exactly to quarterly bridge (`diff <= 1e-6`), `0` pre-launch revenue |
| **TD-4** | Seasonal category plans, KPI summary rollups, template defect cleanup | Subtotal integrity verified, funded category formulas intact, legacy template stubs and hardcoded manual overrides cleared |
| **TD-5A** | Role-differentiated seasonal category mixes, structured identity tables (`G3`), SPU/SKC depth grids | Role-mix non-degeneracy PASS (never flat ratios across `H1 / Q3 / Q4 / Move / Clear`), deduplicated Total SPU/SKC union exact |
| **TD-5B** | Price-band distribution sheets, full stale-brand string sweep, untouched-tab parity | `0` stale brand strings on active/nav/quarantine tabs; `0` value, formula, or resolved-`xf` style diffs on untouched raw tabs |
| **TD-6 / 6.1** | Monthly Stock-to-Sales (`库销比`), collapsible inventory-value columns, BOM/AVG selector toggle, executive stock summary | **Oracle MFP Forward-Cover BOM floor** (`1.5×` NEW / `1.8×` Continuing default, fixed annual receipt cap & year-end closing target): `0` cells `< 1.0×`, `0` `#` display overflows |
| **TD-6.2** | Overview price-band parity & Bottom-Up pricing governance handoff | Overview price-band sheets follow combined-ASP bucketing (`0` phantom `SPU=0 & Rev>0` rows); disclose channel-level historical ASP for unit sizing and hand off Unified MSRP + `≤15%–20%` MAP floor governance to Bottom-Up |

## 3. Bundled References, Tools & Templates

- **Methodology & Benchmarks**: [references/mfp_forward_cover.md](./references/mfp_forward_cover.md) · [references/excel_com_hygiene.md](./references/excel_com_hygiene.md)
- **Runnable Calculator**: [scripts/forward_cover_receipts.py](./scripts/forward_cover_receipts.py) — zero-dependency CLI & module for Oracle MFP Forward-Cover BOM receipt derivation.
- **Checklist & Worked Example**: [assets/td_gate_checklist.json](./assets/td_gate_checklist.json) · [examples/sample_mfp_case.json](./examples/sample_mfp_case.json)

## 4. Execution & Cross-Provider Audit Protocol (`R1`–`R5`)

- **R1–R2 (Lead)**: Frame commercial choices, challenge assumptions against internal history and public benchmarks, and obtain explicit sign-off on non-trivial business assumptions before authoring.
- **R3 (Deterministic Author)**: Write a reproducible Python script (with `--dry-run` deterministic baseline JSON + native Excel COM save). Follow [references/excel_com_hygiene.md](./references/excel_com_hygiene.md) strictly so rich workbooks never lose drawings, ListObjects, or formatting.
- **R4 (Independent Cross-Provider Audit)**: Audit every sealed milestone on a **different model provider** than the author (e.g., Codex builds → Gemini or Claude audits; Gemini builds → Codex or Claude audits). The auditor gets read-only access to the workbook and writes only `audit/<TD>_INDEPENDENT_AUDIT.md`. Terminate the auditor immediately after verdict delivery.
- **R4 Mandatory Automated Gate**: Run your workspace's non-vacuous spine validator verifying `status == "PASS"`, `0` `VACUOUS` gates (`checks_run > 0`), `0` formula errors, and `0` monthly Stock-to-Sales cells `< 1.0×` at TD-6.1+ closure.
- **R4 Visual Gate**: Export rendered PNG previews of edited views via headless Excel `ExportAsFixedFormat` (PDF) + `pypdfium2` and visually inspect them for `#` overflow, color hierarchy, truncation, and alignment.
- **R5 (Seal & Handoff)**: Write `<TD>_DECISION_PACKAGE.md`, update the case checkpoint and `ACTIVE_STATE.json` only after explicit user sign-off, and hand off the sealed Top-Down workbook (with pinned SHA-256) to `merch-bottomup-plan`.

## 5. Hard Failure Traps (Never Repeat)

1. **Flat role mixes**: Never copy one static category share across `H1`, `Q3`, `Q4`, `Move`, and `Clear` cohorts.
2. **Vacuous PASS**: Never accept a validation gate with `checks_run == 0` as `PASS`.
3. **Raw OOXML sheet splicing**: Never splice `xl/worksheets/sheet*.xml` across Excel-saved workbooks whose `styles.xml` tables were renumbered. Always save natively via Excel COM and verify per-cell resolved `xf` parity across all untouched sheets.
4. **Static `50/50` arrival dips**: Never finalize monthly Stock-to-Sales with static `50/50` receipts that create `< 1.0×` mid-year stockout troughs; derive receipts via Forward-Cover BOM floors capped at the fixed annual receipt cap and year-end closing target.
5. **Commercial boundary**: Technical gate `PASS` never grants commercial adoption or PO purchasing approval; label editable monthly receipts as planning guardrails (`不构成采购审批` / non-binding planning guardrail).
6. **Mixed price-band formulas on Overview**: Never mix combined-ASP SPU bucketing with channel-summed revenue/qty/cost on Overview price-band sheets — fail closed on `SPU <= 0 & Rev > 0`. Keep Overview consistent under combined-ASP bucketing and enforce Unified MSRP + `≤15%–20%` MAP floor governance on new styles in Bottom-Up.
7. **Workspace separation**: Keep brand names, internal database tables, internal IPs, local machine paths, and proprietary tool configs in workspace documentation — never inside this reusable skill.
