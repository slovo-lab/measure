"""Sensitivity S of each reference result, by the Monte Carlo method of
Forbes, Smith and Kok, "Generation of reference data for software validation",
XXI IMEKO World Congress, Prague, 2015, TC21 paper 415, section 3.3.

Every real-valued input b_j is perturbed to b_j (1 + z_j delta) with z_j drawn
from R(-1, 1) and delta = 10**m * w (w = 2**-52); the result is recomputed in
50-digit decimal arithmetic; alpha_q is its relative change. Then
    S = max(1, s(alpha) / (delta / sqrt(3)))
where s is the sample standard deviation over M trials. S near 1 means the
result is no more sensitive than its inputs; S = 100 means a tool doing honest
double-precision arithmetic may lose about two digits there without being wrong.

Inputs are perturbed relatively (the paper perturbs absolutely at working
precision, which for double-precision inputs is the same thing to first order).
Integers (degrees of freedom, digit counts) are not perturbed. Pairs whose
result is a refusal, a rounding of a decimal, or a pure multiplication by an
exact factor are not estimated: for the last kind S = 1 exactly.

  python3 -m tools.sensitivity [--trials 10000] [--m 1] > sweeps/...json

Written by Claude (AI).
"""
import argparse
import json
import random
import sys
from decimal import Decimal, getcontext
from pathlib import Path

getcontext().prec = 50
W = Decimal(2) ** -52
ROOT = Path(__file__).resolve().parent.parent

# Conversions with an offset (NIST SP 811, B.8). Factor conversions have S = 1.
OFFSET = {
    ("degF", "degC"): lambda x: (x - 32) / Decimal("1.8"),
    ("degC", "K"): lambda x: x + Decimal("273.15"),
    ("degF", "K"): lambda x: (x + Decimal("459.67")) / Decimal("1.8"),
}


def _d(text):
    return Decimal(str(text))


def _propagate(inputs, perturb):
    names = list(inputs["variables"])
    val = {n: perturb(_d(inputs["variables"][n]["value"])) for n in names}
    unc = {n: perturb(_d(inputs["variables"][n]["standard_uncertainty"])) for n in names}
    cov = [(c["between"], perturb(_d(c["value"]))) for c in inputs.get("covariances", [])]
    model = inputs["model"]

    def f(values):
        return eval(model, {"__builtins__": {}}, dict(values))  # our own file, arithmetic only

    y = f(val)
    grad = {}
    for n in names:
        h = abs(val[n]) * Decimal("1e-20") or Decimal("1e-20")
        up, down = dict(val), dict(val)
        up[n] += h
        down[n] -= h
        grad[n] = (f(up) - f(down)) / (2 * h)
    var = sum((grad[n] * unc[n]) ** 2 for n in names)
    for (a, b), c in cov:
        var += 2 * grad[a] * grad[b] * c
    out = {"value": y, "combined_standard_uncertainty": var.sqrt()}
    return out


def _type_a(inputs, perturb):
    xs = [perturb(_d(x)) for x in inputs["readings"]]
    n = len(xs)
    mean = sum(xs) / n
    s2 = sum((x - mean) ** 2 for x in xs) / (n - 1)
    return {"mean": mean, "standard_uncertainty": (s2 / n).sqrt()}


def _type_b(inputs, perturb):
    a = perturb(_d(inputs["half_width"]))
    divisor = {"rectangular": Decimal(3).sqrt(), "triangular": Decimal(6).sqrt()}.get(inputs["distribution"])
    if divisor is None:
        return None  # normal: division by a printed constant, S = 1
    return {"standard_uncertainty": a / divisor}


def _effective_dof(inputs, perturb):
    us = [(perturb(_d(c["contribution"])), _d(c["degrees_of_freedom"])) for c in inputs["components"]]
    u2 = sum(u * u for u, _ in us)
    return {"effective_degrees_of_freedom": u2 * u2 / sum(u ** 4 / nu for u, nu in us)}


def _convert(inputs, perturb):
    fn = OFFSET.get((inputs["unit"], inputs["to_unit"]))
    if fn is None:
        return None
    return {"value": fn(perturb(_d(inputs["value"])))}


FORWARD = {"propagate": _propagate, "type_a": _type_a, "type_b": _type_b,
           "effective_dof": _effective_dof, "convert": _convert}


def sensitivity(pair, trials, m, rng):
    forward = FORWARD.get(pair["task"])
    if forward is None:
        return None
    base = forward(pair["inputs"], lambda x: x)
    if base is None:
        return None
    delta = Decimal(10) ** m * W
    alphas = {name: [] for name in base}
    for _ in range(trials):
        out = forward(pair["inputs"], lambda x: x * (1 + Decimal(rng.uniform(-1, 1)) * delta))
        for name, value in out.items():
            if base[name] != 0:
                alphas[name].append((value - base[name]) / base[name])
    result = {}
    for name, xs in alphas.items():
        if not xs:
            continue
        mean = sum(xs) / len(xs)
        sd = (sum((x - mean) ** 2 for x in xs) / (len(xs) - 1)).sqrt()
        s = max(Decimal(1), sd / (delta / Decimal(3).sqrt()))
        result[name] = float(round(s, 3))
    return result


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--trials", type=int, default=10000)
    parser.add_argument("--m", type=int, default=1)
    parser.add_argument("--seed", type=int, default=20261203)
    args = parser.parse_args(argv)
    rng = random.Random(args.seed)
    pairs = json.load(open(ROOT / "pairs" / "pairs.json"))["pairs"]
    out = {"method": "Forbes, Smith, Kok, IMEKO 2015, TC21 paper 415, section 3.3",
           "trials": args.trials, "m": args.m, "seed": args.seed, "sensitivity": {}}
    for pair in pairs:
        s = sensitivity(pair, args.trials, args.m, rng)
        if s:
            out["sensitivity"][pair["id"]] = s
    json.dump(out, sys.stdout, indent=1)
    print()


if __name__ == "__main__":
    main()
