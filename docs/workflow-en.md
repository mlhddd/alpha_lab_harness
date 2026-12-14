# Research notes on Chinese A-shares

[Home](../README.en.md) · [中文](workflow-zh.md) · [Print edition](factor-research-workflow-en.pdf) · [Worksheet](research-card.md#english)

This methods note uses hypothetical examples. For the historical development results, see the [cost basis study](case/README.en.md).

## From a question to a holdout test

When I read a reversal study, I note its publication date and turn to the return table. Which stocks were eligible? When were orders placed? What fees did the authors charge? I record any differences from the test I have in mind.

![The researcher selects designs and iterates in development. Only frozen versions with an eligible window enter validation.](process-en.png)

### Where does the researcher decide?

A market observation can also be the starting point. A model can find papers or propose formulas that predict different rankings. I want to see where the rankings disagree before choosing the designs and starting an experiment.

After reviewing every result I can retain several directions or stop all of them. Each branch keeps its own parent portfolio. If I choose validation, I list all versions that will share the window before opening it.

### Which tools do the work?

| Stage | Skill | Output |
| :--- | :--- | :--- |
| Literature | factor-report-archive | Dated primary sources |
| Hypotheses | factor-report-ideas | Contrasting predictions |
| Research | pysim-alpha | Runs, diagnostics and decisions |
| Delivery | pysim-package-factor | Reproduced version packages |

> The next four sections follow a hypothetical five-day reversal study. You can check the arithmetic without installing PySim.

---

## Which stock should rank higher?

Two stocks fell 6% over five days. A traded 20% below its usual volume and B traded 60% above. If heavy selling temporarily pushed the price down, I would rank B higher. What if both stocks had gained 6%?

### Write down the units first

Let r be the five-day return in percentage points, using adjusted closes through yesterday. A 6% drop gives r = −6. Relative volume q divides mean daily volume over those five days by the mean over the preceding twenty sessions. Use stocks with complete windows and a positive denominator across all three versions.

| Score | Rule | Both down 6%, A / B | Both up 6%, A / B |
| :--- | :--- | :--- | :--- |
| Plain reversal | −r | +6 / +6 | −6 / −6 |
| Both sides | −r × q | +4.8 / +9.6 | −4.8 / −9.6 |
| Declines only | −r × q if r < 0, else −r | +4.8 / +9.6 | −6 / −6 |

### Which comparison answers the question?

Compare the last row with plain reversal to isolate the change in scores among losers. Compare the last two rows to isolate the change among winners. Ranking the whole universe can move other stocks’ portfolio weights too, so I also inspect rankings within each group.

If only the two-sided version wins, I want to know how much came from the stocks that rose. Portfolio returns alone cannot tell me whether the sell-off hypothesis held up.

> The table contains hypothetical scores. Before implementation the researcher chooses the candidates, holding period, falsifiable predictions and retention rules, then explicitly starts the test.

---

## Build six portfolios from scratch

Suppose B ranks in the top 10% of all A-shares and 150th in the CSI 500. A top-quintile portfolio built on all shares would keep B after filtering for index members. A portfolio built inside the index would exclude it.

### What was visible before the order?

Record related studies, all dates used for selection and the development and holdout periods. Check the calendar. Choose a PySim example by signal time and edit the XML expression or its C++ callback. Verify coverage, update dates and offsets. Check the time axis when replacing 49 observations per day with 241.

Start with a short development run, normally the first five sessions. Check the active XML, launch script, source, loaded libraries, scores and positions. Save raw scores as V1 and processed scores as V2. Document ranking, neutralization or smoothing. A change in the prediction gets its own candidate.

| Run in every universe | Compare with | Question |
| :--- | :--- | :--- |
| Candidate | Plain reversal | What does volume add? |
| Registered styles | Size, value, reversal | Is a familiar style driving it? |
| Parent on each iteration | Previously selected portfolio | What did the edit add? |

### Start with the primary universe

Ashare is the default. Recompute scores, ranks and fills using daily membership in TOP2000, TOP1000, TOP450, HS300 and ZZ500 as well. Match dates and capital within each universe. One candidate, one control and three styles make 30 runs across six universes. Adding a parent makes 36, before robustness tests.

> The first round uses development dates only. Leave costs and net differences blank where fills are missing. Separate positions carried over after blocked trades from new targets outside the universe.

---

## Did the extra trading pay?

Give each portfolio CNY 10 million. The volume rule earns an extra CNY 1,000 gross in one day and trades an extra CNY 1.5 million. At 20 basis points round trip, that extra trading costs CNY 1,500.

| Illustrative day, CNY | Weighted | Plain | Difference |
| :--- | ---: | ---: | ---: |
| Gross P&L | 8,000 | 7,000 | +1,000 |
| Purchases plus sales | 2,000,000 | 500,000 | +1,500,000 |
| Fees | 2,000 | 500 | +1,500 |
| Net P&L | 6,000 | 6,500 | −500 |

### Which orders filled?

The default baseline charges zero fees and keeps trading constraints. Apply the historical price limits for each security during the execution window. Block buys at the upper limit and sales at the lower limit. Check suspensions, capacity and partial fills. Carry unsold positions forward. A separate sensitivity run can lift the directional limits while retaining the other checks.

One D1 example sets orders at the 10:00 reference price and simulates six five-minute intervals through 10:30. It requires a signal available before 10:00. Skip intervals without reliable prices or limits. The simulation does not separately model queue position, market impact or borrow fees.

### Match dates and capital

Fees equal total filled value on both sides times round-trip basis points divided by 20,000. At 10, 20 and 30 bp the example adds CNY +250, −500 and −1,250 net. Deduct fees from daily cash P&L, divide by the same fixed capital and subtract paired returns. Annualize the mean difference over the full trading calendar by multiplying by 250.

> Report simulation status, fill verification and attribution reconciliation separately. Even when totals agree, the timing, direction and price of the fills still need checking.

---

## Can I still use that holdout?

I used the second half of 2022 to choose five days over three or ten. Later I proposed July 2022 through June 2023 for validation. The first six months had already shaped the choice, disqualifying the full window as independent evidence.

### Read every candidate report

Compare yearly performance, eligible names, daily rank correlations and paired gross and net differences. The approximate 95% Newey-West interval uses a prespecified lag and carries no multiple-testing adjustment. Check parameter shifts of ±20%, deciles, delays, truncation and trading constraints.

Compare annualized ZZ500 returns with the test universe over matching dates. Use the difference if the denominator is nonpositive. Flag unmatched dates. Report both extremes of correlation with the internal factor library and apply the prespecified positive or absolute rule. Reconcile Barra attribution against actual holdings, checking cumulative and worst daily gaps. Label target-weight estimates.

| Observation | Record | What follows |
| :--- | :--- | :--- |
| Prediction unsupported | Which criterion failed | Researcher stops or revises |
| Missing data or failed run | Data and execution separately | Repair before judging |
| Used or uncertain dates | Development candidate only | Wait for a verified sample |

### Freeze the selected versions

Record all chosen directions or the reason to stop in selection.json. Each iteration starts from its actual parent portfolio. Recheck related families, parent history and window use, including endpoints. The audit only sees registered history. Preserve publication dates and the origin of the idea too.

> Freeze the files and evaluation rules for each version. Register all versions sharing a holdout together and change only the dates. Once opened, that window is closed to later additions from the family. Verify the delivered files by hash and reproduce the run in the target environment.

---

## When the score becomes the goal

In a hypothetical example from QuantAILab, an agent gives unusually high weight to returns in the three days before a nearby futures contract’s last trading day. After many tries, Sharpe rises from 1.2 to 1.8 and maximum drawdown falls from 15% to 9%. Why those three days?

The author calls this “verifier capture.” A backtest can be accurate even when the scoring rule rewards a shortcut. The following checks are my proposals. The article reports no results for them.

### Ask the agent to challenge its discovery

First remove the extra weight on those days. Then shift the three-day window three sessions earlier. Hold everything else fixed. Break out the differences by expiry month and check whether the orders could have filled.

A gain confined to the original days could reflect a real expiry effect. I would narrow the claim and write down what it predicts for the next contracts. The dates that suggested the rule already count as development data.

### Where would I stop in the reversal study?

| Risk | Check | Decision |
| :--- | :--- | :--- |
| A different bet lifts the score | Specify plain, declines-only and two-sided reversal in advance. | If only the two-sided rule wins, inspect winners before crediting a rebound. |
| Only the winner survives | Keep every candidate, failed run and actual parent portfolio. | Compare net returns on matched dates in each universe. With no net gain I would keep the parent. |
| Selection dates leak into validation | Audit related studies, parents and dates. Freeze each version. | If dates overlap or remain unverified, archive the candidate and wait. |

> Six universes share stocks and dates. They do not provide six independent tests. Logging trials cannot correct for multiple testing by itself. I can trace each decision, but the prediction still needs fresh evidence.

Source　真剑圣, QuantAILab, 9 Dec 2026 · [Looping factor research and the limits of agent iteration (in Chinese)](https://mp.weixin.qq.com/s/-pWLc4EmKdfNClijr1yNhw?scene=1)
