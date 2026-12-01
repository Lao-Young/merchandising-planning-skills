# 零售商品企划 AI 技能包（Merchandising Planning Skills）

[English](./README.md) | **简体中文**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-Claude%20%7C%20Codex%20%7C%20Cursor%20%7C%20Antigravity-emerald)](https://agentskills.io)
[![示例 Excel 工作簿](https://img.shields.io/badge/示例%20Excel-6%20个实时联动页签-0F766E)](./examples/acme_activewear_2027_plan.xlsx)

**让 AI 按专业商品企划的方法交付能直接上会拍板的 Excel 工作簿、月度到货表与控价清单，而不是凭感觉凑数。**

这套开源技能包面向多渠道零售与服饰品牌（官网直营 DTC、平台电商、社交电商、批发与线下门店通用），覆盖从**市场趋势判断**、**年度大盘与库存锁死**到**季度单款落位与跨渠道控价**的完整链路——直接用你手头的表格和报告，不绑定付费数据库，不需要额外装 Python 依赖包。

![Acme Activewear 2027 年度商品企划管理层总览](./assets/executive_summary_preview.zh-CN.svg)

> **60 秒直接体验**：下载内置的模拟品牌示例工作簿 [**`acme_activewear_2027_plan.xlsx`**](./examples/acme_activewear_2027_plan.xlsx)（6 个实时公式联动页签，100% 模拟服饰品牌 *Acme Activewear*）。打开后随便修改任意黄色单元格——调一下库销比底线、在买手月度表里填一个 `"余"` 或 `"REM"`、或者把社媒售价拉低——就能立刻看到断货预警、上市前锁零拦截和破价标红自动联动。

---

## 你可以直接这样问 AI（提问 → 交付物）

安装后用日常中文或英文提问即可，每类问题都会落成一份可以直接拿去开会的清晰交付物：

| 你可以这样问 | AI 交付什么 | 对应示例页签 |
|---|---|---|
| *“帮我梳理手头的趋势报告、搜索曲线和 1–3 星差评，先校准明年方向。”* | **市场趋势简报**：区分跨渠道真需求与社媒虚火，自动标出过期资料 | [页签 06](./examples/acme_activewear_2027_plan.xlsx) |
| *“老款 ACME-LEG-OLD01 下滑了，该花预算翻单，还是把预算转做新款？”* | **老款翻单“三道关”决策卡**（批准翻单 / 拆解转新款 / 清货退出） | [页签 06](./examples/acme_activewear_2027_plan.xlsx) |
| *“算一下按我们现在的全年到货节奏，年中会不会在同样预算下突然断货？”* | **12 个月前瞻覆盖到货表**：全年总预算不变，彻底消除年中断货低谷 | [页签 02](./examples/acme_activewear_2027_plan.xlsx) |
| *“把锁定的大盘目标拆成买手每周能直接填报的 Q1 单款工作表。”* | **15 列季度买手工作表**：黄色可填区、上市前自动锁零、新品缺口留白 | [页签 03](./examples/acme_activewear_2027_plan.xlsx) |
| *“核对一下亚马逊和社交电商的实售净价，有没有大促破价反噬官网？”* | **独立跨渠道控价底线表（MAP）**：自动标出低于官网 80% 的破价款 | [页签 04](./examples/acme_activewear_2027_plan.xlsx) |
| *“哪些仓库压了滞销库存，在打折清货前能先调拨给动销好的渠道？”* | **5 维跨仓物理调拨清单**：算清可调出件数与对应库存成本 | [页签 05](./examples/acme_activewear_2027_plan.xlsx) |

---

## 解决零售团队每天最头疼的 4 个真实问题

### 1. 年度采买与库存节奏 — 同样预算，为什么不再年中断货？
传统按“上半年/下半年各进一半（50/50）”排到货，旺季来临前经常把库存卖穿。改用**按次月销量倒推到货（前瞻覆盖法）**，全年采买总额一分不增，就能把每个月的期初库存稳在安全线上。

![月度库销比对比：传统 50/50 到货 vs. 前瞻覆盖到货](./assets/forward_cover_comparison.zh-CN.svg)

- **改造前（传统 50/50 到货）**：3 月库销比掉到 `0.37x`，8 月掉到 `0.42x`，9 月直接打穿到 `-0.52x`（负库存缺货）。
- **改造后（`1.80x` 前瞻覆盖底线）**：**全年 12 个月 0 次断货**，全年采买预算严守 `$1.24M`、年末库存同为 `$120K`。*（对应示例工作簿 `02_TopDown_ForwardCover` 页签，也可运行 [`forward_cover_receipts.py`](./skills/merch-topdown-plan/scripts/forward_cover_receipts.py) 试算。）*

---

### 2. 季度单款落位 — 给买手干净好用的表，绝不为了好看硬凑 100%
普通 AI 做的企划表动辄堆四五十列，还会给早就停卖或没货的老款瞎填业绩来凑满 100%。这套技能把日常填报收口成**精简 15 列工作表**（底层 4 列有效值公式自动隐藏），买手只动黄色单元格，真实增长缺口清清楚楚留给团队决策。

![Q1 买手季度工作表 — 精简 15 列填报界面](./assets/merchant_worklist_preview.zh-CN.svg)

- **上市前自动锁零拦截**：2027 年 2 月才上市的新品（`NEW-27Q1-01`），如果买手误在 1 月填了 `$2,500`，有效值自动归零并亮黄牌提醒，3 月自动补足差额，绝不污染季度汇总。
- **填“余”自动算差额**：任选一个月输入 `"余"` 或 `"REM"`，Excel 自动补齐季度目标的剩余金额；若同一行误填两个 `"余"`，立刻标红报错。
- **清货严卡 90% 库存上限 + 真实留白**：清货款 `ACME-CLR-01` 严守现有库存 90% 可卖上限（向下截断至 `$5,325.66`）；`NEW-27Q1-OPEN` 保持 `$0`，把 `$10.2 万` 新品缺口留给买手挑选真正能打的款式。

---

### 3. 跨渠道控价防反噬 + 滞销库存先调拨再打折
社交电商和货架平台一旦叠券破价，官网正价转化立刻掉头；但如果把控价和调拨塞进买手日常填报表，表格又会变得极难看懂。这套体系把**跨渠道控价**与**跨仓物理调拨**做成独立治理页签，老板开会一眼拍板。

![独立跨渠道治理页签 — 控价底线（MAP）与滞销库存调拨](./assets/governance_pricing_transfer.zh-CN.svg)

- **跨渠道控价底线监控（页签 04）**：以官网实售净价为锚，严守 `≥80%` 渠道底线。一眼揪出 `ACME-CORE-01`（社交电商 `$27.00`，仅官网 `60.0%`，破价 `-$9.00`）和 `ACME-SHRT-03`（`72.1%`，破价 `-$2.70`），及时收回叠加券。
- **5 维跨仓物理调拨清单（页签 05）**：同时过 5 道硬门槛（富余件数 `≥200`、成本 `≥$1,500`、库销比 `≥6.0 月`、目标渠道在售延续、目标渠道年销 `≥$10K`），筛出 **`700 件`（`$5,680` 库存成本）** 优先调拨消化，小额长尾和淘汰款一律暂缓不瞎折腾运费。

---

### 4. 老款翻单“三道关” — 别把宝贵预算浪费在过气老款上
畅销老款下滑时，团队最容易凭直觉要求“再翻一单”。通过市场趋势简报与三道关审核，在批预算前同时核清**内部断货归因、外部趋势方向、同类新款有没有把它替代掉**。

![市场趋势洞察与老款翻单“三道关”决策卡](./assets/market_rebuild_triage.zh-CN.svg)

- **防把“社媒一阵风”当成大众刚需**：自动识别 `TREND-02`（社媒热度上升、但货架电商持平），发出**渠道滞后预警 → 仅做小批量胶囊测款**，避免盲目押大货。
- **三道关拦住无效翻单**：批准 `ACME-BRA-CORE04`（三关全过——下滑只是因为中大码断货 11 周）；果断拦下 `ACME-LEG-OLD01`（`$13.5 万`——撞色网纱趋势已衰退且被无痕新款替代，拆解转做新款）与 `ACME-TOP-OLD07`（`$4.8 万`——版型退货率 42%），直接帮品牌省下 **`$18.3 万` 无效翻单预算**。

---

## 三个技能如何衔接

```mermaid
flowchart LR
    M["1. 看市场与趋势\n(merch-market-insights)"] --> TD["2. 定大盘与库存\n(merch-topdown-plan)"]
    M --> BU["3. 落单款与控价\n(merch-bottomup-plan)"]
    TD --> BU
    M --- M1["趋势判断 · 季节波段 · 竞品价格带 · 买家差评 · 翻单三道关"]
    TD --- TD1["营收与毛利 · 品类结构 · 价格带 · 月度前瞻库销比与到货"]
    BU --- BU1["15列季度工作表 · 跨渠道控价表 · 5维库存调拨清单"]
    BU --> A["独立复核与成表视觉检查"]
    A --> O["进入单款核价与订货会拍板"]
```

| 技能 | 核心产出与校验 | 什么时候用 | 详细规范 |
|---|---|---|---|
| **1. 市场与趋势洞察** | 有证据分级的趋势简报、资料时效与渠道冲突检查、竞品价格空白、买家版型/面料痛点、翻单三道关 | 做年度/季度目标前校准方向；或单款留白缺口需要决定补什么新品时 | [`merch-market-insights`](./skills/merch-market-insights/SKILL.md) |
| **2. 自上而下规划（Top-Down）** | 年度/季度营收与毛利主干、角色品类结构、价格带分布、前瞻覆盖月度到货表 | 拆到具体款式之前，先把财务目标和库存安全底线锁死 | [`merch-topdown-plan`](./skills/merch-topdown-plan/SKILL.md) |
| **3. 自下而上落地（Bottom-Up）** | 管理层总览、15 列买手季度工作表、独立跨渠道控价表、5 维库存调拨清单、成表视觉核查 | 大盘签字后，生成买手和运营每周直接填报、跟踪的执行工作簿 | [`merch-bottomup-plan`](./skills/merch-bottomup-plan/SKILL.md) |

### 为什么比普通“AI 写企划表”更靠谱？
- **自带数据，不绑定付费工具**：不管你手里是免费搜索趋势、评价导出，还是付费行业报告，都能直接喂进去。
- **开箱即用，Windows 与 macOS 通用**：内置测算与校验工具仅需标准 Python 3.10+，无需额外装包。
- **交付干净、无广告页脚**：成表无任何工具水印或推广尾巴，原有大盘页签一分不改，封版前坚持逐页视觉检查。

---

## 如何开始使用

### 1. 一行命令装进你的 AI 助手
支持 **Claude Code、Codex、Cursor、Antigravity** 等主流 Agent Skills 工具：

```bash
npx skills add Lao-Young/merchandising-planning-skills
```

也可以手动克隆并复制需要的技能文件夹到你的工作目录：

```bash
git clone https://github.com/Lao-Young/merchandising-planning-skills.git
cp -r merchandising-planning-skills/skills/merch-market-insights <你的工作目录>/.agents/skills/
cp -r merchandising-planning-skills/skills/merch-topdown-plan    <你的工作目录>/.agents/skills/
cp -r merchandising-planning-skills/skills/merch-bottomup-plan   <你的工作目录>/.agents/skills/
```

### 2. 打开示例 Excel 或试跑测算小工具（可选）
- **示例工作簿**：直接用 Excel、WPS、LibreOffice 或 Google Sheets 打开 [`examples/acme_activewear_2027_plan.xlsx`](./examples/acme_activewear_2027_plan.xlsx)。
- **命令行测算与校验工具**（仅需标准 Python 3.10+，无需额外装包）：

```bash
# 试算“传统 50/50 到货 vs. 前瞻覆盖到货”的月度库销比对比
python skills/merch-topdown-plan/scripts/forward_cover_receipts.py \
  --input skills/merch-topdown-plan/examples/sample_mfp_case.json

# 检查市场简报有没有过期资料、渠道冲突或翻单三道关漏洞
python skills/merch-market-insights/scripts/audit_market_brief.py \
  --input skills/merch-market-insights/examples/sample_activewear_signal.json

# 校验服饰品类归类、90% 清货上限、跨渠道控价底线与 5 维调拨门槛
python skills/merch-bottomup-plan/scripts/classify_taxonomy.py --demo
python skills/merch-bottomup-plan/scripts/verify_bu_math.py \
  --input skills/merch-bottomup-plan/examples/sample_reallocation_case.json
```

<details>
<summary><b>查看完整目录结构与自动化测试命令（开发者参考）</b></summary>

```text
merchandising-planning-skills/
├── README.md                                  # 英文说明
├── README.zh-CN.md                            # 中文说明
├── LICENSE
├── assets/                                    # 中英文成表预览图与社交分享封面
├── examples/
│   └── acme_activewear_2027_plan.xlsx         # 6 页签实时公式联动示例 Excel
├── skills/
│   ├── merch-market-insights/                 # 市场与趋势洞察（规范 + 模板 + 复核脚本）
│   ├── merch-topdown-plan/                    # 自上而下规划（规范 + 公开基准 + 到货测算脚本）
│   └── merch-bottomup-plan/                   # 自下而上落地（规范 + 15列表头模板 + 校验脚本）
└── tests/
    └── test_skills_suite.py                   # 自动化测试：python -m unittest discover -s tests -v
```
</details>

---

## 使用边界

这套技能帮你把**市场判断、财务库存底线、单款分配工作表与控价调拨风险**理顺算准，方便团队拿去开会拍板。仓库内所有案例与示例工作簿均使用 **100% 模拟数据**。任何工具或自动校验通过都不等同于最终的商业审批、工厂核价或下单指令。

## 开源协议

[MIT License](./LICENSE)
