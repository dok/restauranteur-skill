#!/usr/bin/env python3
"""Describe menu price sensitivity from panel JSON or four-question survey CSV.

Standard library only; makes no network calls. A stated price range is not a sales
forecast. Use --source-kind simulated or survey to label the evidence explicitly.
"""

import argparse
import csv
import json
import math
from pathlib import Path
import statistics
import sys

KEYS = ("too_cheap", "cheap", "expensive", "too_expensive")


class PricingError(Exception):
    pass


def _f(value):
    if isinstance(value, bool):
        return None
    try:
        result = float(str(value).replace("$", "").replace(",", "").strip())
    except (TypeError, ValueError):
        return None
    return result if math.isfinite(result) and result > 0 else None


def read(path):
    """Return valid ordered price tuples and the number of dropped responses."""
    path = Path(path)
    raw = []
    if path.is_dir():
        for file in sorted(path.glob("*.json")):
            try:
                answer = json.loads(file.read_text(encoding="utf-8"))
            except (json.JSONDecodeError, UnicodeDecodeError):
                raw.append(None)
                continue
            raw.append(tuple(_f(answer.get("price_" + k)) for k in KEYS)
                       if isinstance(answer, dict) else None)
    elif path.suffix.lower() == ".csv":
        with path.open(newline="", encoding="utf-8") as handle:
            reader = csv.DictReader(handle)
            if not reader.fieldnames or not set(KEYS) <= set(reader.fieldnames):
                raise PricingError("CSV needs columns: " + ",".join(KEYS))
            raw.extend(tuple(_f(row.get(k)) for k in KEYS) for row in reader)
    else:
        raise PricingError("give an answers directory or a .csv file")
    rows, dropped = [], 0
    for row in raw:
        if row is None or any(v is None for v in row) or tuple(sorted(row)) != row:
            dropped += 1
        else:
            rows.append(row)
    return rows, dropped


def curves(rows, grid):
    n = float(len(rows))
    return (
        [sum(r[0] >= p for r in rows) / n for p in grid],
        [sum(r[1] >= p for r in rows) / n for p in grid],
        [sum(r[2] <= p for r in rows) / n for p in grid],
        [sum(r[3] <= p for r in rows) / n for p in grid],
    )


def cross(grid, falling, rising):
    """Interpolate the first transition; use midpoint for a zero plateau."""
    differences = [up - down for up, down in zip(rising, falling)]
    zeros = [i for i, value in enumerate(differences) if value == 0]
    if zeros:
        return (grid[zeros[0]] + grid[zeros[-1]]) / 2
    for i in range(1, len(grid)):
        before, after = differences[i - 1], differences[i]
        if before < 0 < after:
            fraction = -before / (after - before)
            return grid[i - 1] + fraction * (grid[i] - grid[i - 1])
    return None


def analyse(rows, step=None):
    if len(rows) < 5:
        raise PricingError("need at least 5 complete answers (got %d)" % len(rows))
    for row in rows:
        if len(row) != 4 or any(_f(v) is None for v in row) or list(row) != sorted(row):
            raise PricingError("answers must contain four finite, positive, ordered prices")
    lo = min(r[0] for r in rows)
    hi = max(r[3] for r in rows)
    if step is not None and (_f(step) is None):
        raise PricingError("step must be finite and positive")
    if lo == hi:
        points = dict.fromkeys(("PMC", "PME", "OPP", "IPP"), lo)
    else:
        # A bounded uniform grid prevents pathological input from looping forever.
        requested = float(step) if step is not None else (hi - lo) / 400
        intervals = max(1, math.ceil((hi - lo) / requested))
        if intervals > 10000:
            raise PricingError("price grid exceeds 10000 intervals; use a larger step")
        interval = (hi - lo) / intervals
        grid = [lo - interval] + [lo + i * interval for i in range(intervals + 1)] + [hi + interval]
        if not all(math.isfinite(p) for p in grid):
            raise PricingError("price range is too large")
        tc, cheap, expensive, te = curves(rows, grid)
        points = {
            "PMC": cross(grid, tc, [1 - value for value in cheap]),
            "PME": cross(grid, [1 - value for value in expensive], te),
            "OPP": cross(grid, tc, te),
            "IPP": cross(grid, cheap, expensive),
        }
    return {
        "n": len(rows), "points": points,
        "range": [points["PMC"], points["PME"]],
        "median": {k: statistics.median(r[i] for r in rows) for i, k in enumerate(KEYS)},
    }


def report(result, dropped, price=None, source_kind="unspecified", currency="input currency"):
    def money(value):
        return "unavailable" if value is None else "%.2f %s" % (value, currency)
    labels = {"simulated": "Simulated guest responses", "survey": "Stated guest survey responses",
              "unspecified": "Responses with unverified provenance"}
    lines = ["# Menu price sensitivity", "", labels[source_kind] + ".",
             "%d complete responses; %d dropped because they were invalid or out of order." % (result["n"], dropped),
             "These descriptive intersections do not measure real conversion or prove willingness to pay.", "",
             "| point | price | interpretation |", "| --- | ---: | --- |"]
    meanings = {"PMC": "Marginal cheapness intersection", "OPP": "Too-cheap / too-expensive intersection",
                "IPP": "Bargain / expensive intersection", "PME": "Marginal expensiveness intersection"}
    for key in ("PMC", "OPP", "IPP", "PME"):
        lines.append("| %s | %s | %s |" % (key, money(result["points"][key]), meanings[key]))
    low, high = result["range"]
    lines.extend(["", "Descriptive range: %s to %s." % (money(low), money(high))])
    if price is not None and low is not None and high is not None:
        position = "inside" if low <= price <= high else ("below" if price < low else "above")
        lines.append("Current price %s is %s that range." % (money(price), position))
    lines.extend(["", "Compare portion costs, channel contribution and actual paid-order results before changing the menu."])
    return "\n".join(lines) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("source", help="panel answers directory or CSV")
    parser.add_argument("--price", type=float)
    parser.add_argument("--source-kind", choices=("simulated", "survey", "unspecified"), default="unspecified")
    parser.add_argument("--currency", default="input currency")
    parser.add_argument("--out")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    try:
        if args.price is not None and _f(args.price) is None:
            raise PricingError("--price must be finite and positive")
        rows, dropped = read(args.source)
        result = analyse(rows)
        if args.json:
            print(json.dumps(dict(result, dropped=dropped, source_kind=args.source_kind, currency=args.currency), indent=2, allow_nan=False))
        else:
            output = report(result, dropped, args.price, args.source_kind, args.currency)
            if args.out:
                Path(args.out).write_text(output, encoding="utf-8")
                print("Wrote %s" % args.out)
            else:
                sys.stdout.write(output)
    except (PricingError, OSError, UnicodeDecodeError, OverflowError) as error:
        print("error: %s" % error, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
