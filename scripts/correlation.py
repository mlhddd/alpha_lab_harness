"""python scripts/correlation.py [-o correlation.png]

Requires Python 3.10+ and Matplotlib (python -m pip install matplotlib).
Every cell uses the same complete dates across all seven portfolios.
"""
import argparse
from pathlib import Path
from statistics import correlation

from matplotlib.figure import Figure

if __package__:
    from .metrics import load_returns, shared_dates
else:
    from metrics import load_returns, shared_dates


def matrix(series, dates):
    columns = [[daily[d] for d in dates] for daily in series.values()]
    if any(min(col) == max(col) for col in columns):
        raise ValueError("Pearson correlation is undefined for constant returns")
    return [[correlation(a, b) for b in columns] for a in columns]


def plot(series, output):
    dates = shared_dates(series)
    values = matrix(series, dates)
    names = list(series)
    n = len(names)
    pairs = [values[i][j] for i in range(n) for j in range(i)]
    low = sum(abs(r) < 0.30 for r in pairs)
    period = f"{dates[0]} to {dates[-1]}  /  {len(dates):,} shared days"
    print(period)
    print(f"{low} of {len(pairs)} pairs have absolute correlation below 0.30")

    fig = Figure(figsize=(9.4, 8.2), layout="constrained")
    ax = fig.subplots()
    image = ax.imshow(values, cmap="RdBu", vmin=-1, vmax=1)
    ax.set_xticks(range(n), names, rotation=32, ha="right")
    ax.set_yticks(range(n), names)
    ax.tick_params(length=0, pad=8)
    ax.set_title(f"Daily gross return correlations\n{period}", loc="left", pad=16)
    for i, row in enumerate(values):
        for j, r in enumerate(row):
            ax.text(j, i, f"{r:.3f}", ha="center", va="center", fontsize=10,
                    color="white" if abs(r) >= 0.60 else "#172b40")
    fig.colorbar(image, ax=ax, shrink=.8, label="Pearson correlation")
    fig.savefig(output, dpi=160)
    print("Saved", output)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Plot the shared-window correlation matrix.")
    parser.add_argument("-o", "--output", type=Path, default=Path("correlation.png"))
    plot(load_returns(), parser.parse_args().output)
