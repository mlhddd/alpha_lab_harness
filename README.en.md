![Alpha Lab Harness · Agent-assisted research in PySim](docs/figures/cover.png)

[中文](README.md)　·　[Cost basis study](docs/case/README.en.md)　·　[Project brief PDF](docs/brief-en.pdf)　·　[Research notes](docs/workflow-en.md)　·　[Worksheet](docs/research-card.md#english)

# Factor research for Chinese A-shares

Alpha Lab Harness connects research papers, factor implementation, PySim runs and versioned validation. An agent turns a paper or a market observation into competing predictions. **The researcher chooses which ones to test and which portfolio, if any, to take forward.**

![A researcher selects designs and reviews the results. The system runs the comparisons and keeps a record of each decision before validation.](docs/figures/architecture-en.png)

**Before a run**, I look for stocks the hypotheses would rank differently. I choose the candidates, a simple control and a reason to keep or drop each idea before the agent implements it.

**After a run**, I review the full set of results. An edit has to compete with the portfolio I actually chose last time. A holdout has to survive a check against every date that influenced selection.

<details>
<summary><strong>System components, records and validation</strong></summary>

| Stage | System task | What the researcher can inspect |
| --- | --- | --- |
| Research | Archive sources and turn competing explanations into predictions | Publication dates, assumptions and counterexamples |
| Implementation | Select a native PySim template, check data availability and run a short pilot | Active XML, loaded libraries, raw and processed stock scores |
| Batch tests | Rebuild rankings, fills, controls, registered styles and parents within each universe | Progress, annual results, costs, robustness, library correlations and Barra attribution |
| Version history | Record edits and parent portfolios, distinguishing failed hypotheses from missing data and broken runs | Candidate reports, selection reasons and dates already used |
| Validation and delivery | Freeze actual files and criteria, register versions and check holdout eligibility | Window history, package checks, cold starts and resumed runs |

The current default is all A-shares, alongside TOP2000, TOP1000, TOP450, CSI 300 and CSI 500. The zero-fee baseline retains execution constraints. Earlier studies keep their original settings.

</details>

## Case study · Who is still selling on the second visit?

A stock traded heavily around 10 yuan, fell to 9 and returned to 10. Some investors may have sold as soon as they broke even. On the next visit, are there fewer sellers left? Or did the first rejection reveal persistent supply?

We started with **where trading was concentrated**, then asked **how often the price returned**. After reading the literature we asked a narrower question. **On the previous visit, did most trading occur inside or outside the cost band?** All three designs remained proposals.

[Follow the reasoning and compare two stocks →](docs/case/README.en.md#from-a-cost-band-to-trade-location)

### Establish a benchmark first

Before testing whether visits added information, we needed a benchmark based on estimated gains alone. We reproduced two rules from [Kaiyuan Securities](https://finance.sina.com.cn/roll/2025-04-18/doc-inetqqsq4776690.shtml) side by side in TOP2000.

**Fixed reversal** always ranks stocks with the lowest estimated gains first. **The switch** keeps that order when the market is underwater and reverses it when the market is in profit. Rankings changed in 34 of the 77 evaluable months. The chart compares those two rules. The revisit hypothesis remains open.

![Annualized gross returns by period. The switch trailed fixed reversal in 2018 and tied it in the first half of 2022.](docs/figures/annual-en.png)

| TOP2000 · Jan 2016 through Jun 2022 | Fixed reversal | Switch |
| :--- | ---: | ---: |
| Annualized gross return | 0.22% | **14.47%** |
| Annualized return after 20 bp round trip | −3.46% | **10.13%** |
| Zero-fee Sharpe | 0.02 | 1.38 |
| Maximum drawdown | 45.66% | 16.33% |

**Why keep this as a development candidate?** Both delivery packages reproduced the research scores and weights. The proposed holdout still overlapped the source study’s research period, so it could not provide independent evidence.

[Follow the study and both package checks →](docs/case/README.en.md)　·　[View the aggregate data](docs/case/summary.csv)

## Where can an autonomous agent loop go wrong?

In [QuantAILab’s hypothetical example](https://mp.weixin.qq.com/s/-pWLc4EmKdfNClijr1yNhw?scene=1), an agent repeatedly tunes a futures factor. Putting heavy weight on returns just before expiry raises Sharpe from 1.2 to 1.8. The scoring rule rewards the change without asking why those days matter. The author calls this **verifier capture**.

Feed only the highest score back into each round and the search gravitates toward that metric. More trials on the same history give chance winners more opportunities to surface. An explanation written after selection can quietly change the research question.

| Tempting conclusion | How the workflow challenges it |
| --- | --- |
| The 14.47% return proves that sellers were exhausted. | State competing predictions before testing. The switch never used visit history, so it cannot answer that question. |
| The lookback that earned 15.49% should win. | Retain every variant. A choice based on the same history needs fresh dates. Delivery kept the 14.47% baseline. |
| A matching performance summary proves the formula is correct. | Independently reconstruct stock ranks for all 78 months and compare them directly with PySim output. |
| Reproduction and six winning universes prove independence. | Audit prior selection dates before freezing. Overlap with the paper kept this study in development. |

I also ask the agent to find evidence against the idea. **If trading outside the band works just as well, why attribute the effect to selling at break-even?** That comparison is still open. A complete record makes selection visible, but cannot correct for multiple testing on its own.

[Read the counterexample](docs/workflow-en.md#when-the-score-becomes-the-goal)　·　[Try the five-day reversal calculation](docs/workflow-en.md#which-stock-should-rank-higher)　·　[Methods PDF](docs/factor-research-workflow-en.pdf)

---

This repository shares the system design, research history and aggregate results from development simulations. Exact parameters, proprietary code, daily data and the runtime remain private.
