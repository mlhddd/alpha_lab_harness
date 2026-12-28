"""python scripts/yearly.py  |  Python 3.10+, standard library only.

Sum simple daily returns on fixed capital. Partial years stay partial.
"""
from math import fsum

if __package__:
    from .metrics import load_returns
else:
    from metrics import load_returns


def yearly_returns(values):
    grouped = {}
    for day, value in values.items():
        grouped.setdefault(day.year, []).append(value)
    return {year: fsum(group) for year, group in grouped.items()}


if __name__ == "__main__":
    series = load_returns()
    totals = {name: yearly_returns(values) for name, values in series.items()}
    years = sorted({year for group in totals.values() for year in group})
    print("Gross returns on fixed capital | not annualized | -- means no coverage")
    print("Year " + "".join(f"{name:>11}" for name in totals))
    for year in years:
        cells = [f"{group[year]:.2%}" if year in group else "--" for group in totals.values()]
        print(f"{year} " + "".join(f"{cell:>11}" for cell in cells))
    print("\nCoverage by portfolio (first and last years can be partial)")
    for name, values in series.items():
        print(f"{name:<10} {min(values)} to {max(values)}")
