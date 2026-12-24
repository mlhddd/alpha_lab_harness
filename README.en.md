# AlphaLab

AlphaLab is a PySim workflow for researching equity factors in China’s A-share market. Researchers define the hypothesis, choose controls and select branches for further testing. An AI agent implements the signals, schedules parallel PySim runs and pairs the results. Each revision records its parent, comparisons and selection rationale.

[中文](README.md) · [Experiment template](docs/research-card.md#english) · [Holding-period study](docs/chip-age/README.en.md) · [Project brief PDF](docs/brief-en.pdf)

## Research workflow

<picture>
  <source media="(max-width: 560px)" srcset="docs/figures/workflow-en-mobile.svg">
  <img alt="The researcher designs the study. The agent implements factors, runs PySim by universe and compares results. The researcher reviews the evidence and selects a parent or archives the results." src="docs/figures/workflow-en.svg" width="100%">
</picture>

**Study design.** State the predicted ranking of stocks and the conditions under which the signal should outperform a simple control. Set the sample dates, data availability cutoff, execution window and retention criteria before running the experiment.

**Implementation and backtesting.** The agent derives variants from the selected version and checks data coverage, individual scores and positions on a short window. PySim runs each universe using its historical membership. Shared parent portfolios and style benchmarks run once per universe within a batch.

**Review.** Compare each variant with its parent to measure the effect of the revision, then with a matched control to isolate the feature under study. Both comparisons use the same dates and universe. Researchers review rank IC, decile returns, trading costs and style exposure before selecting branches. Dates used for selection are excluded from independent validation.

## Example · Holding periods for shares with unrealized gains

Historical trading prices approximate each cohort’s cost basis. Subsequent turnover reduces its estimated remaining weight. The signal measures the weighted average age of cohorts with estimated costs below the previous trading day’s close. The hypothesis is that restricting this estimate to shares held at a gain improves stock selection relative to using all shares.

### From round four to round five

Round four isolated two changes. Longer smoothing raised annualized net return across all A-shares from 2.98% to 3.82%. Controlling for both turnover and short-term returns after smoothing then reduced it to −0.82%. This version met the study’s overlap criteria against existing factors. The researcher selected it as the parent for round five to test the controls separately.

Variant `R3` retained the age calculation, style and industry neutralization, smoothing and final market neutralization. Only the additional adjustment after smoothing changed, as shown in pseudocode.

```diff
- residualize(smoothed_age, [turnover, short_term_return])
+ residualize(smoothed_age, [short_term_return])
```

The agent also generated a matched control. It applied the same processing to the weighted average age of all shares, dropping only the gain filter. Each of the six variants had its own control. The parent and three style benchmarks ran once per universe, so all six reports shared 24 benchmark results.

### Paired results

All A-shares, January 2016 to December 2022. Net returns assume 20 bp round trip.

| Portfolio | Annual gross | Daily turnover | Annual net |
| :--- | ---: | ---: | ---: |
| Round-four parent | 8.35% | 18.33% | −0.82% |
| R3 · Gains only | 11.01% | 18.01% | 2.00% |
| R3 · All holdings | 9.20% | 5.66% | 6.37% |

- **Risk adjustment.** R3 gained 2.82 percentage points in annualized net return over its parent. Its highest positive correlation with existing factors also rose above the study’s preset limit.
- **Gain filter.** R3 led its all-holdings control by 1.81 points before costs. Average daily turnover rose from 5.66% to 18.01%, leaving R3 4.37 points behind after costs.

[Five rounds of decisions, six universes and cost sensitivity](docs/chip-age/README.en.md)

## Recalculate the results

Run from the repository root with Node.js. No third-party dependencies are required.

```sh
node docs/chip-age/compare.mjs Ashare R3
```

Omit the arguments to summarize all six variants, six universes and four cost assumptions. The [script](docs/chip-age/compare.mjs) reads [public aggregates](docs/chip-age/comparisons.csv). It runs without the internal PySim environment or stock-level data.

This development study used next-day 10 a.m. VWAP snapshots. Price-limit restrictions, partial fills and outstanding orders remain unverified. No independent holdout was used.
