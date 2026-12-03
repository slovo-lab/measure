"""Digits lost: the TraCIM performance metric applied to a round's results.

Forbes, Smith and Kok, "Generation of reference data for software validation",
XXI IMEKO World Congress, Prague, 2015, TC21 paper 415, section 4:
  D  = |t - t~|                (here relative to the reference)
  DA = max(D, A)               A = accuracy of the reference result
  P  = log10(1 + DA / (S w))   w = working precision (2**-52), S = sensitivity
P is the number of decimal digits lost beyond what the reference itself would
lose. Pairs whose source prints a rounded constant (tolerance 1e-4, see
FORMAT.md) are marked "resolvable": false and left out of the table: a tool
using the exact constant differs from them by design. S comes from pairs/sensitivity.json (tools/sensitivity.py); outputs not
listed there have S = 1. A is the rounding of an exact reference to a double, or half
a unit in the last printed digit of a reference that is not exact.

  python3 -m tools.digits_lost rounds/2026-12/results.json           # every output, JSON
  python3 -m tools.digits_lost --table rounds/2026-12/results.json   # one row per tool, Markdown

Written by Claude (AI).
"""
import json
import math
import sys
from decimal import Decimal
from fractions import Fraction
from pathlib import Path

W = 2.0 ** -52
ROOT = Path(__file__).resolve().parent.parent


def reference_accuracy(text, exact):
    ref = Fraction(text)
    if exact:
        return abs(Fraction(float(ref)) - ref) / abs(ref)
    exponent = Decimal(text).as_tuple().exponent
    return Fraction(1, 2) * Fraction(10) ** exponent / abs(ref)


def digits_lost(got, reference, exact, sensitivity=1.0):
    ref = Fraction(reference)
    accuracy = reference_accuracy(reference, exact)
    deviation = abs(Fraction(got) - ref) / abs(ref)
    p = math.log10(1 + float(max(deviation, accuracy)) / (sensitivity * W))
    return p, float(deviation), float(accuracy)


def load_sensitivity():
    path = ROOT / "pairs" / "sensitivity.json"
    return json.load(open(path))["sensitivity"] if path.exists() else {}


def rows(results, pairs, sens=None):
    sens = load_sensitivity() if sens is None else sens
    exact_of, coarse = {}, {}
    for pair in pairs:
        for out in pair["reference"].get("outputs") or []:
            exact_of[(pair["id"], out["name"])] = bool(out.get("exact"))
            tol = out.get("tolerance", {})
            # Pairs whose source prints a rounded constant (tolerance 1e-4, see
            # FORMAT.md) are only that accurate as a statement of the true answer.
            if tol.get("kind") == "relative" and Fraction(tol["value"]) >= Fraction(1, 10 ** 6):
                coarse[(pair["id"], out["name"])] = Fraction(tol["value"])
    for report in results["reports"]:
        for result in report["results"]:
            for out in result.get("outputs", []):
                got, ref = out.get("got"), out.get("reference")
                if not isinstance(got, (int, float)) or ref is None or Fraction(ref) == 0:
                    continue
                exact = exact_of.get((result["id"], out["name"]), False)
                s = sens.get(result["id"], {}).get(out["name"], 1.0)
                p, d, a = digits_lost(got, ref, exact, s)
                yield {"tool": report["key"], "pair": result["id"], "output": out["name"],
                       "verdict": result["verdict"], "exact_reference": exact, "sensitivity": s,
                       "resolvable": (result["id"], out["name"]) not in coarse,
                       "digits_lost": round(p, 2), "relative_deviation": d, "reference_accuracy": a}


def table(all_rows):
    """One Markdown row per tool: passing outputs only, so a wrong formula
    (already a fail) does not hide how exact the right answers are."""
    lines = ["| Tool | Numeric outputs that pass | Median digits lost | Most digits lost (pair) | Passing outputs losing more than 1 digit |",
             "|---|---|---|---|---|"]
    tools = []
    for r in all_rows:
        if r["tool"] not in tools:
            tools.append(r["tool"])
    for tool in tools:
        xs = sorted((r for r in all_rows
                     if r["tool"] == tool and r["verdict"] == "pass" and r["resolvable"]),
                    key=lambda r: r["digits_lost"])
        if not xs:
            continue
        top = xs[-1]
        lines.append("| %s | %d | %.2f | %.2f (`%s`) | %d |" % (
            tool, len(xs), xs[len(xs) // 2]["digits_lost"], top["digits_lost"], top["pair"],
            sum(1 for r in xs if r["digits_lost"] > 1)))
    return "\n".join(lines)


def main(argv):
    as_table = "--table" in argv
    path = [a for a in argv if a != "--table"][0]
    results = json.load(open(path))
    pairs = json.load(open(ROOT / "pairs" / "pairs.json"))["pairs"]
    all_rows = list(rows(results, pairs))
    if as_table:
        print(table(all_rows))
    else:
        json.dump(all_rows, sys.stdout, indent=1)
        print()


if __name__ == "__main__":
    main(sys.argv[1:])
