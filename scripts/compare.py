"""python scripts/compare.py ChipRev3 ChipSign  |  Python 3.10+, standard library."""
import argparse
from statistics import correlation

if __package__:
    from .metrics import annualized, load_returns, shared_dates
else:
    from metrics import annualized, load_returns, shared_dates


def main():
    series = load_returns()
    parser = argparse.ArgumentParser(description="Compare two gross returns on shared dates.")
    parser.add_argument("candidate", nargs="?", choices=list(series), default="ChipRev3")
    parser.add_argument("reference", nargs="?", choices=list(series), default="ChipSign")
    args = parser.parse_args()
    names = [args.candidate, args.reference]
    if names[0] == names[1]:
        parser.error("Choose two different portfolios")

    dates = shared_dates({name: series[name] for name in names})
    print(f"{dates[0]} to {dates[-1]}  |  {len(dates)} shared trading days")
    values = [[series[name][day] for day in dates] for name in names]
    first, second = [annualized(v)[0] for v in values]
    print(f"{names[0]} annualized gross return: {first:.2%}")
    print(f"{names[1]} annualized gross return: {second:.2%}")
    print(f"Candidate minus reference: {(first - second) * 100:+.2f} pp")
    rho = correlation(*values) if all(min(v) != max(v) for v in values) else None
    print("Daily correlation:", "N/A" if rho is None else f"{rho:.4f}")


if __name__ == "__main__":
    main()
