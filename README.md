# Retail Merchandising Planning Skills

**English** | [简体中文](./README.zh-CN.md)

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-Claude%20%7C%20Codex%20%7C%20Cursor%20%7C%20Antigravity-emerald)](https://agentskills.io)

**Help AI plan merchandise the way experienced retail teams actually work, rather than guessing numbers to fill a spreadsheet.**

Built for multi-channel retail and apparel teams (DTC, marketplaces, social commerce, wholesale, and brick-and-mortar), this open-source skill set breaks seasonal merchandising planning into three clear stages:

1. **Read the market first**: Organize whatever trend decks, search curves, competitor prices, and customer reviews you already use. Separate real demand from short-lived hype, and decide whether a declining style should be rebuilt, cleared, or replaced.
2. **Lock the financial & inventory plan**: Align annual and seasonal revenue, margin, category mix, and price bands. Schedule monthly receipts from upcoming sales demand so you stop running out of stock mid-year inside the same budget.
3. **Execute at the style & pricing level**: Turn the approved plan into clean quarterly worklists that merchants can edit daily, while keeping cross-channel pricing rules and stock transfer lists on separate tabs and leaving original financial sheets untouched.

---

## How the Three Stages Fit Together

```mermaid
flowchart LR
    M["1. Market & Trend Signal\n(merch-market-insights)"] --> TD["2. Top-Down Plan\n(merch-topdown-plan)"]
    M --> BU["3. Bottom-Up Execution\n(merch-bottomup-plan)"]
    TD --> BU
    M --- M1["Trends · Seasonality · Competitor Pricing · Customer Feedback · Rebuild Review"]
    TD --- TD1["Revenue & Margin · Category Mix · Price Bands · Monthly Stock Cover"]
    BU --- BU1["Quarterly Style Worklists · Cross-Channel Pricing · Stock Transfers"]
    BU --> A["Independent Review & Visual Sheet Check"]
    A --> O["Unit-Cost Check & Order Meeting"]
```

---

## Included Skills

| Skill | Business Problem It Solves | When to Use It | Link |
|---|---|---|---|
| **1. Market & Trend Insights** | Turns your own free or paid research into clear merchandising decisions: identifies rising vs. fading trends, competitor price gaps, recurring fit or fabric complaints, and whether a weak legacy style deserves another buy. | Before setting seasonal targets, or when deciding what new styles should fill open budget gaps. | [`merch-market-insights`](./skills/merch-market-insights/SKILL.md) |
| **2. Top-Down Planning** | Sets the annual and seasonal financial spine: revenue, margin, role-based category mix, consistent price bands, and monthly receipt schedules built around forward stock cover. | Before assigning individual styles, so finance and inventory targets are locked first. | [`merch-topdown-plan`](./skills/merch-topdown-plan/SKILL.md) |
| **3. Bottom-Up Planning** | Builds channel and brand quarterly workbooks on top of the locked Top-Down plan: allocates only active, in-stock styles, leaves genuine growth gaps open for merchant judgment, and isolates cross-channel pricing and stock transfers on their own tabs. | Once Top-Down targets are signed off and teams need working sheets for weekly planning. | [`merch-bottomup-plan`](./skills/merch-bottomup-plan/SKILL.md) |

---

## Five Practical Problems This Prevents

Most AI planning attempts fail in the same five ways. These skills put simple business rules in place to stop each one:

- **Bring your own data sources**: Use whatever your team already has, from free search trends and customer reviews to paid market panels or trend decks. Outdated reports and conflicting channel signals (for example, strong social buzz with flat marketplace demand) are flagged directly instead of hidden.
- **No mid-year stockouts from flat arrival splits**: Splitting annual receipts into two static drops often drains stock ahead of seasonal peaks. Planning receipts forward from next-month sales keeps beginning stock healthy all year without raising the annual buying budget.
- **No fake 100% allocation**: Out-of-stock or inactive styles are kept out of active plans, clearance plans stay within real on-hand inventory limits, and open revenue gaps remain visible for human merchants to fill.
- **Clean daily worklists separate from governance**: Merchants work in a consistent 15-column quarterly sheet without clutter, while unified retail pricing rules, discount floors, and cross-channel stock transfers live on dedicated review tabs.
- **Independent review before sign-off**: Before any workbook is finalized, inherited financial sheets are checked for exact parity, exported page views are inspected visually for formatting errors, and a separate model reviews the numbers independently.

---

## Worked Examples

![Monthly Stock Cover: Static 50/50 Receipts vs. Forward-Cover Schedule](./assets/forward_cover_comparison.svg)

<details>
<summary><b>Example 1: Fixing mid-year stockouts inside the exact same annual budget</b></summary>

Using a synthetic activewear cohort (`$220K` opening stock, `$1.24M` annual buying cap, `$120K` year-end target):

```text
Static 50/50 semi-annual receipts:
  Month 3 drops to 0.37x stock-to-sales (severe stockout)
  Month 8 drops to 0.42x; Month 9 hits -0.52x (negative stock)

Forward-cover receipt schedule (1.8x monthly cover floor):
  Zero months below 1.0x all year; minimum cover holds at 1.80x
  Exact same $1.24M annual buying cap and $120K year-end stock.
```
*Try it with the included calculator ([`forward_cover_receipts.py`](./skills/merch-topdown-plan/scripts/forward_cover_receipts.py)) and sample case ([`sample_mfp_case.json`](./skills/merch-topdown-plan/examples/sample_mfp_case.json)).*
</details>

<details>
<summary><b>Example 2: Catching weak evidence before committing buying budget</b></summary>

The included market brief checker ([`audit_market_brief.py`](./skills/merch-market-insights/scripts/audit_market_brief.py)) and sample brief ([`sample_activewear_signal.json`](./skills/merch-market-insights/examples/sample_activewear_signal.json)) flag three common mistakes automatically:
- Relying on expired trend decks or stale price scrapes;
- Treating social media buzz as mass-market demand when marketplace sales are flat;
- Approving a big rebuild budget for a declining style without checking internal stockout causes, current trend direction, and cannibalization by newer styles.
</details>

---

## Getting Started

### 1. Add the Skills to Your AI Assistant
Install in one command (works with Claude Code, Codex, Cursor, Antigravity, and other Agent Skills tools):

```bash
npx skills add Lao-Young/merchandising-planning-skills
```

Or copy the skill folders manually into your workspace:

```bash
git clone https://github.com/Lao-Young/merchandising-planning-skills.git
cp -r merchandising-planning-skills/skills/merch-market-insights <your-workspace>/.agents/skills/
cp -r merchandising-planning-skills/skills/merch-topdown-plan    <your-workspace>/.agents/skills/
cp -r merchandising-planning-skills/skills/merch-bottomup-plan   <your-workspace>/.agents/skills/
```

### 2. Try the Included Calculators and Checkers (Optional)
All scripts run on standard Python 3.10+ with no extra packages to install:

```bash
# Compare static 50/50 receipts against a forward-cover schedule
python skills/merch-topdown-plan/scripts/forward_cover_receipts.py \
  --input skills/merch-topdown-plan/examples/sample_mfp_case.json

# Review a sample market brief for stale sources, channel conflicts, and rebuild checks
python skills/merch-market-insights/scripts/audit_market_brief.py \
  --input skills/merch-market-insights/examples/sample_activewear_signal.json

# Test apparel category rules, clearance caps, and pricing floor checks
python skills/merch-bottomup-plan/scripts/classify_taxonomy.py --demo
python skills/merch-bottomup-plan/scripts/verify_bu_math.py \
  --input skills/merch-bottomup-plan/examples/sample_reallocation_case.json
```

<details>
<summary><b>Repository layout and automated tests (for developers)</b></summary>

```text
merchandising-planning-skills/
├── README.md                          # English overview
├── README.zh-CN.md                    # Simplified Chinese overview
├── LICENSE
├── skills/
│   ├── merch-market-insights/         # Market & trend review (guide, templates, brief checker)
│   ├── merch-topdown-plan/            # Top-down financial & stock plan (guide, benchmarks, calculator)
│   └── merch-bottomup-plan/           # Bottom-up workbooks & pricing rules (guide, schema, checkers)
└── tests/
    └── test_skills_suite.py           # Run tests: python -m unittest discover -s tests -v
```
</details>

---

## Scope & Decision Boundary

These skills help teams organize market evidence, financial targets, style allocations, and pricing checks for planning meetings. Passing any automated check never replaces commercial sign-off, supplier costing, or purchase order approval.

## License

[MIT License](./LICENSE)
