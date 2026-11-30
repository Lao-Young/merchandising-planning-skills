# 零售商品企划 AI 技能包（Merchandising Planning Skills）

[English](./README.md) | **简体中文**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-Claude%20%7C%20Codex%20%7C%20Cursor%20%7C%20Antigravity-emerald)](https://agentskills.io)

**让 AI 按专业商品企划的方法干活，而不是凭感觉凑数。**

这套开源技能包面向多渠道零售与服饰品牌（官网直营、平台电商、社交电商、批发与线下门店通用），把一套成熟的年度/季度商品企划流程拆成三个可以直接交给 AI 执行的环节：

1. **先看市场与趋势**：整理你手头的趋势报告、搜索热度、竞品价格与买家评价，判断哪些风格在起势、哪些老款已经过气、不值得再花预算重做。
2. **再定大盘与库存**：算清全年营收、毛利、品类与价格带结构，按未来销量倒推每个月的到货节奏，解决“预算没超，但年中突然断货”的老毛病。
3. **最后落到单款与控价**：生成买手日常能直接上手的季度工作表，把跨渠道控价底线和库存调拨单独理清，不为了凑满 100% 而硬编数据，也不破坏原有底表。

---

## 整体流程

```mermaid
flowchart LR
    M["1. 看市场与趋势\n(merch-market-insights)"] --> TD["2. 定大盘与库存\n(merch-topdown-plan)"]
    M --> BU["3. 落单款与控价\n(merch-bottomup-plan)"]
    TD --> BU
    M --- M1["趋势判断 · 季节波段 · 竞品价格带 · 买家反馈 · 翻单评估"]
    TD --- TD1["营收与毛利 · 品类结构 · 价格带 · 月度库销比与到货节奏"]
    BU --- BU1["季度分配工作表 · 跨渠道控价表 · 库存调拨建议"]
    BU --> A["独立复核与成表检查"]
    A --> O["进入单款核价与订货会决策"]
```

---

## 包含哪三个技能？

| 技能 | 解决什么业务问题 | 什么时候用 | 详细入口 |
|---|---|---|---|
| **1. 市场与趋势洞察** | 把你手头的免费/付费行业资料整理成有据可查的结论：区分“真趋势”和“一阵风”，找出竞品价格空白、买家吐槽最多的版型/面料问题，并把关老款到底该**重做、清货还是换成新款**。 | 做年度/季度预算前校准方向；或单款分配留下缺口时，决定该补什么新品。 | [`merch-market-insights`](./skills/merch-market-insights/SKILL.md) |
| **2. 自上而下规划（Top-Down）** | 先把品牌大盘锁牢：年度/季度营收、毛利、新老款品类结构、价格带分布，以及按**前瞻覆盖思路**倒推的月度到货计划，守住每个月的库存安全水位。 | 在拆到具体款式之前，先把财务目标和库存节奏对齐。 | [`merch-topdown-plan`](./skills/merch-topdown-plan/SKILL.md) |
| **3. 自下而上落地（Bottom-Up）** | 在锁定的大盘基础上，生成各渠道和全品牌的季度工作簿：只给有现货、有动销的款做分配，留出真实增长缺口给团队讨论，并把**统一零售价/控价底线**和**跨渠道库存调拨**单独成表。 | 大盘目标定下来之后，落成买手和运营每周能直接填报、跟踪的执行表。 | [`merch-bottomup-plan`](./skills/merch-bottomup-plan/SKILL.md) |

---

## 为什么和普通“AI 写企划”不一样？

做商品企划的人用 AI，最怕的不是写不出方案，而是 **AI 看起来很专业，细查全是坑**。这套技能专门堵住了日常落地中最容易翻车的五个地方：

- **你有什么资料就用什么，不绑定付费工具**：不管你手里只有 Google Trends、小红书/Reddit 评论和几份 PDF，还是有专业行业数据库，都能直接喂进去；资料太旧或渠道结论打架（比如社媒很火但货架电商不动销），会直接提醒，不会挑好听的报喜。
- **不靠“半年平分”排到货，避免年中断货**：传统按固定比例排到货，旺季前经常把库存卖穿；这套方法在不增加全年采买预算的前提下，按次月销量倒推到货，把每个月的期初库存稳在安全线上。
- **绝不为了好看硬凑 100% 分配率**：没有库存或早已停卖的款不强行塞进计划；清货金额严格卡在现有库存可卖上限之内；真实的新品增长缺口清清楚楚留出来给买手做决策。
- **日常填报和价格/调拨治理分开，不把表格做烂**：买手用的季度表保持精简清晰；跨渠道控价（统一零售价 + 折扣底线）和库存调拨建议放在独立页签，老板一眼能看清风险，买手也不必在几十列里翻找。
- **谁做的表，不能只由自己检查**：每一版封版前都要核对原有大盘一分不差、把表格导出成图片肉眼看版面有没有错位或显示 `###`，再换另一个模型独立复核一遍才算过关。

---

## 实际效果对比

![月度库销比对比：传统 50/50 到货 vs. 前瞻覆盖到货](./assets/forward_cover_comparison.zh-CN.svg)

<details>
<summary><b>案例 1：同样预算下，为什么换一种到货排法就能消除年中断货？</b></summary>

用一套模拟服饰数据对比：同样是期初库存 `$22 万`、全年采买预算 `$124 万`、年末库存 `$12 万`——

```text
按传统“上半年/下半年各进一半”排到货：
  3 月期初库销比掉到 0.37x（严重缺货）
  8 月掉到 0.42x，9 月直接变成 -0.52x（卖穿）

改用“按次月销量前瞻覆盖（1.8x 底线）”重排到货节奏：
  全年 12 个月 0 次缺货，最低库销比稳在 1.80x，全年采买总额和年末库存一分不变。
```
*仓库内置了可直接运行的测算脚本（[`forward_cover_receipts.py`](./skills/merch-topdown-plan/scripts/forward_cover_receipts.py)）和示例数据（[`sample_mfp_case.json`](./skills/merch-topdown-plan/examples/sample_mfp_case.json)），改几行数字就能套到自己的品牌上试算。*
</details>

<details>
<summary><b>案例 2：市场趋势结论怎么避免“报喜不报忧”？</b></summary>

仓库内置了市场简报复核工具（[`audit_market_brief.py`](./skills/merch-market-insights/scripts/audit_market_brief.py)）与示例简报（[`sample_activewear_signal.json`](./skills/merch-market-insights/examples/sample_activewear_signal.json)），会自动检查：
- 引用的行业报告或平台数据是不是已经过期；
- 社媒热度高、但大众电商卖不动的情况有没有明确提示“先小批量测款，别直接押大货”；
- 老款想申请大额预算翻单时，有没有同时查清“内部断货原因 + 外部审美趋势 + 同类新款有没有把它替代掉”。
</details>

---

## 如何开始使用

### 1. 装进你的 AI 助手
一行命令直接安装（支持 Claude Code、Codex、Cursor、Antigravity 等）：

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

### 2. 体验内置的测算与校验小工具（可选）
所有小工具只用标准 Python（3.10+）即可运行，不需要额外装包：

```bash
# 试算“传统到货 vs 前瞻覆盖到货”的月度库销比对比
python skills/merch-topdown-plan/scripts/forward_cover_receipts.py \
  --input skills/merch-topdown-plan/examples/sample_mfp_case.json

# 检查一份市场趋势简报有没有过期资料、渠道冲突或翻单漏洞
python skills/merch-market-insights/scripts/audit_market_brief.py \
  --input skills/merch-market-insights/examples/sample_activewear_signal.json

# 体验服饰品类归类与控价/清货上限校验
python skills/merch-bottomup-plan/scripts/classify_taxonomy.py --demo
python skills/merch-bottomup-plan/scripts/verify_bu_math.py \
  --input skills/merch-bottomup-plan/examples/sample_reallocation_case.json
```

<details>
<summary><b>查看完整目录结构与自动化测试命令（开发者参考）</b></summary>

```text
merchandising-planning-skills/
├── README.md                          # 英文说明
├── README.zh-CN.md                    # 中文说明
├── LICENSE
├── skills/
│   ├── merch-market-insights/         # 市场与趋势洞察（规范 + 模板 + 复核脚本）
│   ├── merch-topdown-plan/            # 自上而下规划（规范 + 公开基准 + 到货测算脚本）
│   └── merch-bottomup-plan/           # 自下而上落地（规范 + 15列表头模板 + 校验脚本）
└── tests/
    └── test_skills_suite.py           # 自动化测试：python -m unittest discover -s tests -v
```
</details>

---

## 使用边界

这套技能帮你把**市场判断、财务库存底线、单款分配方案与控价风险**理顺算准，方便团队拿去开会拍板；但任何工具或校验通过都不等同于最终的商业审批、工厂核价或下单指令。

## 开源协议

[MIT License](./LICENSE)
