# 因子研究记录

[研究手记](workflow-zh.md) · [English](#english) · [首页](../README.md)

复制下方内容，每个候选留一份。开跑前填前两节，结果出来后保留当时的预测。新增解释写在最后一节。

```md
## 问题与选择
- 研究来源、发布日期、关联家族、已用窗口及用途
- 预期现象、竞争解释、哪种结果会让我放弃这个想法
- 候选公式、单位、字段、缺失处理、简单对照、保留条件
- 请 Agent 找一个能提高评分却违背原预测的改法。撤掉哪一项能把它识别出来？
- 两股排序核对（同涨 / 同跌）、选中的方案、开跑决定
- 版本、信号编号、组合编号、父版本及实际父组合

## 开跑前
- 开发期、留出期、日历覆盖、重叠预查、评价副本
- 模板、可见时点、成交窗口、限价与结转、基线费率、本金
- 风格参照、公司池判定方向、配对滞后、归因容差
- 字段更新日和覆盖、V1 到 V2 的处理、短窗实跑记录

## 开发期结果
每个对照单独复制下表。增量为候选减对照，统一日期和本金，缺失时写原因。

| 股票池 | 配对日期 | 覆盖 | 毛收益 | 毛增量 | 10 / 20 / 30 bp 净增量 | 区间 |
| --- | --- | --- | --- | --- | --- | --- |
| Ashare | | | | | | |
| TOP2000 | | | | | | |
| TOP1000 | | | | | | |
| TOP450 | | | | | | |
| HS300 | | | | | | |
| ZZ500 | | | | | | |

- 分年表现、候选相关性、参数与交易稳健性、公司池两端、Barra
- 模拟执行、成交核验、归因对账、报告位置
- 未达条件、数据不足、运行故障和不适用项

## 研究员决定
- 一共试过哪些窗口、参数和组合？去掉贡献最集中的日期后，结论如何变化？
- 哪条预测得到支持，哪些解释是看过结果后才想到的
- 继续哪些方向或为何停止，下一轮改动与父组合
- 仅候选存档或正式冻结、同窗版本清单、使用记录、验收结论
- 交付文件校验和目标环境复现记录
```

## English

[Research notes](workflow-en.md) · [Home](../README.en.md)

Copy once per candidate. Complete the first two sections before the run. Preserve the original predictions and put later explanations in the final section.

```md
## Question and selection
- Source, publication date, related families and previously used windows
- Prediction, competing explanation and a result that would change my mind
- Formula, units, inputs, missing values, simple control and retention rule
- Ask the agent to improve the score while violating the prediction. What could I remove to expose that shortcut?
- Two-stock checks on gains and losses, chosen designs and approval to run
- Version, signal ID, portfolio ID, parent version and actual parent portfolio

## Before running
- Development and holdout dates, calendar, overlap audit and evaluation snapshot
- Template, availability, execution window, limits, carry, baseline fees and capital
- Styles, correlation policy, paired lag and attribution tolerance
- Input freshness and coverage, V1 to V2 changes and short-run evidence

## Development
Repeat per comparator. Subtract it from the candidate on matched dates and capital. Explain missing values.

| Universe | Dates | Coverage | Gross return | Gross delta | Net delta at 10 / 20 / 30 bp | Interval |
| --- | --- | --- | --- | --- | --- | --- |
| Ashare | | | | | | |
| TOP2000 | | | | | | |
| TOP1000 | | | | | | |
| TOP450 | | | | | | |
| HS300 | | | | | | |
| ZZ500 | | | | | | |

- Years, rank correlations, robustness, both correlation extremes and Barra
- Simulation, fill verification, attribution reconciliation and reports
- Failed criteria, missing data, execution errors and inapplicable tests

## Researcher decision
- Which windows, parameters and portfolios did I try? What changed when I excluded the most influential dates?
- Supported predictions and explanations that arose after seeing results
- Directions retained or reason to stop, next change and parent portfolio
- Candidate archive or formal freeze, joint versions, window use and validation
- Delivery hashes and reproduction in the target environment
```
