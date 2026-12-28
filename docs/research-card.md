# 因子研究记录

[筹码研究记录](chip-age/README.md) · [English](#english) · [首页](../README.zh-CN.md)

每个候选使用一份记录。实验前填写研究假设和比较条件，完成短窗后补充数据核验结果。保留原始预测，事后解释单独记录。

<details>
<summary>示例 · 第五轮浮盈筹码持有期实验的任务说明</summary>

1. **设计**　以第四轮选定版本为父版。分别提出调整附加风险控制和缩短回看期的方案，列明每版改动项、固定项和预期排序。研究员选定方案后再运行。
2. **执行**　为每个候选建立仅取消浮盈筛选的配对对照。六个股票池分别运行。每池共用一份父版和三份风格参照，保存配置与盈亏流水指纹。
3. **输出**　按股票池分行、候选分列，分别列示候选减父版、候选减配对对照的净年化收益差。标注符号相反的结果和缺失原因。完整保留六个候选，交由研究员评审。

</details>

## 记录模板

```md
## 问题与选择
- 研究来源、发布日期、关联家族、已用窗口及用途
- 预期现象、竞争解释、哪种结果会让我放弃这个想法
- 候选公式、单位、字段、缺失处理、简单对照、保留条件
- 请 Agent 找一个能提高评分却违背原预测的改法。撤掉哪一项能把它识别出来？
- 两股排序核对（同涨 / 同跌）、选中的方案、开跑决定
- 研究起点、累计轮次、同轮版本、信号编号、组合编号、父版本及实际父组合
- 配对对照只改了哪一项？其余条件能否保持一致？

## 开跑前
- 开发期、留出期、日历覆盖、重叠预查、评价副本
- 模板、可见时点、成交窗口、限价与结转、基线费率、本金
- 风格参照、公司池判定方向、配对滞后、归因容差
- 字段更新日和覆盖、V1 到 V2 的处理、短窗实跑记录

## 开发期结果
为实际父组合和每项对照分别复制下表。增量为候选减比较对象，统一日期和本金，缺失时写原因。

| 股票池 | 配对日期 | 覆盖 | 毛收益 | 毛增量 | 10 / 20 / 30 bp 净增量 | 区间 |
| --- | --- | --- | --- | --- | --- | --- |
| Ashare | | | | | | |
| TOP2000 | | | | | | |
| TOP1000 | | | | | | |
| TOP450 | | | | | | |
| HS300 | | | | | | |
| ZZ500 | | | | | | |

- 分年表现、十分组单调性、V1/V2 Rank IC、换手、候选相关性、参数与交易稳健性、公司池两端、Barra
- 哪些候选超过父版却落后于配对对照？哪些股票池或年份例外？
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

[Research notes](chip-age/README.en.md) · [中文](#因子研究记录) · [Home](../README.md)

Use one record per candidate. Complete the hypothesis and comparison fields before running. Add data checks after the short run and keep later interpretations separate from the original prediction.

<details>
<summary>Example · Round-five holding-period experiment</summary>

1. **Design.** Start from the selected round-four parent. Propose revisions to the extra risk controls or the lookback. Identify what changes, what stays fixed and which rankings should change. Wait for the researcher to select designs before running.
2. **Execution.** Build an all-holdings control for each candidate by dropping only the gain filter. Run the six universes separately. Within each universe, reuse the parent and three style benchmarks. Record configuration and P&L fingerprints.
3. **Output.** Use rows for universes and columns for candidates. Report annualized net spreads against the parent and the matched control in separate tables. Flag disagreements and explain missing entries. Retain all six variants for review.

</details>

### Experiment record

```md
## Question and selection
- Source, publication date, related families and previously used windows
- Prediction, competing explanation and a result that would change my mind
- Formula, units, inputs, missing values, simple control and retention rule
- Ask the agent to improve the score while violating the prediction. What could I remove to expose that shortcut?
- Two-stock checks on gains and losses, chosen designs and approval to run
- Starting design, round number, versions in this round, signal ID, portfolio ID, parent version and actual parent portfolio
- What single condition changes in the matched control? Can everything else stay fixed?

## Before running
- Development and holdout dates, calendar, overlap audit and evaluation snapshot
- Template, availability, execution window, limits, carry, baseline fees and capital
- Styles, correlation policy, paired lag and attribution tolerance
- Input freshness and coverage, V1 to V2 changes and short-run evidence

## Development
Copy the table for the actual parent portfolio and each control. Subtract the comparator from the candidate on matched dates and capital. Explain missing values.

| Universe | Dates | Coverage | Gross return | Gross delta | Net delta at 10 / 20 / 30 bp | Interval |
| --- | --- | --- | --- | --- | --- | --- |
| Ashare | | | | | | |
| TOP2000 | | | | | | |
| TOP1000 | | | | | | |
| TOP450 | | | | | | |
| HS300 | | | | | | |
| ZZ500 | | | | | | |

- Annual results, decile monotonicity, V1/V2 Rank IC, turnover, candidate correlations, parameter and execution robustness, both correlation extremes in the factor library, and Barra exposures
- Which candidates beat the parent but trailed their matched controls? Which universes or years were exceptions?
- Simulation, fill verification, attribution reconciliation and reports
- Failed criteria, missing data, execution errors and inapplicable tests

## Researcher decision
- Which windows, parameters and portfolios did I try? What changed when I excluded the most influential dates?
- Supported predictions and explanations that arose after seeing results
- Directions retained or reason to stop, next change and parent portfolio
- Candidate archive or formal freeze, joint versions, window use and validation
- Delivery hashes and reproduction in the target environment
```
