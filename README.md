# Alpha Lab Harness

[English PDF](docs/factor-research-workflow-en.pdf) · [中文 PDF](docs/factor-research-workflow-zh.pdf)

A researcher starts with a market hypothesis or a set of recent reports. Five skills help turn that material into factor formulas, run batch tests in PySim, interpret the results, and package selected factors for submission. The researcher chooses which formulas to test and which changes deserve another run.

![Factor research workflow showing five skills and the researcher's two decision points](docs/factor-research-workflow.png)

## 研究说明

这份说明记录了五个 Skill 在因子研究里的分工。研究员先和模型讨论候选表达式，再用 PySim 批量回测。看到诊断报告后，研究员可以采纳模型的建议，也可以指定另一种改法，交给 Alpha Lab 复测。

文档用一个假设性的 A 股五日反转案例，讨论一个实际问题：当模型试过不同窗口、股票池和中性化方式后，怎样判断最终结果有多少来自因子本身，又有多少来自反复筛选？

The two PDFs contain the same five-page research note. The A-share reversal example illustrates repeated testing, look-ahead bias and explanations written after the results are known.
