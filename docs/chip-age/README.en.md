[AlphaLab home](../../README.en.md) · [中文](README.md) · [Project brief PDF](../brief-en.pdf) · [Research prompts](../research-card.md#english) · [Paired data](comparisons.csv)

# Does a gain filter justify the extra trading costs?

I asked the agent to compare three ways to describe who might still hold a stock. One measured how tightly purchase prices clustered. Another estimated how long shares showing an unrealized gain had been held. The third tracked how quickly older positions showing losses turned over. The **age of shares held at a gain** produced the most promising rankings in the initial screen, yet it lagged the age of all shares after costs in every universe. That tension made it worth investigating.

Holding period is an estimate. I use historical trades to approximate entry prices and reduce the remaining weight of each cohort as subsequent trading replaces older shares. The signal averages age using those weights. The filtered version keeps only cohorts whose estimated cost falls below the observation-day close. Its twin keeps all cohorts and uses the same processing.

## How the evidence shaped each round

The original screen precedes these five rounds. The all-holdings signal was a separate starting point with one round of its own. The comparisons below use matched settings within each round. The initial screen used different trading rules, so its returns cannot be chained to later results.

| Round | My question for the agent | What shaped the next decision | Reports |
| :--- | :--- | :--- | ---: |
| 01 | Did longer smoothing improve prediction or reduce trading? | For one variant, gross annualized return rose 0.65 percentage points while net return at 20 bp rose 4.28 points. I kept both smoothing and the difference between the two age estimates in play. | 7 |
| 02 | Would ranking before smoothing help? Could styles explain the age gap? | Ranking raised net return from 6.56% to 6.70%. Style adjustment brought the age gap above zero before costs only. I promoted a neutralized control to a parent for the next round. | 4 |
| 03 | Could changing the order of smoothing and neutralization reduce overlap with existing signals? | The lowest correlation and the highest net return belonged to different candidates. Adjusting for style before smoothing produced a positive net return. I took a shorter lookback on that branch forward. | 8 |
| 04 | What survives additional controls for turnover and short-term returns? | I split the changes. Longer smoothing raised annualized net return at 20 bp from 2.98% to 3.82%. Adding both controls brought it to −0.82%. Only this version met both overlap criteria, so I chose it as the next parent. | 6 |
| 05 | Could lighter controls or shorter windows improve the middle deciles and net performance? | In the full A-share universe, all six beat the parent, four improved decile separation and none beat its matched twin. Selection is open. | 6 |

**All 31 reports were generated in one day.** The total includes controls, supplemental reports and the second branch in round one. Two parameter variants from round three received full reports in round four and became parents in their respective branches. Reruns and report completion add no research rounds.

## From one brief to six comparable reports

I fix the parent, the permitted changes and the comparisons. The agent writes configurations, checks data availability, runs a short test and schedules confirmed jobs in parallel. PySim calculates signals and portfolios. The agent prepares each report with annual results, deciles, style exposures, turnover and costs.

- **Six variants.** R1 weakens the final risk adjustment. R2 controls only for turnover at that step, R3 only for short-term returns. W1 through W3 keep both controls and use progressively longer lookbacks, all shorter than the parent.
- **Six matched controls.** Each twin drops just the gain filter, keeping dates, universe, smoothing and risk adjustments fixed.
- **One shared benchmark set.** The parent, reversal, size and value each ran in six universes. The log contains 24 runs. Each of the six reports references those same outputs, with matching configuration and P&L fingerprints. Rerunning them for each report would have taken 144 benchmark runs. Sharing saved 120 runs on this part of the workload.

[Copy the three prompts and the research worksheet →](../research-card.md#english)

## How costs change the answer

![At 20 bp round trip, annualized percentage-point spreads against the parent on the left and the all-holdings twin on the right.](../figures/pairs-en.png)

Each row represents a universe and each column a variant. The left panel measures progress against the previous version. The right panel isolates the contribution of the gain filter.

| Round trip | Beat parent | Beat all-holdings twin | Positive return |
| ---: | ---: | ---: | ---: |
| 0 bp | 34 / 36 | 32 / 36 | 36 / 36 |
| 10 bp | 34 / 36 | 23 / 36 | 30 / 36 |
| **20 bp** | **32 / 36** | **6 / 36** | **11 / 36** |
| 30 bp | 31 / 36 | 0 / 36 | 0 / 36 |

**Take R3 across all A-shares.** Its gross annualized return exceeded its twin’s by 1.81 percentage points, but its daily turnover was more than three times as high. At 20 bp round trip, the additional annualized cost of about 6.17 points wiped out the advantage.

| All A-shares | Daily turnover | Gross | Net at 10 bp | Net at 20 bp | Net at 30 bp |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Parent | 18.33% | 8.35% | 3.76% | −0.82% | −5.40% |
| R3, gains only | 18.01% | 11.01% | 6.50% | 2.00% | −2.50% |
| R3, all holdings | 5.66% | 9.20% | 7.78% | 6.37% | 4.95% |

**The CSI 500 deserves a closer look.** At 20 bp, the six variants beat their controls by 0.38 to 1.64 points. Each still lost money, and every paired 95% interval included zero. I would next break down the gross return and turnover spreads by year to see whether a few periods explain the exception. That test remains open.

## Recalculate the tables

From the repository root, run this command with Node.js. No packages are needed. It prints both matrices, the counts by universe and the four cost scenarios. Alternatively, filter the [CSV](comparisons.csv) by cost and universe and subtract the parent or the twin from each candidate.

```sh
node docs/chip-age/compare.mjs
```

The [script](compare.mjs) reads 6 variants × 6 universes × 4 fee levels. Return columns are percentages. The final two columns give the paired interval bounds against the all-holdings twin in percentage points. The script summarizes the supplied intervals. The underlying daily records are private.

### Evidence limits

- The development window covers 1,703 trading days from January 4, 2016 to December 30, 2022. The simulation uses prior-day closing information and next-day 10 a.m. VWAP snapshots. Limit restrictions, partial fills and outstanding orders remain unverified.
- Daily cost is simulated buy plus sell value times half the round-trip fee. Returns use fixed one-sided capital and arithmetic annualization over 250 days. Figures are rounded for display and spreads use higher precision.
- Intervals use paired daily differences and Newey–West standard errors with four lags. These control intervals have no multiple-testing adjustment. The 36 cells share dates and some stocks, so they cannot count as independent trials.
- All five rounds used the same development history. One lookback had already been examined in the previous round. No independent holdout was opened.
