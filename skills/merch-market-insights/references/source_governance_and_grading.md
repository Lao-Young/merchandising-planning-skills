# Pluggable Source Governance, Evidence Grading & Conflict Resolution

Rules for ingesting heterogeneous user-supplied market sources (free or paid) into consistent, auditable merchandising decisions.

## 1. Evidence Reliability Tiers (`T1` → `T4`)

| Tier | Typical Sources | Valid Commercial Uses | Hard Prohibition |
|---|---|---|---|
| **T1** | Marketplace sales panels (Helium 10, Jungle Scout, Circana, Sorftime), multi-year Google Trends indices, verified public category BSR panels | Demand baseline direction, seasonality timing (`M2`), mass-market price-tier distribution (`M3`), confirming trend durability | Still cannot forecast a single brand's exact market share without internal conversion evidence |
| **T2** | Curated industry forecast decks (WGSN, Edited, Trendalytics, NotebookLM trend packs), structured competitor catalog & price-ladder scrapes | Silhouette/fabric/color lifecycle (`M1`), competitor attribute white-space (`M3`), MSRP ceiling benchmarking | Must check `freshness_ttl_days`; expired decks downgrade to `STALE_REFERENCE` |
| **T3** | TikTok Creative Center, Pinterest Trends, Reddit threads, YouTube comments, marketplace 1–3★ & 5★ reviews | Early-adoption signals (`M1` leading edge), customer pain points & spec upgrades (`M4`), channel-lag detection | **Never** use viral views or hashtag counts alone to size marketplace OTB volume |
| **T4** | Single editorial articles, isolated creator videos, trade-show anecdotes | Initial `HYPOTHESIS` generation only | Cannot pass `M5` Gate 2 or justify OTB allocation without `T1`/`T2` corroboration |

## 2. Claim Labels (Mandatory on Every Conclusion)

- **`DATA-BACKED`**: Directly supported by `>=2` fresh independent sources (at least one `T1` or `T2` for commercial sizing/pricing claims), with counter-evidence checked.
- **`INFERRED`**: Logical synthesis across sources requiring an explicitly stated assumption.
- **`HYPOTHESIS`**: Plausible directional signal from early/thin sources (`T3`/`T4` or single source); requires low-risk test validation before scale.
- **`CONTRADICTED`**: Active evidence disproves the claim or equal-tier sources directly conflict.
- **`NO_CLOSE_MATCH` / `NOT_PROVIDED`**: Required explicit marker when comparable products or source platforms are absent — never fill gaps with narrative.

## 3. Bias & Hygiene Filters

1. **Viral Distortion Filter (Social `T3`)**: Require `>=5` distinct creators and sustained `>=60d` engagement/search lift before tagging a micro-trend `RISING`. One viral video is noise, not a seasonal assortment pillar.
2. **Review-Skew Filter (VoC `M4`)**: Separate **product-design defects** (sheerness, seam rolling, short torso, pilling) from **operational noise** (late delivery, damaged polybag, wrong size shipped). Only product-design defects enter product briefs.
3. **Freshness TTL Enforcement**: Compare `brief_as_of_date - source.captured_date` against `source.freshness_ttl_days` (recommended defaults: Social `30d`, Pricing/Marketplace `60d`, Industry Forecast `180d`). Expired sources are auto-flagged `STALE_REFERENCE`.

## 4. Conflict Resolution Matrix

| Signal Pattern | Required Verdict | Commercial Action |
|---|---|---|
| `T3` Social = `RISING` + `T1` Marketplace = `RISING` | `ALIGNED_GROWTH` | Approve for `TD` category mix expansion and `BU` core/new investment |
| `T3` Social = `RISING` + `T1` Marketplace = `FLAT` / `DECLINING` | `CHANNEL_LAG_OR_HYPE` | Launch small DTC/Social test capsule first; **hold heavy marketplace OTB** until search/marketplace confirms |
| `T2` Forecast = `RISING` + `T1` Marketplace = `DECLINING` (same channel) | `CONTRADICTED` | Escalate to human merchant review; run small test or defer investment |
| `M1` Trend = `SATURATING` / `DECLINING` | `MATURE_OR_FADING` | Harvest existing core colors only; block new-style rebuilds (`M5` Gate 2 FAIL) |
