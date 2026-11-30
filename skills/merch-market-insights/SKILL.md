---
name: merch-market-insights
description: >-
  Synthesize pluggable external market signals (M1 Trend Intelligence, M2 Seasonality
  & Drop Timing, M3 Competitor Price-Tier & White-Space, M4 Voice-of-Customer Pain
  Points, and M5 3-Gate Rebuild vs. Net-New Triage) with strict evidence grading,
  source staleness/conflict checks, and clean handoffs into merch-topdown-plan and
  merch-bottomup-plan. Do NOT use for financial OTB modeling (use merch-topdown-plan),
  Bottom-Up SPU workbook assembly (use merch-bottomup-plan), or purchase approvals.
---

# Retail Merchandising Market Insights (`M1` → `M5`)

Turn pluggable external market sources—free or paid—into **graded, auditable commercial signals** that challenge Top-Down category/price-band assumptions and fill Bottom-Up open revenue gaps without hallucinating demand volume.

## 1. Prerequisites & Pluggable Source Setup

1. Read your workspace's planning guide / topic entrance (if present) to locate any workspace-specific trend decks, multi-platform scrapes, or research notebooks.
2. Register available external sources using [assets/source_registry_template.json](./assets/source_registry_template.json). Users can plug in **any** combination of paid tools (WGSN, Edited, Helium 10, Jungle Scout, Circana), free sources (Google Trends, Pinterest Trends, TikTok Creative Center, Reddit, YouTube, public Amazon listings), or local files (NotebookLM notes, CSV/PDF exports, trade-show summaries).
3. Verify the local system date before evaluating source freshness (`freshness_ttl_days`).
4. **Confidentiality Firewall**: Internal company data (sales, revenue, margins, inventory, POs) may be used privately for validation only and **must never appear in external-facing research outputs**.

## 2. Five-Module Intelligence Pipeline (`M1` → `M5`)

| Module | Core Question | Primary Signal Types | Direct Handoff Into `TD` / `BU` |
|---|---|---|---|
| **M1. Trend Intelligence (`Trending`)** | *What silhouettes, fabrics, colors, and details are rising vs. fading over the next 6–18 months?* | Forecast decks, Pinterest/TikTok/IG/YouTube velocity, multi-year search trajectory | Tags each theme by **Lifecycle** (`EMERGING` → `RISING` → `PEAK` → `SATURATING` → `DECLINING`) + **Channel Lag** (Social/DTC leads mass-marketplaces by ~6–12m) → drives `TD` category mix shifts, `BU` new-slot concepts, and `M5` Gate 2. |
| **M2. Seasonality & Drop Timing** | *When does demand peak relative to factory and ocean lead times?* | 3–5 yr search seasonality, weather/holiday shifts | Calibrates `TD-3` monthly curves and `BU` launch months (`YYMM`). |
| **M3. Competitor Price-Tier & White-Space** | *Where are open price bands and feature gaps?* | Public DTC, marketplace, and social-commerce price ladders & promo depth | Validates `TD-5B`/`TD-6.2` price bands and sets realistic **Unified MSRP ceilings** for `BU`'s MAP governance tab. |
| **M4. Voice-of-Customer (VoC) Pain Points** | *Why do shoppers return or praise competing styles?* | Reddit, TikTok/YouTube comments, 1–3★ & 5★ marketplace reviews | Separates product defects (sheerness, rolling, fit) from shipping noise → generates concrete product specs for `BU` new slots. |
| **M5. 3-Gate Rebuild vs. Net-New Triage** | *Should we spend OTB rebuilding a declining style or kill it?* | Internal root cause + **M1 Trend verdict** + sister-product cannibalization | Prevents investing budget into dying aesthetics; outputs explicit **REBUILD**, **CLEAR/REMOVE**, or **HARVEST_TO_NET_NEW** decisions. |

## 3. Source Governance Rules (How to Deal With Any Source)

See [references/source_governance_and_grading.md](./references/source_governance_and_grading.md) for the full rubric and [references/rebuild_three_gate.md](./references/rebuild_three_gate.md) for the 3-gate rebuild & empirical lift discipline:

1. **Tiered Reliability Weighting (`T1` → `T4`)**: `T1` transactional/marketplace panels & multi-year search indices > `T2` curated industry forecasts & structured price scrapes > `T3` social & community velocity (early direction & VoC only — **never** sizes revenue) > `T4` single articles/anecdotes (hypothesis only).
2. **Evidence Normalization**: Normalize every PDF, CSV, notebook, or web finding into one standard record (`claim_id`, `module`, `label`, `metric`, `period`, `geo`, `channel`, `source_ids`, `counter_evidence`).
3. **Bias & Staleness Filtering**: Reject single-creator viral spikes (require multi-creator spread & sustained lift); separate product defects from logistics complaints in 1–3★ reviews; auto-downgrade expired sources past `freshness_ttl_days` to `STALE_REFERENCE`.
4. **Explicit Conflict Resolution**: Never silently cherry-pick optimistic signals. When leading social velocity (`T3`) says *rising* while mass-marketplace sales (`T1`) say *flat/declining*, emit **`CHANNEL_LAG_OR_HYPE`** (recommend small DTC/Social test capsule; hold heavy marketplace OTB). When equal-tier sources disagree, emit **`CONTRADICTED`** for human judgment.
5. **Graceful Partial-Source Mode**: If a user supplies only 2–3 free sources, mark uncovered modules as `NOT_PROVIDED` with explicit confidence bounds rather than fabricating comparables (`NO_CLOSE_MATCH` is a valid, respected output).

## 4. Bundled References, Auditor & Templates

- **Methodology**: [references/source_governance_and_grading.md](./references/source_governance_and_grading.md) · [references/rebuild_three_gate.md](./references/rebuild_three_gate.md)
- **Runnable Brief Auditor**: [scripts/audit_market_brief.py](./scripts/audit_market_brief.py) — zero-dependency Python checker validating source tiers, freshness TTL, claim labels, counter-evidence, channel-lag conflicts, empirical lift citations, and 3-gate rebuild completeness.
- **Templates & Worked Example**: [assets/source_registry_template.json](./assets/source_registry_template.json) · [assets/market_signal_brief_template.json](./assets/market_signal_brief_template.json) · [examples/sample_activewear_signal.json](./examples/sample_activewear_signal.json)

## 5. Hard Failure Traps (Never Repeat)

1. **Treating search/social growth as internal volume**: External trend curves validate direction and timing only; they never establish brand unit forecasts.
2. **Unlabeled claims**: Never present inferences or hypotheses as `DATA-BACKED` facts; every decision-driving claim requires `>=2` independent sources plus counter-evidence.
3. **Blanket rebuild recovery %**: Never size a declining style's rebuild lift without passing all 3 gates (internal root cause + M1 trend confirmation + sister-product cannibalization).
4. **Multiplier lift guesses**: Never invent revenue lift using arbitrary multipliers; cite an empirical historical distribution (`N >= 30`) or a named comparable.
5. **Stale forecast recycling**: Never pass an expired trend deck (`as_of_date` older than `freshness_ttl_days`) as active trend validation.
