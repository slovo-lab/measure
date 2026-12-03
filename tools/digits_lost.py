"""Digits lost: the TraCIM performance metric applied to a round's results.

Forbes, Smith and Kok, "Generation of reference data for software validation",
XXI IMEKO World Congress, Prague, 2015, TC21 paper 415, section 4:
  D  = |t - t~|                (here relative to the reference)
  DA = max(D, A)               A = accuracy of the reference result
  P  = log10(1 + DA / (S w))   w = working precision (2**-52), S = sensitivity
P is the number of decimal digits lost beyond what the reference itself would
lose. Here S = 1 for every output (not yet estimated; see the note of
3 December 2026). A is the rounding of an exact reference to a double, or half
a unit in the last printed digit of a reference that is not exact.

  python3 -m tools.digits_lost rounds/2026-12/results.json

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


def digits_lost(got, reference, exact):
    ref = Fraction(reference)
    accuracy = reference_accuracy(reference, exact)
    deviation = abs(Fraction(got) - ref) / abs(ref)
    return math.log10(1 + float(max(deviation, accuracy)) / W), float(deviation), float(accuracy)


def rows(results, pairs):
    exact_of = {}
    for pair in pairs:
        for out in pair["reference"].get("outputs") or []:
            exact_of[(pair["id"], out["name"])] = bool(out.get("exact"))
    for report in results["reports"]:
        for result in report["results"]:
            for out in result.get("outputs", []):
                got, ref = out.get("got"), out.get("reference")
                if not isinstance(got, (int, float)) or ref is None or Fraction(ref) == 0:
                    continue
                exact = exact_of.get((result["id"], out["name"]), False)
                p, d, a = digits_lost(got, ref, exact)
                yield {"tool": report["key"], "pair": result["id"], "output": out["name"],
                       "verdict": result["verdict"], "exact_reference": exact,
                       "digits_lost": round(p, 2), "relative_deviation": d, "reference_accuracy": a}


def main(path):
    results = json.load(open(path))
    pairs = json.load(open(ROOT / "pairs" / "pairs.json"))["pairs"]
    json.dump(list(rows(results, pairs)), sys.stdout, indent=1)
    print()


if __name__ == "__main__":
    main(sys.argv[1])
