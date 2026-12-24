# Holding periods for shares with unrealized gains

[AlphaLab](../../README.en.md) · [中文](README.md) · [Experiment template](../research-card.md#english) · [Data](comparisons.csv) · [Calculation script](compare.mjs)

## Signal definition

The initial screen compared cost concentration, the average age of shares held at a gain and the rate at which older positions showing losses turned over. The second signal had the highest daily rank ICIR of the three. After costs it trailed the average age of all shares in each of six universes. Subsequent tests kept both age definitions to distinguish the effect of processing from the effect of the gain filter.

Each trading day forms a cohort with an estimated cost equal to its adjusted volume-weighted average price. Its initial weight is the day's turnover rate. Each subsequent day reduces that weight by the fraction of shares traded. The resulting age estimates do not identify individual accounts.

- **Gains only.** Average cohort ages using their remaining weights, restricting both numerator and denominator to cohorts whose estimated costs are strictly below the current close. The signal is missing if no eligible weight remains.
- **All holdings.** Include all valid cohorts. Each matched control keeps the candidate's lookback, smoothing and neutralization settings.

## Revision history

These five rounds follow the gains-only signal. The initial screen had different trading settings. Each comparison below uses portfolios rerun on matched terms within the round. Figures are annualized over the full A-share development sample, with a 20 bp round trip for net returns.

| Round | Change | Evidence and selection |
| :--- | :--- | :--- |
| 1 | Extend smoothing and test the age gap between the two populations. | One smoothing variant gained 0.65 percentage points gross and 4.28 points net. Both the smoothing and age-gap branches continued. |
| 2 | Rank before smoothing, adjust the age gap for styles and test age quantiles. | Ranking raised net return from 6.56% to 6.70%. Style adjustment turned the age gap positive before costs only. A neutralized control became an additional parent. |
| 3 | Vary the order of smoothing and neutralization, the risk controls and the age statistic. | Among seven candidates, neutralization before smoothing brought net return above zero. A shorter lookback on this branch advanced to round four. |
| 4 | Extend smoothing, then control for turnover and short-term returns. | Longer smoothing raised net return from 2.98% to 3.82%. Adding both controls lowered it to −0.82%. This version met the overlap criteria and became the common parent. |
| 5 | Vary the additional risk controls or shorten the lookback. | All six variants beat the parent net of costs. Four improved decile separation. None beat its own all-holdings control. Selection remains open. |

The five batches generated 7, 4, 8, 6 and 6 reports on the same day. The 31 reports include controls, supplemental reports and the separate all-holdings branch, which had one round of its own. Reruns and supplemental reports carry the same round number.

## Round-five design

The researcher fixed the common parent and the steps open to revision. The agent implemented six variants and six matched controls, checked short-window outputs and scheduled the runs by universe. Processing followed this order.

**Average age → Style neutralization → Industry neutralization → Smoothing → Additional controls → Market neutralization**

| Version | Additional adjustment after smoothing | Lookback |
| :--- | :--- | :--- |
| Parent | Turnover and short-term returns | Baseline |
| R1 | Equal blend of signals before and after the adjustment | Unchanged |
| R2 | Turnover only | Unchanged |
| R3 | Short-term returns only | Unchanged |
| W1, W2, W3 | Both parent controls | Increasing, all shorter than baseline |

R3 and its parent share the same raw signal. Only the additional adjustment changes. R3 and its all-holdings control use different age definitions followed by identical processing. The two comparisons isolate different decisions.

**Shared benchmarks.** The parent, reversal, size and value each ran in six universes. The resulting 24 runs supplied 144 references across six reports. Configuration and P&L fingerprints matched across reports, confirming reuse of identical outputs. This avoided 120 repeat benchmark runs relative to separate execution for each report. Each matched control ran separately.

## Results by universe and cost assumption

![At 20 bp round trip, annualized percentage-point spreads against the parent on the left and the matched control on the right.](../figures/pairs-en.png)

Columns are variants and rows are universes. The left panel subtracts the parent and the right subtracts the matched control. The counts below use strictly positive differences. The 36 pairs share dates and some stocks.

| Round trip | Beat parent | Beat matched control | Positive return |
| ---: | ---: | ---: | ---: |
| 0 bp | 34 / 36 | 32 / 36 | 36 / 36 |
| 10 bp | 34 / 36 | 23 / 36 | 30 / 36 |
| **20 bp** | **32 / 36** | **6 / 36** | **11 / 36** |
| 30 bp | 31 / 36 | 0 / 36 | 0 / 36 |

### All A-shares · R3

| All A-shares | Daily turnover | Gross | Net at 10 bp | Net at 20 bp | Net at 30 bp |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Parent | 18.33% | 8.35% | 3.76% | −0.82% | −5.40% |
| R3, gains only | 18.01% | 11.01% | 6.50% | 2.00% | −2.50% |
| R3, all holdings | 5.66% | 9.20% | 7.78% | 6.37% | 4.95% |

R3 gained 2.82 percentage points in annualized net return over the parent, while its highest positive correlation with existing factors rose above the study’s preset limit. Relative to its all-holdings control, R3 led by 1.81 points before costs, trailed by 1.28 points at 10 bp round trip and trailed by 4.37 points at 20 bp.

### CSI 500

At 20 bp round trip, all six wins against matched controls came from the CSI 500. Net spreads ranged from 0.38 to 1.64 percentage points. Every candidate still lost money and all six paired 95% intervals included zero. The data do not establish a universe-specific effect.

## Recalculate the results

Run from the repository root. The first command prints the four cost scenarios for R3 across all A-shares. The second prints the matrices and counts across all universes.

```sh
node docs/chip-age/compare.mjs Ashare R3
node docs/chip-age/compare.mjs
```

The [CSV](comparisons.csv) contains 6 variants × 6 universes × 4 cost scenarios. Returns are percentages. The last two columns give the paired interval bounds against the all-holdings control in percentage points. The [script](compare.mjs) summarizes precomputed intervals. Daily records are private.

## Sample and limitations

- The development window covers 1,703 trading days from January 4, 2016 to December 30, 2022. The simulation uses prior-day closing information and next-day 10 a.m. VWAP snapshots. Limit restrictions, partial fills and outstanding orders remain unverified.
- Daily cost is simulated buy plus sell value times half the round-trip fee. Returns use fixed one-sided capital and arithmetic annualization over 250 days. Figures are rounded for display and spreads use higher precision.
- Intervals use paired daily differences and Newey–West standard errors with four lags. These control intervals have no multiple-testing adjustment. The 36 cells share dates and some stocks, so they cannot count as independent trials.
- All five rounds used the same development history. One lookback had already been examined in the previous round. No independent holdout was opened.
