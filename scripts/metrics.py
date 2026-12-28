"""python scripts/metrics.py  |  Python 3.10+, standard library only.

Use each portfolio's own history. The three VWAP series produce different
results from the separate headline table. All returns here are gross.
"""
import csv
import math
from datetime import date
from pathlib import Path
from statistics import mean, stdev

ROOT = Path(__file__).resolve().parents[1]
DAILY = ROOT / "data" / "daily-returns.csv"
HISTORY = ROOT / "docs" / "chip-evolution" / "historical-metrics.csv"
DAYS = 250


def load_returns():
    """Map each portfolio to its dated returns. Keep actual zeros, skip blanks."""
    with DAILY.open(encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source)
        header = reader.fieldnames or []
        if header[:1] != ["date"] or len(set(header)) != len(header) or len(header) < 2:
            raise ValueError("Expected date followed by unique portfolio names")
        series = {key: {} for key in header[1:]}
        previous = None
        for row in reader:
            if None in row or None in row.values():
                raise ValueError(f"Malformed row {reader.line_num}")
            day = date.fromisoformat(row["date"])
            if previous is not None and day <= previous:
                raise ValueError("Dates must be unique and increasing")
            previous = day
            for name, values in series.items():
                if row[name].strip():
                    value = float(row[name])
                    if not math.isfinite(value):
                        raise ValueError(f"Invalid return for {name} on {day}")
                    values[day] = value
    if any(len(values) < 2 for values in series.values()):
        raise ValueError("Each portfolio needs at least two daily returns")
    return series


def shared_dates(series):
    """Intersect the dates of all selected portfolios before comparison."""
    dates = sorted(set.intersection(*(set(values) for values in series.values())))
    if len(dates) < 2:
        raise ValueError("At least two shared dates required")
    return dates


def annualized(returns):
    """Arithmetic annual return and zero-rate Sharpe, using sample deviation."""
    values = list(returns)
    avg, sd = mean(values), stdev(values)
    return avg * DAYS, avg * math.sqrt(DAYS) / sd if sd else None


def turnover_rates(series):
    """Daily returns alone cannot identify turnover. Match the public period."""
    rates = {}
    if not HISTORY.is_file():
        return rates
    with HISTORY.open(encoding="utf-8-sig", newline="") as source:
        for row in csv.DictReader(source):
            name = row["series"]
            if name not in series or not row["turnover_pct"]:
                continue
            dates = series[name]
            coverage = str(min(dates)), str(max(dates)), len(dates)
            if coverage == (row["start"], row["end"], int(row["days"])):
                rates[name] = float(row["turnover_pct"]) / 100
    return rates


def fitness(annual, sharpe, turnover):
    """Estimate from decimal annual return and turnover, with a 12.5% floor."""
    if sharpe is None or turnover is None:
        return None
    return sharpe * math.sqrt(abs(annual) / max(turnover, 0.125))


def number(x):
    return "N/A" if x is None else f"{x:.2f}"


if __name__ == "__main__":
    series = load_returns()
    rates = turnover_rates(series)
    print("Historical gross returns | 250 days/year | Fitness uses published turnover")
    print("Factor       Start        End         Days     Annual    Sharpe   Fitness est.")
    for name, values in series.items():
        annual, sharpe = annualized(values.values())
        score = fitness(annual, sharpe, rates.get(name))
        print(f"{name:<12} {min(values)}   {max(values)}  {len(values):4}"
              f"   {annual:8.2%}   {number(sharpe):>6}   {number(score):>8}")
