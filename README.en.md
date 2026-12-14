![Alpha Lab Harness · Agent-assisted research in PySim](docs/figures/cover.png)

[中文](README.md)　·　[Cost basis study](docs/case/README.en.md)　·　[Project brief PDF](docs/brief-en.pdf)　·　[Research notes](docs/workflow-en.md)　·　[Worksheet](docs/research-card.md#english)

# Factor research for Chinese A-shares

Alpha Lab Harness is a workflow for researching Chinese A-share factors with an agent and PySim. The agent reads papers, proposes competing designs, implements them and prepares the reports. PySim computes signals and simulates trades. **The researcher chooses what to compare before a run and which branches, if any, to pursue after reviewing every result.**

![A researcher selects designs and reviews the results. The system runs the comparisons and keeps a record of each decision before validation.](docs/figures/architecture-en.png)

## Inside a research round

Suppose investors are sitting on gains across the market. Holders of stock A have gained more than holders of stock B. A reversal rule favors B. A rule that follows the trend when the market is in profit favors A. When the market is underwater, both rules favor B. We already know **which months can distinguish the two explanations** before seeing any returns.

| Stage | System work | Research decision |
| :--- | :--- | :--- |
| Study plan | The agent records the source, publication date, rival predictions, data requirements, simple controls and dates already used. | What should run together? Which outcome would make me drop an explanation? |
| Pilot | Choose a PySim template for the signal time. Test the XML expression or C++ implementation on a short development window. Check the active configuration, loaded libraries, data coverage and stock scores. | Were the inputs available before the order? Do A and B rank as expected? |
| Development | Rebuild rankings and fills using each universe’s daily members. Run the candidate, simple controls and registered style references in each universe. Include the actual parent portfolio in later rounds. | What did this change add after fees on the same dates under the same trading rules? |
| Candidate reports | Each report covers annual results, parameter and execution sensitivity, correlations with existing factors, Barra exposures and return attribution. | Which years account for the gain? Could an existing factor or style exposure explain it? |
| Decision log | Record each branch, its parent and the reason to keep or stop. Distinguish a failed hypothesis from missing data or a broken run. | Several branches can continue. Which portfolio should each inherit? What comparison is missing? |

**How do we simulate trades?** New studies default to all A-shares, with separate runs for TOP2000, TOP1000, TOP450, CSI 300 and CSI 500. The zero-fee baseline blocks purchases at the upper price limit and sales at the lower limit. Positions carry over when orders cannot fill. The system applies 10, 20 and 30 bp round-trip costs to simulated trades. The historical study below retains its original primary universe and trading rules.

**When can we open a holdout?** Check dates used in the source paper, related studies and earlier decisions. Overlap or an incomplete record limits the version to development. For an eligible window, freeze each implementation and its criteria, then register all versions that will share the window before opening it. Any change prompted by the results needs fresh dates.

**How do we verify delivery?** Check the files against the original run. Compare a cold start and a restart from a checkpoint with the research record, stock by stock for scores and weights, day by day for P&L and fills.

[Study template](docs/research-card.md#english)　·　[Worked example of net incremental return](docs/workflow-en.md)　·　[Why keep the score from choosing the next test?](#where-can-an-autonomous-agent-loop-go-wrong)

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

In a hypothetical example from QuantAILab, an agent keeps tuning a futures factor. It ends up putting heavy weight on returns in the three days before the front contract’s last trading day. Sharpe rises **from 1.2 to 1.8** and maximum drawdown falls **from 15% to 9%**. If you were taking over the strategy, you might ask **why those three days?**

Perhaps traders rolling positions near expiry create predictable demand. Perhaps most of the profit came from getting a handful of contracts right by chance. Sharpe and drawdown can reward either outcome.

### Beyond overfitting

In an autonomous loop the program that grades candidates is the verifier. If it advances only the highest scorers, the agent will build the next round around those winners. After a few rounds, past scores even determine which questions get asked. Think of sitting the same practice exam over and over. You get very good at anticipating what the examiner likes.

The author calls this **verifier capture**. It can coexist with overfitting. Each calls for a different check.

| Question | Example |
| :--- | :--- |
| **Overfitting** · Does the pattern survive on fresh data? | A few expiries account for most of the gain. The edge disappears on the next set of contracts. |
| **Verifier capture** · Even if the pattern persists, would we trade the strategy this scoring rule selects? | Reward only gross Sharpe and the agent may shorten holding periods. The gross return repeats out of sample, yet turnover costs consume the gain. |

The second case can pass another test on new dates with the same verifier. **More data cannot put trading costs into a scoring rule that leaves them out.**

### What we reward shapes the search

Sharpe helps us compare returns relative to volatility. Make it the sole condition for advancing and the search will exploit every detail that can lift it. A small gap between the metric and our research goal can grow with each round. This is one way Goodhart’s law applies to factor discovery.

Imagine 100 independent strategies with true Sharpe ratios of zero and similar estimation precision. Publishing only the highest sample Sharpe will tend to give readers an inflated estimate. The expected maximum rises with the number of independent trials. **A Sharpe of 1.8 on a single prespecified test carries different evidence from a 1.8 picked out of hundreds of trials.** The Deflated Sharpe Ratio (DSR) accounts for selection bias, skewness and kurtosis. A hundred nearby parameter choices may represent far fewer independent trials.

Two kinds of good news deserve particular scrutiny.

**1. A significant IC. Can it tell us who sold?**

Rank IC measures the association between factor ranks and subsequent return ranks. Even a persistent association could reflect shared exposure to size or liquidity. It cannot tell us whether investors sold as soon as they broke even.

Consider 1,000 prespecified factors with no predictive power. If each test has a 5% false-positive rate, **50** will look significant on average. That is an expected count. The false discovery rate (FDR) concerns the expected proportion of false positives among the results called significant. A selected factor with `p = 0.01` does not have a 99% probability of being genuine on that evidence alone.

**2. A good left-tail result. Will the strategy survive the next crisis?**

Suppose we revisit losses in 2008 and 2020 after every change until one version gets through both episodes. Both crises have now influenced selection. A quantile regression on the left tail of returns during those episodes can describe how the selected version handled those particular shocks. Liquidity may dry up very differently in the next sell-off.

The probability of backtest overfitting (PBO) asks a related question about the **selection process**. Across repeated sample splits, how often does the best in-sample strategy rank below the median of the same candidates out of sample? A single winner’s equity curve cannot answer that.

### Scoring and asking questions

Scores help me decide which report to read first. To decide which ideas deserve another round, I take a question from the [study template](docs/research-card.md#english) to the agent.

> What change could raise the score while violating the original prediction? Which part could we remove to tell the difference?

For the expiry story, I would remove the extra weight, then move the three-day window three days earlier. Break down gains and fills by contract. If moving the window makes no difference, the expiry explanation weakens. If only the original days work, spell out the roll mechanism and **write down the prediction before seeing the next contracts**. These are proposed checks.

Here is how that division of work played out in the cost basis study.

| Encouraging result | What to inspect | What the study established |
| :--- | :--- | :--- |
| The switch earned 14.47% gross annualized. | Separate months when the rankings differed from those when they agreed. | In 34 months of market gains, reversing the ranks mechanically flipped mean Rank IC from −4.92% to +4.92%. That is one observation. Neither rule used visit history. |
| One lookback earned 15.49%. | Put the other variants and original portfolio back in the comparison with the same universe, dates and fees. | Those dates informed our view of the parameters. The delivery package kept the 14.47% baseline. |
| Both packages reproduced the run. | Independently reconstruct individual stock ranks for all 78 months. | Agreement adds confidence in implementation. Both calculations used the same market history. |
| The switch led in six universes. | Check shared stocks and dates and audit the source paper’s window. | The proposed holdout overlapped the paper. This remains a development candidate awaiting independent validation. |

For the next test, match stocks on turnover during the first visit. Compare heavy trading inside the band with trading outside it. **If both groups behave alike on the second visit, why credit selling at break-even?** This test is still open. [See how the two groups would be compared →](docs/case/README.en.md#ask-the-agent-for-a-counterexample)

Researchers can favor high scores too. Recording counterexamples in advance, keeping failed versions and tracing sample use make the timing of each choice visible. These steps cannot correct for multiple testing on their own. DSR, FDR and PBO illustrate the risks here. The cost basis study reports no estimates of these three measures.

[Expiry checks](docs/workflow-en.md#when-the-score-becomes-the-goal)　·　[Five-day reversal calculation](docs/workflow-en.md#which-stock-should-rank-higher)　·　[Methods PDF](docs/factor-research-workflow-en.pdf)

---

This repository shares the system design, research history and aggregate results from development simulations. Exact parameters, proprietary code, daily data and the runtime remain private.

## Sources and further reading

The expiry example, the term “verifier capture” and the distinction between screening and challenging a strategy come from 真剑圣, [QuantAILab on agent loops and alpha discovery](https://mp.weixin.qq.com/s/-pWLc4EmKdfNClijr1yNhw?scene=1) (in Chinese, December 9, 2026).

- Manheim and Garrabrant · [Categorizing Variants of Goodhart’s Law](https://arxiv.org/abs/1803.04585)
- Bailey and López de Prado · [The Deflated Sharpe Ratio](https://www.davidhbailey.com/dhbpapers/deflated-sharpe.pdf)
- Benjamini and Hochberg · [Controlling the False Discovery Rate](https://academic.oup.com/jrsssb/article/57/1/289/7035855)
- Bailey et al. · [The Probability of Backtest Overfitting](https://www.davidhbailey.com/dhbpapers/backtest-prob.pdf)
