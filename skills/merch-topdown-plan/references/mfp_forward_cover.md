# Oracle MFP Forward-Cover Receipt Derivation & Public Benchmarks

## 1. Enterprise MFP Principle (Oracle Retail MFP / SAP IBP / Blue Yonder)

Do **not** assume a static arrival split (`50/50`) first and check Stock-to-Sales (`库销比`) afterward. Flip the causal order:
1. Lock monthly sales cost (`COGS[1..12]`), known Jan opening stock (`F`), fixed annual OTB arrival cap (`E`), and year-end closing target (`CK`).
2. Set a **Forward-Cover BOM Floor (`T`)** by lifecycle (`NEW` vs. `Continuing`).
3. Derive cumulative planned arrivals month-by-month so each upcoming month starts with at least `T × COGS[m+1]`:
   ```python
   cum_new[m] = min(E, max(prev_cum, cum_base[m], cum_cogs[m] - F, cum_cogs[m] + T * COGS[m + 1] - F))
   cum_new[11] = E
   arr[m] = cum_new[m] - (cum_new[m - 1] if m > 0 else 0.0)
   ```
   This preserves **exact** `sum(arr) == E`, **exact** `Dec EOM == CK`, `min(EOM) >= 0`, and zero negative arrivals while automatically front-loading receipts ahead of seasonal peaks.

## 2. Public External Benchmarks (Apparel & E-Commerce)

| Source | Metric | Healthy Range | Risk Thresholds |
|---|---|---|---|
| **Amazon FBA (IPI / Apparel)** | On-hand Days of Supply | **30–60d (`1.0×–2.0×`)**; apparel sweet spot **~45d (`1.5×`)** | `< 1.0×`: core-size stockout & lost rank; `> 3.0×` (>90d): excess flag, IPI penalty, aged fees. Stage bulk stock via AWD/3PL. |
| **U.S. Census (NAICS 448) & Public Apparel** | Retail I/S & Annual Turns | I/S **`2.0×–2.5×`**; Annual Turn **`3.0×–4.3×`** (Census `3.5×`, Lululemon `3.1×`, Gap `4.3×`, e-comm SMB `3.0×–4.0×`) | Higher SKU size/color matrices + 20–30% fashion returns require deeper cover than general retail. |
| **Apparel Lifecycle Split** | Core vs. New Launch | **Core/Continuing**: **`1.5×–2.2×`** (`6–10` wks)<br>**New Launch**: higher at drop, **`1.0×–1.5×`** mid-life | Core #1 risk = **stockout**; New #1 risk = **markdown liability**. Reserve 10–20% seasonal OTB as **Open-to-Chase**. |

## 3. Recommended Default Working Floors (Planning Guardrails)

- **NEW cohorts**: `T = 1.5×` BOM forward cover (~45d / 6.5 wks) — protects Month-2 ramp-up against broken sizes without trapping end-of-season markdowns.
- **Continuing styles**: `T = 1.8×` BOM forward cover (~54d / 7.8 wks) — sits inside the `1.5×–2.2×` core benchmark and FBA 30–60d band.
- **Disclosure rule**: Pre-season monthly receipts are editable financial guardrails (`不构成采购审批` / non-binding planning guardrails), not supplier commitments. Re-plan weekly in-season against actual velocity and factory lead times.
