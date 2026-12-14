[Home](../../README.en.md)　/　[中文](README.md)　/　[Project brief PDF](../brief-en.pdf)　/　[Aggregate CSV](summary.csv)

# When should a reversal portfolio switch to momentum?

**TOP2000 · January 2016 to June 2022 · 1,578 trading days · Development study**

Suppose the estimated cost basis of a stock is 10 yuan and the stock now trades at 12. Investors are sitting on an estimated gain of 20%. A reversal rule pushes the stock down the list. Should it still do that when investors are making money across the market?

[A study by Kaiyuan Securities](https://finance.sina.com.cn/roll/2025-04-18/doc-inetqqsq4776690.shtml) suggested using the market’s unrealized gain or loss to choose between momentum and reversal. We held the stock-level cost estimate fixed and compared two ranking rules.

> Annualized gross return was **0.22%** for fixed reversal and **14.47%** for the switch. After 20 bp round trip, the figures were **−3.46%** and **10.13%**. These are simulated results from dates overlapping the original research.

## Research history

| Step | Question | What happened |
| --- | --- | --- |
| Check cost basis | Can trades tell us what current holders paid? | Matched the stock example and documented a discrepancy at market level. |
| Paired test | When should stock rankings reverse? | Ran both rules together and separated the results by prior market state. |
| Sensitivity | Does the difference survive changes to universe, lookback and timing? | Kept the original switch for delivery even though a variant earned more. |
| Package v1 | Can a clean environment reproduce the run? | Compared stock scores, weights, P&L and fills from a cold start. |
| Package v2 | Does a C++ implementation preserve the results? | Checked individual stocks and restarted from a checkpoint. Recorded rounding differences. |

The two ranking rules belong to one screening batch. **Package v1 and v2 are engineering revisions of the same switch rule.** The current workflow also uses V1 and V2 to label raw and processed signals. Those labels describe a different comparison.

## 01　Reconstruct the cost basis

Trade records cannot tell us when the shares sold today were bought. We approximate the share of older purchases still held by allowing it to decline with turnover. We estimate the corresponding cost basis and measure how far the current price is above or below it. If turnover is missing, we check whether volume and float can recover it. A stock with unresolved inputs receives no score.

Our calculation matched the source study’s stock-level gain and percentile in its worked example. The aggregate market estimate differed by **0.74 percentage points** at the same observation. Both put the market in profit. The source did not give enough detail to match the weighting scheme, which could affect the classification of other months.

## 02　Change only the direction

| Prior market state | Fixed reversal | Switch | Evaluable months |
| --- | --- | --- | ---: |
| Unrealized loss | Low gains first | Low gains first | 43 |
| Unrealized gain | Low gains first | High gains first | 34 |

The market state comes from all A-shares. We construct the industry-neutral portfolios within TOP2000. Both rules share the same data availability, membership and trading constraints. Of 78 monthly signals, the last lacked a full forward return, leaving 77 comparable months.

![Across the 34 months following an estimated market gain, mean Rank IC went from −4.92% to +4.92%. In the other 43, both rules had a mean Rank IC of +7.99%.](../figures/regime-en.png)

Each month we take the rank correlation between scores and subsequent returns on stocks eligible for both rules. The monthly mean across the full period rose from **2.29%** to **6.64%**.

The number to investigate is **−4.92%**. Fixed reversal tended to rank stocks in the wrong order in months identified by a prior market gain. Reversing the ranks automatically changes the sign of the correlation. The two signs count as one observation about the relationship. A new sample has to show whether the market state can identify weak reversal months in advance.

## 03　Change the period, universe and costs

![Annualized gross returns. In 2020 the figures were −23.14% and 9.73%. Fixed reversal led in 2018. Both rules tied in the first half of 2022.](../figures/annual-en.png)

The gap was large in 2020. Fixed reversal came out slightly ahead in 2018, at 5.18% versus 4.50%. The first half of 2022 had no switch to momentum. Both rules earned an annualized 32.23% over that partial year.

### Rebuild each portfolio

Each universe used its own membership and the same development dates. These are annualized gross returns at zero fees. TOP2000 was the original primary universe. New studies default to all A-shares.

| Universe | Fixed reversal | Switch |
| :--- | ---: | ---: |
| **TOP2000** | **0.22%** | **14.47%** |
| All A-shares | 0.55% | 11.73% |
| TOP1000 | −0.18% | 18.01% |
| TOP450 | −3.99% | 17.88% |
| CSI 300 | −8.36% | 11.18% |
| CSI 500 | −8.10% | 8.91% |

The switch led across all six universes. Their stocks and dates overlap, so this is a sensitivity test with shared observations.

### Vary the lookback and execution timing

A shorter and a longer cost window produced gross annualized returns of 15.49% and 14.91% for the switch in TOP2000. Two execution delays produced 14.09% and 14.68%. Each research branch completed 25 runs, including deciles, styles and a trading-constraint comparison. The delivered rule retained the 14.47% baseline.

### Deduct trading costs

| TOP2000 · annualized return | Fixed reversal | Switch |
| :--- | ---: | ---: |
| 0 bp round trip | 0.22% | 14.47% |
| 10 bp | −1.62% | 12.30% |
| 20 bp | −3.46% | 10.13% |
| 30 bp | −5.30% | 7.96% |

Average daily turnover rose from 7.17% to 8.44%. Fees use each day’s simulated purchases plus sales times half the round-trip rate. Returns use fixed capital for one side of the book and arithmetic annualization over 250 sessions. At zero fees, Sharpe rose from 0.02 to 1.38 and maximum drawdown fell from 45.66% to 16.33%.

<details>
<summary><strong>What remains uncertain about execution and attribution?</strong></summary>

The simulation checks historical price limits, available volume and quotes in each interval and carries unfilled positions forward. Of the switch portfolio’s measurable target trade value, 72.56% filled, 1.28% hit price limits and 26.16% lacked usable quotes, limits or volume. Positions missing a reference price were tracked separately.

Barra diagnostics used target weights. The attributed amounts did not fully reconcile with the actual simulated book. We use the analysis to describe exposures only. Fee scenarios do not capture all market impact or stock borrow costs.

</details>

## 04　Why package the same signal twice?

**v1 tested portability.** The research implementation called a C++ calculation kernel from Python modules. We ran the package in isolation from the original inputs. Scores, industry-neutral weights and missing values matched. P&L and fill records were byte-identical, including after a checkpoint restart.

**v2 tested implementation parity.** Data preparation, scoring and simulated fills moved into C++ under the same research settings. Matching annualized returns alone could hide misaligned stocks or a dropped position, so we checked each output separately.

| Compared with the research run | Result |
| --- | --- |
| 3,034,493 valid stock scores | No differences in values or missing positions |
| 3,029,279 valid weights | No differences in values or missing positions |
| Returns and long/short position counts | Matched on all 1,578 days |
| Daily P&L and traded amounts | Maximum differences of about CNY 0.000001 and CNY 0.0001, at output precision |
| v2 checkpoint restart | P&L and fills byte-identical to the v2 cold start |

This was an earlier workflow. Current projects use the same native implementation from the first development run through delivery and package the verified files directly.

## 05　Why the study stops at development

The proposed holdout overlaps dates that shaped the original study. Even a local implementation that never ran on those dates inherits information through the idea. **We verified reproduction. Independent validation still requires a fresh window.**

Before the next test, freeze the rules and register every version sharing that window. First check the sign of fixed reversal in profitable market states. Then compare net returns. If the first relationship disappears, a higher total return alone cannot establish the original explanation.

---

[View 23 aggregate rows](summary.csv) · [System overview](../../README.en.md) · [Plan a study](../research-card.md#english)

The development comparison, monthly checks and package verification records supply these figures. The CSV columns `reversal` and `switch` reference the two ranking rules. Percentage values use percentage points. Sharpe is a ratio. Exact settings, daily records, internal code and delivery archives remain private.
