# AlphaLab

AlphaLab is a PySim workflow for equity factor research in China’s A-share market. Researchers define hypotheses, choose controls and decide which variants to retain. AI agents implement factors, check inputs and code, analyze backtests and review data mining risk. Once a researcher freezes a version, a submission agent verifies and uploads it.

[中文](README.md) · [Experiment template](docs/research-card.md#english) · [Holding-period study](docs/chip-age/README.en.md) · [Project brief PDF](docs/brief-en.pdf)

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
