"""python scripts/performance.py [--common] [-o performance.png]

Requires Python 3.10+ and Matplotlib (python -m pip install matplotlib).
Daily returns use fixed capital, so cumulative performance is a running sum.
"""
import argparse
from itertools import accumulate
from pathlib import Path

from matplotlib.figure import Figure
from matplotlib.ticker import PercentFormatter

if __package__:
    from .metrics import load_returns, shared_dates
else:
    from metrics import load_returns, shared_dates


def plot(series, output, common=False):
    dates = shared_dates(series) if common else sorted(set().union(*series.values()))
    scope = "Shared dates only" if common else "Each portfolio starts at its first observation"
    colors = ["#164e88", "#b64917", "#16746a", "#674698", "#995d00", "#546675", "#aa3973"]
    styles = ["-", "-", "-", "--", "-.", ":", "--"]
    fig = Figure(figsize=(11.5, 6.3), layout="constrained")
    ax = fig.subplots()
    ax.set_title("Cumulative gross return on fixed capital", loc="left",
                 fontsize=16, fontweight="bold", pad=33)
    ax.text(0, 1.025, f"{dates[0]} to {dates[-1]}  /  {scope}",
            transform=ax.transAxes, color="#475569")
    for i, (name, values) in enumerate(series.items()):
        observed = [d for d in dates if d in values]
        running = list(accumulate(values[d] for d in observed))
        print(f"{name:<10} {observed[0]} to {observed[-1]}   {running[-1]:.2%}")
        ax.plot(observed, running, label=name, color=colors[i % len(colors)],
                linestyle=styles[i % len(styles)], linewidth=1.65)
    ax.axhline(0, color="#526174", linewidth=.9)
    ax.yaxis.set_major_formatter(PercentFormatter(1))
    ax.grid(axis="y", color="#dfe5eb")
    ax.spines[["top", "right"]].set_visible(False)
    ax.margins(x=.01)
    ax.legend(loc="center left", bbox_to_anchor=(1, .5), frameon=False)
    fig.savefig(output, dpi=160)
    print("Saved", output)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Plot cumulative gross returns.")
    parser.add_argument("--common", action="store_true", help="Start all lines on shared dates")
    parser.add_argument("-o", "--output", type=Path, default=Path("performance.png"))
    args = parser.parse_args()
    plot(load_returns(), args.output, args.common)
