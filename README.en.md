![AlphaLab · AI-assisted factor research](docs/figures/alphalab-en.png)

[中文](README.md) · [Five research rounds](docs/chip-age/README.en.md) · [Project brief PDF](docs/brief-en.pdf) · [AI prompts](docs/research-card.md#english) · [Paired results CSV](docs/chip-age/comparisons.csv)

# How I use AI to develop equity factors

AlphaLab is the workflow I built around PySim for Chinese A-shares. I set the hypothesis, choose the controls and decide which version to build on next. An AI agent generates and implements candidates, schedules parallel backtests and assembles the evidence for review.

In a study of investor holding periods, **five rounds produced 31 reports in one day**, including controls and supplemental reports. In round five alone, sharing benchmarks saved **120 repeat runs** compared with rerunning them for every report.

## Why I built on a losing version

Consider two stocks with the same average holding period. In one, the shares showing a paper gain have been held longer. **Does measuring age only on those shares improve stock selection?** I estimate holding periods from historical trades and turnover, then ask the agent to turn that question into competing signals.

In round four, one variant’s annualized net return fell from **2.98% to −0.82%**. I asked the agent to test the changes separately. Longer smoothing raised the return to **3.82%**. It turned negative only after we added controls for turnover and short-term returns.

This was the only variant that met both criteria for limiting overlap with existing factors. I chose it as the parent for round five. Which control could I relax to recover performance, and how much did the gain filter itself contribute?

> **My instructions, adapted from the round-five plan**
>
> Start from the same parent. Change the risk controls in three variants and shorten the lookback in three more. For each, build a twin that drops only the gain filter.
>
> Run each universe separately. Show two tables, one against the parent and one against each variant’s twin. Flag disagreements and keep every version for my review.

[Follow the five decisions →](docs/chip-age/README.en.md) · [Copy the prompts →](docs/research-card.md#english)

## What can six reports share?

| Task | How I direct the agent |
| :--- | :--- |
| Generate | Build six variants and six twins. Check rankings on two hypothetical stocks and verify signals and holdings on a short window. |
| Reuse | Run the parent, reversal, size and value once per universe. Across six universes, **24 runs supply 144 references in six reports**. Log configuration and P&L fingerprints. Run each matched control separately. |
| Review | Pair results by date and universe at four cost assumptions. I start with disagreements, then check turnover, deciles and annual performance. |

## Did the gain filter earn its place?

In the full A-share development sample at 20 bp round trip, **all six variants beat the parent on annualized net return. Every one trailed its own all-holdings twin.**

![At 20 bp round trip, 32 of 36 comparisons beat the parent. Only six beat the matched control, all in the CSI 500.](docs/figures/pairs-en.png)

Take **R3** in the first row. It beat the parent by **2.82 percentage points** but trailed its twin by **4.37 points**. Its higher gross return came with average daily turnover of 18.01%, versus 5.66% for the twin. Trading costs reversed the ranking.

The **CSI 500** was the only universe where every variant beat its twin. Each still lost money after costs, and all six paired 95% intervals included zero. That leaves a question for the next round. Selection remains open.

[Inspect the cost scenarios](docs/chip-age/README.en.md#how-costs-change-the-answer) · [Recalculate the figures with Node.js](docs/chip-age/README.en.md#recalculate-the-tables)

---

**Scope** · Development sample from January 2016 through December 2022. Net returns use 20 bp round trip and next-day 10 a.m. price snapshots. The universes overlap. Execution under trading constraints and independent holdout performance remain unverified. This repository shares the design, aggregates and a calculation tool. Internal implementations and stock-level records remain private.

[Methodology](docs/workflow-en.md) · [Earlier research](docs/case/README.en.md)
