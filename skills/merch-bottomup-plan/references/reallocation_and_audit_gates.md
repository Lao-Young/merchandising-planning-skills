# Spine-Compliant Reallocation & Independent Audit Gates

Rules for maximizing credible Bottom-Up allocation without fabricating baselines, followed by the mandatory R4 verification gate before sealing `BU-5`.

## 1. First-Principles Multi-Channel Allocation & Reallocation

Never blindly copy prior-year shares to force `100%` workbook fill. Follow a strict evidence hierarchy:

1. **Preserve native named baselines where reviewed**: Load itemized continuing baselines where the planning source already names SPUs (e.g., DTC/Social Commerce), and preserve reviewed channel-level scheduled clearance baselines.
2. **Recover reviewed prior allocations + verified same-month actuals only for eligible SPUs**:
   - **Active & in-stock gate**: Only allocate continuing SPUs with `available_stock > 0` AND recent live demand (e.g., positive trailing Q3/latest-month sales). Strictly exclude zero-stock or discontinued SPUs.
   - **Positive open room gate**: Only allocate inside positive remaining `category × month` open budget (`0` new overspends created).
   - **Zero continuing × clearance overlap**: Maintain strict disjoint sets between active continuing SPUs and clearance SPUs within the same channel (`0` double-counted SPUs).
3. **Physical-Stock Clearance Ceiling (`90%` Whole-Cent `ROUND_FLOOR`)**:
   - When sizing clearance revenue against physical available stock (`max_clear_rev = avail_units × clear_net_price`), cap total annual planned clearance per SPU at `90%` using exact `Decimal` **`ROUND_FLOOR` to whole cents (`$0.01`)** so `0` SPUs breach the literal `90%` cap due to half-up rounding.
4. **Explicit Conditional Supply Labeling**:
   - Whenever future-half clearance depends on projected mid-year remaining inventory rather than firm opening stock, tag those rows explicitly as conditional (e.g., `清货(H2条件待核)` / conditional pending mid-year stock audit), exclude zero-stock candidates, and disclose **Firm H1 vs. Conditional H2** amounts separately in both channel and brand executive summaries.
5. **Preserve Genuine Open Gaps for Human Decision**:
   - Remaining open budget after spine-valid allocation represents real growth/assortment gaps (new styles, reactivations, or expansion SKCs) that belong to merchants—never hide them behind synthetic SPU rows.

## 2. Headless Excel COM Build & Visual Verification

Combine these Bottom-Up rules with `merch-topdown-plan/references/excel_com_hygiene.md`:
- **Two-pass worksheet creation**: Create all worksheets in Pass 1 before populating formulas in Pass 2 so forward cross-sheet references never produce `#REF!`.
- **Table filters without AutoFilter crashes**: Use `ws.ListObjects.Add(1, rng, None, 1)` (`TableStyle = ""`) instead of `Range.AutoFilter()` under headless `Visible=False` COM.
- **Visual PNG gate**: Export every Executive Summary, representative Quarterly Worklist, Cross-Channel MAP Pricing tab, and Stock Transfer tab via headless PDF (`ExportAsFixedFormat`) → PNG (`pypdfium2`, `scale=2.5`) and inspect visually for:
  - `0` `######` numeric overflows,
  - `0` clipped Chinese/English titles or notes,
  - `0` broken borders or misaligned merged banners,
  - Natural merchant language (zero developer tokens or broken translations).

## 3. Mandatory Independent Cross-Provider R4 Audit Checklist

Run an independent auditor on a **different model provider** than the author (read-only access to the built workbooks; writes only `audit/<MILESTONE>_INDEPENDENT_AUDIT.md`):

| Audit Dimension | Hard Pass Requirement (`0` P0 / `0` P1 / `0` P2) |
|---|---|
| **1. Artifact Integrity** | Pin SHA-256 of parent Top-Down workbook, master ledger JSON, standalone channel workbooks, and unified `BU-5` master. |
| **2. Top-Down Untouched Parity** | `0` value diffs and `0` formula diffs across 100% of inherited Top-Down sheets. |
| **3. Cross-Workbook Parity** | `0` value/formula diffs between standalone channel workbooks (`BU-2/3/4`) and their corresponding sheets inside `BU-5`. |
| **4. Visible Language Hygiene** | `0` prohibited developer tokens, internal DB names, baseline cell pointers, or non-blank default notes in editable `Col M` across all visible cells. |
| **5. Formula & `"余"` Matrix** | `0` cached Excel errors (`#REF!`, `#DIV/0!`, `#VALUE!`, `#NAME?`, `#N/A`), `0` external workbook links, and `100%` pass on in-memory `"余"` pre-launch & duplicate-entry tests. |
| **6. Financial & Role Reconciliation** | Exact `$0.00` literal equality for Brand = Sum(Channels), `0` clearance double-counting, `100%` of monthly & FY role-mix checks `== 1.0`, `0` new category/month overspends, and `0` fractional-cent breaches of the `90%` clearance cap. |
| **7. Governance Consistency** | Historical-only prices in MAP pricing tab; `100%` taxonomy agreement across worklists, pricing, and stock transfer tabs; firm vs. conditional clearance disclosed identically in channel and brand summaries. |
| **8. Automated Spine Validator** | Workspace spine validator reports `status == "PASS"` across all gates (`G1–G5`) with `0` vacuous gates on every workbook. |
