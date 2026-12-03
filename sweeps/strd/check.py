"""Recompute every certified value of the 20 StRD files and report agreement.

Needs the data files first: python3 sweeps/strd/fetch.py
Run: python3 sweeps/strd/check.py [--json out.json]

For each certified value it prints the digits of agreement (LRE) between the
value NIST printed and our exact recomputation. NIST prints 15 significant
digits, so about 14 to 15 digits of agreement is what a correct certified
value shows. The script exits with 1 if any value agrees to fewer than
MIN_DIGITS digits. No tool under test is used.

Written by Claude (AI).
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import strd  # noqa: E402

MIN_DIGITS = 13.5


def rows():
    out = []
    for name in strd.UNIVARIATE:
        with open(os.path.join(HERE, "data", name + ".dat"), encoding="ascii") as handle:
            values, cert = strd.parse_univariate(handle.read())
        exact = strd.summary(values)
        for key in ("mean", "standard_deviation", "lag1_autocorrelation"):
            out.append((name, key, cert[key], exact[key]))
    for name, model in strd.MODELS.items():
        with open(os.path.join(HERE, "data", name + ".dat"), encoding="ascii") as handle:
            data, cert = strd.parse_regression(handle.read())
        exact = strd.regression(data, model)
        if len(cert["coefficients"]) != len(exact["coefficients"]):
            raise SystemExit(f"{name}: {len(cert['coefficients'])} certified coefficients, model has {len(exact['coefficients'])}")
        for key in ("coefficients", "coefficient_standard_deviations"):
            for j, (c, e) in enumerate(zip(cert[key], exact[key])):
                out.append((name, f"{key}[{j}]", c, e))
        for key in ("residual_standard_deviation", "r_squared"):
            out.append((name, key, cert[key], exact[key]))
    return out


def main(argv):
    results, worst = [], None
    for name, key, certified, exact in rows():
        digits = strd.agreement(certified, exact)
        results.append({"dataset": name, "value": key, "certified": certified,
                        "recomputed": f"{exact:.25E}" if exact != 0 else "0",
                        "digits_of_agreement": None if digits is None else round(digits, 2)})
        if digits is not None and (worst is None or digits < worst[0]):
            worst = (digits, name, key)
        shown = "exact zero" if digits is None else f"{digits:5.1f}"
        print(f"{name:9} {key:36} {certified:>24}  {shown}")
    bad = [r for r in results if r["digits_of_agreement"] is not None and r["digits_of_agreement"] < MIN_DIGITS]
    print(f"\n{len(results)} certified values; lowest agreement {worst[0]:.1f} digits ({worst[1]} {worst[2]}); "
          f"{len(bad)} below {MIN_DIGITS}")
    if "--json" in argv:
        with open(argv[argv.index("--json") + 1], "w", encoding="utf-8") as handle:
            json.dump(results, handle, indent=1)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
