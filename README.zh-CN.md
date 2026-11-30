# 零售商品企划 AI Agent Skills

[English](./README.md) | **简体中文**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-Claude%20%7C%20Codex%20%7C%20Cursor%20%7C%20Antigravity-emerald)](https://agentskills.io)
[![Zero Dependencies](https://img.shields.io/badge/Python-3.10%2B%20%E9%9B%B6%E7%AC%AC%E4%B8%89%E6%96%B9%E4%BE%9D%E8%B5%96-green)](./tests/test_skills_suite.py)

一套经过实战检验的 **AI Agent Skills**、业务校验规范与零依赖 Python 工具，覆盖**多渠道零售与服饰商品企划**的完整链路：从可插拔的外部**市场与趋势信号**（`M1` → `M5`），到年度/季度**自上而下（Top-Down）财务与 Oracle MFP 前瞻覆盖库存建模**（`TD-1` → `TD-6.2`），再到**自下而上（Bottom-Up）SPU 分配、全渠道控价与库存调拨治理**（`BU-1` → `BU-5`）。

本仓库源于真实的多渠道零售与电商经营实践（适用于品牌直营/DTC、平台电商、社交电商、批发及线下门店等多种渠道组合），重点解决商品企划落地中最常见的五类失真：表格口径漂移、静态到货导致的年中缺货、缺乏证据支撑的趋势判断、为了凑满 100% 分配率而硬填数据，以及自动化写入导致 Excel 文件静默损坏。

---

## 三大核心模块与端到端流程

```mermaid
flowchart LR
    M["1. merch-market-insights (M1-M5)"] --> TD["2. merch-topdown-plan (TD-1 至 TD-6.2)"]
    M --> BU["3. merch-bottomup-plan (BU-1 至 BU-5)"]
    TD --> BU
    M --- M1["M1 趋势判断 · M2 季节节奏 · M3 竞品价格带 · M4 消费者反馈 · M5 三道门翻单评审"]
    TD --- TD1["营收/毛利 · 角色品类结构 · 价格带一致 · Oracle MFP 前瞻覆盖库销比"]
    BU --- BU1["15列季度工作表 · 跨渠道控价表 · 物理库存调拨建议"]
    BU --> A["跨模型独立审计 (R4) 与 PNG 渲染核验"]
    A --> O["下游单款利润测算与订货会评审"]
```

---

## Skills 目录

| Skill | 适用阶段与范围 | 内置脚本与模板 | 什么时候用 |
|---|---|---|---|
| **[`merch-market-insights`](./skills/merch-market-insights/SKILL.md)** | 可插拔外部信号处理：**趋势判断（`M1`）**、季节波段（`M2`）、竞品价格带空白（`M3`）、消费者反馈（`M4`）与**三道门翻单/上新分流（`M5`）** | • [市场简报审计脚本](./skills/merch-market-insights/scripts/audit_market_brief.py)<br>• [可插拔数据源注册表模板](./skills/merch-market-insights/assets/source_registry_template.json)<br>• [市场信号简报模板](./skills/merch-market-insights/assets/market_signal_brief_template.json) 与 [示例数据](./skills/merch-market-insights/examples/sample_activewear_signal.json)<br>• [数据源分级规范](./skills/merch-market-insights/references/source_governance_and_grading.md) 与 [三道门翻单规范](./skills/merch-market-insights/references/rebuild_three_gate.md) | 在做 Top-Down 预算之前校验品类趋势与价格带，或在 Bottom-Up 落地阶段用来判断待分配缺口该补什么款、老款值不值得重做。 |
| **[`merch-topdown-plan`](./skills/merch-topdown-plan/SKILL.md)** | 年度与季度自上而下（Top-Down）财务、品类结构、价格带及库存规划（`TD-1` → `TD-6.2`） | • [Oracle MFP 前瞻覆盖到货计算器](./skills/merch-topdown-plan/scripts/forward_cover_receipts.py)<br>• [TD 阶段检查清单 JSON](./skills/merch-topdown-plan/assets/td_gate_checklist.json)<br>• [模拟库存测算示例](./skills/merch-topdown-plan/examples/sample_mfp_case.json)<br>• [前瞻覆盖公式与公开基准](./skills/merch-topdown-plan/references/mfp_forward_cover.md) 与 [Excel COM 工程规范](./skills/merch-topdown-plan/references/excel_com_hygiene.md) | 在拆到单款之前，先锁死品牌的营收、毛利、角色结构、价格带和月度库销比底线。 |
| **[`merch-bottomup-plan`](./skills/merch-bottomup-plan/SKILL.md)** | 多渠道自下而上（Bottom-Up）SPU 季度工作簿、同比总结、全渠道控价与物理库存调拨（`BU-1` → `BU-5`） | • [服饰品类优先级归类器](./skills/merch-bottomup-plan/scripts/classify_taxonomy.py)<br>• [清货 90% 上限与“余”字公式校验器](./skills/merch-bottomup-plan/scripts/verify_bu_math.py)<br>• [15 列工作表字段规范 CSV](./skills/merch-bottomup-plan/assets/worklist_15col_schema.csv)<br>• [多渠道再分配与控价示例](./skills/merch-bottomup-plan/examples/sample_reallocation_case.json)<br>• [工作簿结构规范](./skills/merch-bottomup-plan/references/bu_workbook_spec.md) 与 [再分配与审计门禁](./skills/merch-bottomup-plan/references/reallocation_and_audit_gates.md) | 在封版 Top-Down 工作簿之上生成给买手/商品人员日常使用的分渠道与全品牌工作簿，同时保证原有 Top-Down 工作表零改动。 |

---

## 可插拔数据源机制（`merch-market-insights`）

不同团队手头的行业工具各不相同，本工具不绑定任何单一付费平台。使用者只需在 `source_registry_template.json` 中登记自己现有的免费、付费或本地资料，Skill 会自动完成格式归一化、时效校验（TTL）、`T1`–`T4` 权重分级以及跨渠道信号冲突识别：

| 证据等级 | 可接入的数据源示例 | 在企划中的定位 |
|---|---|---|
| **`T1` 硬数据面板** | 平台销量/榜单面板、多年搜索指数（如 Google Trends）、公开类目销售数据 | 校验季节波段、主流价格带分布，确认大众市场真实需求 |
| **`T2` 专业预测与竞品档案** | 行业趋势预测报告（如 WGSN、Edited）、NotebookLM 整理文档、结构化竞品价格表 | 判断未来 6–18 个月廓形/面料/色彩生命周期（`M1`）与零售价天花板 |
| **`T3` 社交热度与买家评价** | 短视频/图文趋势中心、Pinterest、社区讨论（Reddit/小红书等）、1–3 星中差评 | 捕捉早期风向与版型/面料改进点（**不可单独用于拍板大货采买量**） |
| **`T4` 零散观察** | 单篇资讯、个别达人视频、展会纪要 | 仅作初期 `HYPOTHESIS`（假设），进入预算前必须由 `T1`/`T2` 交叉验证 |

---

## 工具实测输出示例

<details>
<summary><b>示例 1 — 用 Oracle MFP 前瞻覆盖法消除年中缺货低谷（<code>forward_cover_receipts.py</code>）</b></summary>

```text
Case: Acme Activewear - Continuing Cohort (Synthetic Example) (Floor T = 1.8x)
Opening Stock F = $220,000.00 | Annual OTB Cap E = $1,240,000.00 | Annual COGS = $1,340,000.00 | Dec EOM = $120,000.00
Static Baseline <1.0x months : [3, 8, 9]
Forward-Cover  <1.0x months : None (min BOM STS = 1.80x, conservation=True)

Month |     COGS | Static Rec | Static BOM_STS | FC Rec     | FC BOM_STS |   FC EOM
--------------------------------------------------------------------------------------
  M01 |   85,000 |          0 |          2.59x |     30,600 |      2.59x |  165,600
  M03 |  115,000 |    620,000 |          0.37x |    142,000 |      1.80x |  234,000
  M08 |   95,000 |          0 |          0.42x |    113,000 |      1.80x |  189,000
  M09 |  105,000 |    620,000 |         -0.52x |    114,000 |      1.80x |  198,000
  M12 |  105,000 |          0 |          2.14x |     36,000 |      1.80x |  120,000
```
*年度总到货预算（`$124 万`）和年末目标库存（`$12 万`）一分不变，仅通过重排到货节奏，就把原本 3 月、8 月、9 月的断货低谷（`0.37x / 0.42x / -0.52x`）全部拉平到 `1.80x` 安全水位。*
</details>

<details>
<summary><b>示例 2 — 自动审查市场简报的过期来源、渠道背离与翻单三道门（<code>audit_market_brief.py</code>）</b></summary>

```text
Brief: Acme Activewear - 2027 H1 Market Signal Brief (Synthetic Example) (as_of=2026-11-30)
Sources: 5 (stale=0) | Claims: 2 | Themes: 3 | Rebuild Checks: 2
Detected Channel-Lag Conflicts: 1
AUDIT STATUS: PASS
```
*自动拦截过期报告（`STALE_REFERENCE`）、社交走热但平台销量持平的背离信号（`CHANNEL_LAG_OR_HYPE`）、缺少反证的结论、缺乏历史样本支撑的大额增量预估，以及未过三道门就批准翻单的违规操作。*
</details>

---

## 核心设计原则

1. **证据分级的市场信号，不靠拍脑袋追风口** — 明确区分社媒先导信号（`T3`）与大众渠道实销（`T1`），自动标记过期资料，要求结论提供反证，并对老款翻单执行**三道门审查**（内部归因 + 外部趋势 + 同系新款蚕食）。
2. **用前瞻覆盖法（Forward-Cover）替代静态 50/50 到货** — 在锁定的年度 OTB 上限和年末库存目标内，按次月销售成本倒推月度到货（新品 `1.5x` / 持续款 `1.8x` 期初覆盖底线），从根源避免年中断货。
3. **只做有据可依的再分配，严禁硬凑 100% 填满** — 只给有现货、有近期动销的款在正缺口内做分配；物理库存清货按 `90%` 上限向下取整到分（`ROUND_FLOOR`）；把真正的增长缺口留给商品团队决策，绝不伪造 SPU 占位。
4. **日常工作表与跨渠道治理拆开摆放** — 季度工作表保持干净统一的 `15` 列可见字段（外加 `4` 列隐藏计算列）；统一零售价（MSRP）/ `≥80%` 控价底线与跨渠道物理库存调拨独立成表，互不干扰。
5. **非空转校验门禁 + 跨模型独立审计（R4）** — 每个里程碑封版前必须锁死 SHA-256、核对继承自 Top-Down 的工作表零改动、人工目视检查渲染后的 PNG 视图，并由**与编写者不同厂商的模型**执行只读独立审计，达到 `0 P0 / 0 P1 / 0 P2` 方可封版。

---

## 快速上手

### 安装到你的 AI Agent 工作区
将任意或全部 Skill 文件夹复制到你的 Agent 技能目录（`.agents/skills/`、`.claude/skills/` 或 `.cursor/skills/`）：

```bash
git clone https://github.com/Lao-Young/merchandising-planning-skills.git
cp -r merchandising-planning-skills/skills/merch-market-insights <你的项目目录>/.agents/skills/
cp -r merchandising-planning-skills/skills/merch-topdown-plan    <你的项目目录>/.agents/skills/
cp -r merchandising-planning-skills/skills/merch-bottomup-plan   <你的项目目录>/.agents/skills/
```

### 直接运行内置 Python 工具（零第三方依赖）
仅需 Python 3.10+，无需 `pip install` 任何依赖包：

```bash
# 1. 审计一份结构化市场信号简报（M1-M5、时效、渠道冲突与三道门翻单）
python skills/merch-market-insights/scripts/audit_market_brief.py \
  --input skills/merch-market-insights/examples/sample_activewear_signal.json

# 2. 对比静态 50/50 到货与 Oracle MFP 前瞻覆盖到货方案
python skills/merch-topdown-plan/scripts/forward_cover_receipts.py \
  --input skills/merch-topdown-plan/examples/sample_mfp_case.json

# 3. 演示服饰品类优先级归类（连体优先于短裤，短裤优先于长裤）
python skills/merch-bottomup-plan/scripts/classify_taxonomy.py --demo

# 4. 校验 90% 清货上限向下取整、80% 控价底线及新品未上市月份“余”字防串算逻辑
python skills/merch-bottomup-plan/scripts/verify_bu_math.py \
  --input skills/merch-bottomup-plan/examples/sample_reallocation_case.json

# 5. 运行全量自动化测试与公开仓库防泄露检查
python -m unittest discover -s tests -v
```

---

## 仓库目录结构

```text
merchandising-planning-skills/
├── README.md                              # 英文首页
├── README.zh-CN.md                        # 中文首页
├── LICENSE
├── skills/
│   ├── merch-market-insights/             # 市场与趋势信号 (M1-M5)
│   │   ├── SKILL.md
│   │   ├── references/
│   │   ├── scripts/audit_market_brief.py
│   │   ├── assets/
│   │   └── examples/
│   ├── merch-topdown-plan/                # 自上而下财务与库存规划 (TD-1..6.2)
│   │   ├── SKILL.md
│   │   ├── references/
│   │   ├── scripts/forward_cover_receipts.py
│   │   ├── assets/
│   │   └── examples/
│   └── merch-bottomup-plan/               # 自下而上 SPU 分配与控价治理 (BU-1..5)
│       ├── SKILL.md
│       ├── references/
│       ├── scripts/
│       │   ├── classify_taxonomy.py
│       │   └── verify_bu_math.py
│       ├── assets/
│       └── examples/
└── tests/
    └── test_skills_suite.py
```

---

## 业务边界说明

本套 Skills 产出的是**经过分级的市场简报、财务与库存规划底线、SPU 分配草案及跨渠道治理诊断**。技术门禁与独立审计通过（`PASS`）仅代表口径与逻辑成立，不替代人工商业拍板、工厂核价或采购单（PO）审批。

## 开源协议

[MIT License](./LICENSE)
