# AlphaLab

**English** · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md)

AlphaLab is a PySim workflow for equity factor research in China’s A-share market. Researchers define hypotheses, choose controls and decide which variants to retain. AI agents implement factors, check inputs and code, analyze backtests and review data mining risk. Once a researcher freezes a version, a submission agent verifies and uploads it.

[Python scripts](scripts/) · [Daily returns for 7 factors](data/daily-returns.csv) · [Unrealized gains and reversal](#chip-evolution) · [Experiment template](docs/research-card.md#english) · [Project brief PDF](docs/brief-en.pdf)

## Research workflow

<picture>
  <source media="(max-width: 560px)" srcset="docs/figures/workflow-en-mobile.svg">
  <img alt="Two agents check data timing and implementation before PySim runs. The researcher reviews paired comparisons and an independent assessment of data mining risk, then selects a parent or freezes a version for verification and upload." src="docs/figures/workflow-en.svg" width="100%">
</picture>

**Factor design.** The researcher specifies the predicted stock ranking and when the factor should outperform a simple control. Before the run, the researcher fixes the sample dates, data availability cutoff, execution window and retention criteria. The coding agent builds each variant and its configuration from the selected parent.

**Pre-run checks.** Two agents work in parallel. One checks for look-ahead bias by verifying that each input was available when the signal was formed. The other checks the code or expression against the interface, operator rules and experimental design. A short run then checks data coverage, individual stock scores and positions.

**Analysis and review.** PySim backtests each universe using its historical membership. Shared parent portfolios and style benchmarks run once per universe per batch. On the same dates and in the same universe, the analysis agent compares each variant with its parent to measure the effect of the revision and with a matched control to isolate the feature under study.

A separate agent reviews factor complexity and trial history. It compares parameters, thresholds and conditional branches with the parent and identifies windows or combinations repeatedly tested on the same development sample. This flags potential overfitting and data mining risk. **The review uses no out-of-sample results.**

**Decision and release.** The researcher weighs the review alongside rank IC, decile returns, trading costs and style exposure, then selects a parent for the next round, archives the work or freezes a version. Dates used for selection are excluded from independent validation. The submission agent checks the package against the frozen version and uploads only expressions or code that meet the target platform’s requirements.

<a name="chip-evolution"></a>

## Example · Unrealized gains, momentum and reversal

When a stock trades above its estimated cost basis, should we expect a reversal? When the market as a whole is in profit, should we favor momentum? These questions use different information. One asks whether a stock’s recent trend will persist. The other asks which stocks tend to outperform in a given market environment.

<p align="center">
<picture>
  <source media="(max-width: 640px)" srcset="docs/chip-evolution/tree-en-mobile.png">
  <img width="740" src="docs/chip-evolution/tree-en.png" alt="Stock and market hypotheses lead to separate experiments and three factors that combine both perspectives.">
</picture>
</p>

**Stock-level experiments** Restricting VWAPSign to stocks that had risen and showed an unrealized gain produced VWAPUp. A separate branch started with abrupt changes between gains and losses. Measuring how far each stock diverged from its usual level produced VWAPDev.

**Market-level experiments** After comparing monthly, weekly and daily updates, the researchers chose the daily version of ChipSign. Round one added a short-term pullback and three-day smoothing to produce ChipRev3. Round two restarted from ChipSign and reduced the weights of popular stocks with unrealized gains. Round three isolated the effect of that adjustment. Round four combined attention with a rising cost basis to produce ChipAtt.

**Joint experiment** ChipDual began as a separate study. Holding the market classification fixed, the researchers compared three stock characteristics — the size of the unrealized gain, its sign and the share of holdings in profit. They retained the size of the gain.

### Factor performance

| Factor | Annualized return | Sharpe | Fitness |
| :--- | ---: | ---: | ---: |
| VWAPSign | 18.36% | 3.52 | 1.90 |
| VWAPUp | 26.72% | 3.83 | 2.90 |
| VWAPDev | 21.58% | 4.16 | 2.43 |
| ChipSign | 17.36% | 1.75 | 1.50 |
| **ChipRev3** | **20.02%** | **2.39** | **2.12** |
| **ChipDual** | **9.69%** | **1.80** | **1.59** |
| **ChipAtt** | **11.57%** | **2.33** | **1.54** |

[Summary](docs/chip-evolution/metrics.csv) · [Download the interactive report in Chinese](https://github.com/mlhddd/alpha_lab_harness/raw/refs/heads/main/docs/chip-evolution/index.html) · [Daily portfolio returns](docs/chip-evolution/daily-returns.csv) · [Recalculated historical metrics](docs/chip-evolution/historical-metrics.csv)

Open the downloaded HTML file in a browser to switch between three groups, explore cumulative returns and compare pairs of factors.

The summary figures for VWAPSign, VWAPUp and VWAPDev differ from the metrics recalculated from historical returns. The curves and heatmaps use the historical series.

The seven portfolios use 10:00 snapshots of the full A-share universe with zero round-trip costs. Six series start on 4 January 2016 and ChipAtt starts on 6 August 2018. All end on 30 June 2022. Including earlier simulations over separate periods and their controls, the CSV contains 23 distinct series. Returns are decimals. A blank means the date falls outside coverage. A zero records a day with zero return.

### How similar are the returns?

<picture>
  <source media="(max-width: 560px)" srcset="docs/chip-evolution/heatmap-en-mobile.png">
  <img width="100%" src="docs/chip-evolution/heatmap-en.png" alt="Over 946 shared trading days, 15 of 21 pairs have an absolute correlation below 0.30 in daily gross returns.">
</picture>

[Pairwise correlations for all three groups](docs/chip-evolution/correlations.csv)

## Research takeaways

The clearest finding is that **stock-level reversal weakens when the market shows an unrealized gain**. Whether to follow a trend or buy a pullback depends on the forecast horizon, the control and trading costs.

### Reversal weakens, but the evidence for momentum remains uncertain

Across A-shares, the mean daily rank IC between a stock’s unrealized return and its next-day return was −0.0184 when the market showed a loss and +0.0088 when it showed a gain. The difference was 0.0272, with a 95% interval of [0.0130, 0.0414]. The interval for the gain period alone was [−0.0019, 0.0196], which includes zero. Among profitable months, larger market gains did not consistently predict stronger momentum.

**Next test** Separate the sign of the market gain from its size and fix the groups before examining new data.

### How much does the cost basis add?

In a separate set of 10:00 A-share snapshots, both strategies switched direction with the market. After 20 bp of round-trip costs, ChipDual returned 3.97% annualized, trailing a simple price-return control at 5.11% by 1.14 percentage points. This comparison leaves the incremental value of the cost basis unproven.

**Next test** Keep both a fixed reversal strategy and a price-return control that switches direction. Use them to measure the contribution of each change separately.

### Faster updates can cost more than they earn

In the earlier simulations, daily updates lifted gross annualized returns from 11.73% to 12.28% relative to monthly updates. Average daily turnover rose from 6.81% to 21.97%. At 20 bp round trip, net annualized returns fell from 8.20% to 0.84%. All three early joint experiments also lost money after costs. A portfolio can outperform its control and still lose money.

**Next test** Compare net returns and net improvements over controls on the same dates and universe. Check costs against simulated traded value.

### Related ideas can produce very different portfolios

Over 946 shared trading days, daily returns for VWAPSign and ChipDual had a correlation of −0.003. For VWAPSign and VWAPDev it was 0.892. Low return correlation alone cannot establish that two economic mechanisms are independent.

**Next test** Examine common holdings and style exposures in highly correlated pairs before testing for new information.

These findings use overlapping development samples and have yet to undergo independent validation. The snapshots do not verify price-limit restrictions, partial fills or carryover of unfilled orders. Interpret snapshots and the earlier simulations separately.

[Research notes in Chinese](docs/chip-evolution/research-note.md) · [Machine-readable notes](docs/chip-evolution/research-note.json) · [Related example · Holding periods](docs/chip-age/README.en.md)
