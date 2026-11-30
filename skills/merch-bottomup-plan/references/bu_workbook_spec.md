# Bottom-Up Workbook Specification & Governance Tab Contracts

Standardized merchant-facing layout and formula contract for multi-channel Bottom-Up seasonal workbooks (`BU-2` → `BU-5`).

## 1. Quarterly Merchant Worklist Layout (`15` Visible Columns `A:O` + `4` Hidden Helpers `P:S`)

Keep every channel's quarterly worklist structurally identical so merchants switch seamlessly between quarters and channels (see machine-readable template in [assets/worklist_15col_schema.csv](../assets/worklist_15col_schema.csv)):

| Col | Visibility | Purpose | Merchant / Formula Rules |
|---|---|---|---|
| `A` | Visible | Role / Cohort (`NEW`, `主销持续`, `计划清货`, etc.) | Drives launch gating and summary `SUMIFS`. |
| `B` | Visible | Category (standardized merchandising category) | Mapped from product master using taxonomy precedence below; `0` blanket `"Other"` defaults. |
| `C` | Visible | SPU / New Position Label | Real SPU code or named new-style slot. |
| `D` | Visible | Product Name / Description | Clean merchant wording only; zero developer tags. |
| `E` | Visible | Launch Batch / Active Window (`YYMM` or status) | Used to derive hidden numeric launch-month gate `o_cal`. |
| `F` | Visible | Quarter Total Plan ($) | Dynamic sum of effective monthly columns (`I:K` evaluated via `P:R`). |
| `G` | Visible | Category Open / Reference Context | Optional reference metric (e.g., prior-year base or stock cover). |
| `H` | Visible | Quarter Input Budget / Cap ($) | Editable yellow cell for merchant quarter-level override. |
| `I:K` | Visible | Monthly Inputs (Month 1, Month 2, Month 3) | Editable yellow cells accepting numeric `$`, blank, or `"余"` (auto-fill remainder of `H`). |
| `L` | Visible | Validation / Status Flag | Flags `COUNTIF(I:K,"余")>1`, pre-launch input errors, or cap breaches. |
| `M` | Visible | Merchant Notes / Adjustment Reason | Editable yellow cell — **strictly blank (`""`) on ALL NEW and continuing rows** at generation time; reserve system tags for hidden `Col S`. |
| `N:O` | Visible | Reference Economics / Stock Context | e.g., Available stock units & historical/reference net ASP. |
| `P:R` | **Hidden** | Effective Monthly Values (M1, M2, M3) | Evaluate numeric inputs, `"余"` remainder, and pre-launch blocking cleanly for downstream `SUMIFS`. |
| `S` | **Hidden** | System Provenance / Audit Tag | Internal baseline source, reallocation tier, or conditional flag (never visible in `A:O`). |

### Pre-Launch `"余"` Sibling-Blocking Pattern
Whenever a `NEW` row launches mid-quarter (e.g., Month 2 of Q1), any accidental input in Month 1 MUST be blocked from both its own effective value AND sibling `"余"` remainder calculations:

```excel
=IF(AND($A{r}="NEW",{lm}>{o_cal}), 0,
  IF(I{r}="余",
     IF(COUNTIF($I{r}:$K{r},"余")>1, "ERR",
        MAX(0, $H{r} - IF(AND($A{r}="NEW",{lm2}>{o_cal}),0,N(J{r})) - IF(AND($A{r}="NEW",{lm3}>{o_cal}),0,N(K{r})))),
     N(I{r})))
```

Validate `100%` of the `"余"` scenario matrix (valid single `"余"`, duplicate `"余"` error, pre-launch blocked sibling, numeric override) before sealing.

## 2. Channel & Brand YoY Executive Summary Architecture

Keep **identical fixed row anchors** across every standalone channel summary (`<CH>全年总结`) so the Brand Executive Summary (`BU-5`) sums directly across channels with zero fragile row offsets:

- **KPI Banner (`A4:M5`)**: Merge multi-column KPI cards (`A4:C4`..`L5:M5`) so 4+ digit dollar values never render as `######`.
- **Section 1 — Quarterly Plan vs. Prior-Year Actual (`r7..r13`)**: Q1–Q4 + FY Total, comparing Top-Down Target, Bottom-Up Assigned, Open Gap, Fill %, and Prior-Year Actual YoY %.
- **Section 2 — Actionable Executive Commentary (`r14..r24`)**: Concise merchant takeaways disclosing firm vs. conditional allocations, biggest open gaps, MAP breaches, and transfer opportunities.
- **Section 3 — Category Depth & YoY Mix (`r26..r35`)**:
  - Category assigned `SUMIFS` (`H28:H33`) MUST include `,"<>计划清货"` so clearance is counted exclusively on the dedicated clearance row (`H34`) with **zero double-counting**.
  - Merge wide note columns (`K:N`) cleanly to avoid clipping.
- **Section 4 — Role Mix Reconciliation (`r36..r41`)**:
  - Explicitly include historical pending/unclassified buckets (`待核`) wherever prior-year history has non-zero pending revenue so every monthly and FY role-mix sum equals `1.0` (`100.0%`).
- **Exact 6-Decimal Rollup Discipline**:
  - Do **not** prematurely round quarterly/monthly historical intermediates. Sum raw intermediates and apply `=ROUND(SUM(...), 6)` only on final summary total cells to eliminate IEEE-754 drift and achieve `$0.00` literal reconciliation across Brand = Sum(Channels).

## 3. Standalone Cross-Channel Governance Tabs

Keep governance tabs **separate from quarterly worklists** so daily merchant allocation stays clean while leadership retains full cross-channel visibility:

### A. Cross-Channel MAP Pricing Governance (`跨渠道控价表`)
- **Policy**: Shared new styles carry one **Unified MSRP** across all channels and hold a **`≥80%` DTC/reference net-price floor** (max `20%` coupon/promo spread); aggressive low-price traffic acquisition uses channel-exclusive styles instead of undercutting shared core styles.
- **New positions**: Flag upcoming new styles as `待定统一MSRP` until unit-profit/order-meeting review locks MSRP.
- **Strict Historical Price Rule**: Historical channel realized net-price columns MUST contain strictly verified historical `rev / qty` actuals. **Never** substitute planned clearance or discounted forecast prices into historical MAP breach checks.

### B. Physical Stock Transfer Recommendations (`跨渠道调拨建议`)
Filter excess-to-deficit cross-channel stock transfer candidates (e.g., DTC warehouse → Marketplace / Social Commerce) using an explicit 5-criterion gate:
1. Source regional available stock `>= 200` units
2. Source stock cost value `>= $1,000`
3. Source months of cover `>= 6.0` months (retaining at least `4.0` months of safety cover at source)
4. Target channel has active continuing eligibility for the SPU
5. Target channel YTD revenue `>= $5,000`

## 4. Garment Taxonomy Priority Order

Prevent multi-keyword product names from leaking into catch-all categories by enforcing strict precedence (implemented in [scripts/classify_taxonomy.py](../scripts/classify_taxonomy.py)):
1. **One-Piece / Bodysuit / Jumpsuit** (`连体`, `bodysuit`, `onepiece`, `jumpsuit`) — check across **both** product name AND master category first.
2. **Short-Length Bottoms** (`短裤`, `骑行裤`, `三分裤`, `四分裤`, `五分裤`, `热裤`, `biker`, `short`) — MUST evaluate **before** long pants (`长裤` / `legging` / `pant`).
3. **Apply cross-channel category overrides consistently** across quarterly worklists, `跨渠道控价表`, AND `跨渠道调拨建议` so the same SPU never shows two different categories across tabs.
