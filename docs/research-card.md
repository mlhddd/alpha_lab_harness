# 因子研究记录

[筹码研究记录](chip-age/README.md) · [English](#english) · [首页](../README.md)

## 我怎样把一轮研究交给 AI

我把浮盈筹码持有期第五轮的研究思路整理成三条示例指令，使用时分阶段发给 AI。

**① 先设计，等我选方向**

> 沿用我在第四轮选定的父版。分别考虑调整风险控制和改变回看期。用两只假想股票演示各方案怎样排序，什么情况下顺序会反过来？先列出预测和反例，等我确认方案并明确开跑。

**② 批量跑，给每个版本配一个对照**

> 按确认的六个方案开跑。每版再复制一份，只去掉「仅统计浮盈筹码」这个条件，改用全部筹码。六个股票池分别跑，统一日期、成交规则和费用。父版和三个风格参照在每池各跑一次，核对配置和流水指纹后供六份报告共用。每个候选和配对对照单独跑。

**③ 把例外交给我判断**

> 按股票池分行、候选分列，给我两张六行六列的表。用候选的年化净收益分别减父版和配对对照。标出两项结论相反的格子、例外和缺失原因。保留全部结果，由我决定继续哪条线或停止，禁止按最高分自动晋级。

这一步抓到了一个例外。按往返 20 bp 的开发期模拟结果，六版在全 A 股都超过父版，却都落后于各自的全部筹码对照。**中证 500 里，六版都超过了各自的对照，但扣费后仍然亏损。** 我会把这个差异记作待查问题。六个股票池共享部分股票和日期，不能当成六次独立验证。

## 可复制的记录模板

每个候选留一份。开跑前填好计划，短窗核对后补上实跑记录。保留最初的预测，把看完结果后想到的解释写在最后一节。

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

[Research notes](chip-age/README.en.md) · [中文](#因子研究记录) · [Home](../README.en.md)

### How I direct the AI through one round

Here are three prompts adapted from round five of my study of holding periods for shares with unrealized gains. I send each prompt separately.

**① Design the test and wait for my decision**

> Start from the parent I selected in round four. Explore changes to risk controls and lookback periods separately. Use two hypothetical stocks to show how each proposal ranks them and when their order might reverse. State the prediction and what would contradict it. Wait for me to select the designs and authorize the run.

**② Run the batch with a matched control for each candidate**

> Run the six designs I approved. Make a copy of each and change just one thing. Include all shares in the holding-period estimate, regardless of unrealized gains. Use the same dates, execution rules and fees in each of six universes. Run the parent and three style benchmarks once per universe. Verify configuration and P&L fingerprints and reuse the outputs in all six reports. Run each candidate and matched control separately.

**③ Show me the exceptions**

> Give me two six-by-six tables with universes in rows and candidates in columns. Show annualized net returns relative to the parent in the first and relative to the matched controls in the second. Flag conflicting signs, exceptions and missing data. Keep every result. Never advance the top scorer automatically. I’ll choose which branches to pursue or whether to stop.

One exception stood out. In the development simulation at 20 bp round trip, all six candidates beat the parent in the full A-share universe, yet all six trailed their matched controls. **In the CSI 500, all six beat their controls but still lost money after costs.** I’d log that difference for follow-up. The universes share stocks and dates, so these comparisons do not constitute six independent tests.

### Reusable research record

Copy once per candidate. Fill in the plan before running, then add evidence from the short test. Preserve the original predictions and put later explanations in the final section.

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
