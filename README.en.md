![Alpha Lab Harness. The lines show how relative volume changes a five-day reversal score.](docs/factor-research-workflow.png)

[中文](README.md)　 /　 [Research notes](docs/workflow-en.md)　 /　 [Worksheet](docs/research-card.md#english)　 /　 [English PDF](docs/factor-research-workflow-en.pdf) · [中文 PDF](docs/factor-research-workflow-zh.pdf)

# Researching Chinese A-share factors

This is how I research Chinese A-share factors in PySim. I use a model to read papers, sketch formulas and look for gaps in a backtest. I decide which ideas to run and which, if any, deserve another round.

## Why stop the agent from looping?

In a [hypothetical example from QuantAILab](https://mp.weixin.qq.com/s/-pWLc4EmKdfNClijr1yNhw?scene=1), an agent tries dozens of variants. Sharpe rises from 1.2 to 1.8 after it heavily weights returns in the three days before a nearby futures contract’s last trading day. The score rewards the change. **Why those three days?**

I would ask the agent to remove the extra weight, then shift the window three sessions earlier. Even a genuine expiry effect needs a prediction for contracts the agent has yet to see.

[Read the counterexample and proposed checks →](docs/workflow-en.md#when-the-score-becomes-the-goal)　The same issue comes up in a simple A-share reversal study.

## Two stocks fell 6%. Which one ranks higher?

Suppose I expect a stronger rebound after a sell-off on heavy volume. I could multiply a five-day reversal score by relative volume, the ratio of five-day average volume to the prior twenty-day average. Before running it, I try the same calculation on two stocks that went up.

| Five-day move | A at 0.8× volume | B at 1.6× volume | Plain reversal |
| :--- | ---: | ---: | ---: |
| Both down 6% | +4.8 | **+9.6** | Both +6 |
| Both up 6% | **−4.8** | −9.6 | Both −6 |

The second row reveals an extra bet. The formula also penalizes the high-volume winner. I can isolate that bet by weighting only declines and comparing the two versions with plain reversal.

[Read the worked example, including trading costs →](docs/workflow-en.md)　These are hypothetical scores.

## One research round

![Iterate in development. Archive candidates if the holdout is used or uncertain.](docs/process-en.png)

| Stage | Question | Record |
| :--- | :--- | :--- |
| Design | What would distinguish the hypotheses? Which dates influenced earlier choices? | Candidates, control, retention rule and window history |
| Short run | Was each field available before the order? What actually loaded? | Coverage, positions, raw and processed scores |
| Development | How much does each version add after fees in each universe? | Six paired comparisons and a report for every candidate |
| Iteration | Does the change improve on the portfolio I selected? | Decision, parent portfolio and the change tested |
| Validation | Is the holdout unused? Can I reproduce the frozen run? | Snapshot, window log and reproduction check |

For a CSI 500 test I score, rank and simulate trades within that universe. Filtering an all-share portfolio after construction would answer a different question.

**Any date that helped select a version counts as development evidence.** If I cannot verify a fresh window, I archive the candidate and wait.

---

This repository shares the `example-v5` method, examples and a [copyable worksheet](docs/research-card.md#english). PySim, market data, the internal factor library and research code are outside its scope.
