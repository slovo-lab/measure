"""First run of statistics libraries on the 20 StRD datasets (a sweep, not a round).

Needs the data files (python3 sweeps/strd/fetch.py), numpy, scipy, pandas,
statsmodels, and, for the JavaScript libraries, Node.js with simple-statistics
and mathjs installed in the folder named by the environment variable STRD_NODE.

  python3 sweeps/strd/run_libraries.py --json out.json

The data and NIST's certified values are read at run time; none is copied into
this repository or into the output. The reference is the exact recomputation
of strd.py. Every library is called through its own functions; this script
prepares the inputs (powers of x for a polynomial, a column of ones) and never
finishes a calculation for a library. A quantity a library has no function for
is simply absent.

Reported per quantity: LRE, digits of agreement with the exact answer
(-log10 of the relative error, capped at 16). The row "limit" is the exact
calculation on the data after rounding each number to a double: digits missing
there are lost before any library starts.

Written by Claude (AI).
"""
import json
import math
import os
import statistics
import subprocess
import sys
import warnings
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import strd  # noqa: E402

UNI = ("mean", "standard_deviation", "lag1_autocorrelation")
CAP = 16.0


def load(name):
    with open(os.path.join(HERE, "data", name + ".dat"), encoding="ascii") as handle:
        return handle.read()


def lre(got, exact):
    """Digits of agreement; for an exact zero, digits below 1 (log absolute error)."""
    if got is None or not math.isfinite(got):
        return 0.0
    exact = F(exact)
    err = abs(F(got) - exact)
    if err == 0:
        return CAP
    rel = err / abs(exact) if exact != 0 else err
    return max(0.0, min(CAP, -math.log10(rel)))


def guarded(fn):
    """Run one call; return (result or None, warnings, error)."""
    with warnings.catch_warnings(record=True) as seen:
        warnings.simplefilter("always")
        try:
            result, error = fn(), None
        except Exception as exc:  # recorded, not hidden
            result, error = None, "%s: %s" % (type(exc).__name__, str(exc)[:160])
    notes = sorted({w.category.__name__ + ": " + str(w.message).split("\n")[0][:120] for w in seen})
    return result, notes, error


# --- summary statistics -------------------------------------------------

def uni_numpy(y):
    import numpy as np
    a = np.array(y)
    return {"mean": float(np.mean(a)), "standard_deviation": float(np.std(a, ddof=1))}


def uni_scipy(y):
    from scipy import stats
    d = stats.describe(y)
    return {"mean": float(d.mean), "standard_deviation": float(stats.tstd(y))}


def uni_pandas(y):
    import pandas as pd
    s = pd.Series(y)
    return {"mean": float(s.mean()), "standard_deviation": float(s.std())}


def uni_python(y):
    return {"mean": statistics.mean(y), "standard_deviation": statistics.stdev(y)}


def uni_statsmodels(y):
    from statsmodels.stats.weightstats import DescrStatsW
    from statsmodels.tsa.stattools import acf
    d = DescrStatsW(y, ddof=1)
    return {"mean": float(d.mean), "standard_deviation": float(d.std),
            "lag1_autocorrelation": float(acf(y, nlags=1, fft=False)[1])}


# --- regression ---------------------------------------------------------

def reg_statsmodels(method):
    def run(x, y, spec):
        import statsmodels.api as sm
        r = sm.OLS(y, x).fit(method=method)
        return {"coefficients": [float(v) for v in r.params],
                "coefficient_standard_deviations": [float(v) for v in r.bse],
                "residual_standard_deviation": float(math.sqrt(r.mse_resid)),
                "r_squared": float(r.rsquared)}
    return run


def reg_numpy_lstsq(x, y, spec):
    import numpy as np
    return {"coefficients": [float(v) for v in np.linalg.lstsq(np.array(x), np.array(y))[0]]}


def reg_scipy_lstsq(x, y, spec):
    import numpy as np
    from scipy import linalg
    return {"coefficients": [float(v) for v in linalg.lstsq(np.array(x), np.array(y))[0]]}


def reg_numpy_polyfit(x, y, spec):
    import numpy as np
    if spec["model"][0] != "poly" or not spec["model"][2]:
        return None
    p, cov = np.polyfit(spec["raw_x"], y, spec["model"][1], cov=True)
    return {"coefficients": [float(v) for v in p[::-1]],
            "coefficient_standard_deviations": [float(v) for v in np.sqrt(np.diag(cov))[::-1]]}


def reg_numpy_polynomial(x, y, spec):
    from numpy.polynomial import Polynomial
    if spec["model"][0] != "poly" or not spec["model"][2]:
        return None
    return {"coefficients": [float(v) for v in
                             Polynomial.fit(spec["raw_x"], y, spec["model"][1]).convert().coef]}


def reg_scipy_linregress(x, y, spec):
    from scipy import stats
    if spec["model"] != ("poly", 1, True):
        return None
    r = stats.linregress(spec["raw_x"], y)
    return {"coefficients": [float(r.intercept), float(r.slope)],
            "coefficient_standard_deviations": [float(r.intercept_stderr), float(r.stderr)],
            "r_squared": float(r.rvalue ** 2)}


def reg_python(x, y, spec):
    if spec["model"] == ("poly", 1, True):
        r = statistics.linear_regression(spec["raw_x"], y)
        return {"coefficients": [r.intercept, r.slope]}
    if spec["model"] == ("poly", 1, False):
        return {"coefficients": [statistics.linear_regression(spec["raw_x"], y, proportional=True).slope]}
    return None


NODE = r"""
const ss = require('simple-statistics'), math = require('mathjs');
const q = JSON.parse(require('fs').readFileSync(0, 'utf8')), out = {uni: {}, reg: {}};
for (const [n, y] of Object.entries(q.uni)) out.uni[n] = {
  'simple-statistics': {mean: ss.mean(y), standard_deviation: ss.sampleStandardDeviation(y)},
  'mathjs': {mean: math.mean(y), standard_deviation: math.std(y)}};
for (const [n, d] of Object.entries(q.reg)) {
  const pts = d.x.map((v, i) => [v, d.y[i]]), l = ss.linearRegression(pts);
  out.reg[n] = {'simple-statistics': {coefficients: [l.b, l.m],
    r_squared: ss.rSquared(pts, ss.linearRegressionLine(l))}};
}
out.versions = {'simple-statistics': require('simple-statistics/package.json').version, mathjs: math.version};
console.log(JSON.stringify(out));
"""


def main(argv):
    import numpy
    import pandas
    import scipy
    import statsmodels
    uni_tools = {"numpy": uni_numpy, "scipy.stats": uni_scipy, "pandas": uni_pandas,
                 "python statistics": uni_python, "statsmodels": uni_statsmodels}
    reg_tools = {"statsmodels OLS (default, pinv)": reg_statsmodels("pinv"),
                 "statsmodels OLS (qr)": reg_statsmodels("qr"),
                 "numpy.linalg.lstsq": reg_numpy_lstsq, "scipy.linalg.lstsq": reg_scipy_lstsq,
                 "numpy.polyfit": reg_numpy_polyfit, "numpy Polynomial.fit": reg_numpy_polynomial,
                 "scipy.stats.linregress": reg_scipy_linregress, "python statistics": reg_python}
    rows, node_in, exact_of = [], {"uni": {}, "reg": {}}, {}

    def record(tool, dataset, got, exact, notes=(), error=None):
        row = {"tool": tool, "dataset": dataset, "lre": {}, "warnings": list(notes), "error": error}
        for key, value in (got or {}).items():
            parts = value if isinstance(value, list) else [value]
            if not all(math.isfinite(v) for v in parts):
                row["warnings"].append("result not finite: " + key)
            if isinstance(value, list):
                row["lre"][key] = round(min(lre(v, e) for v, e in zip(value, exact[key])), 2)
            else:
                row["lre"][key] = round(lre(value, exact[key]), 2)
        rows.append(row)

    def as_floats(exact):
        return {k: [float(x) for x in v] if isinstance(v, list) else float(v) for k, v in exact.items()}

    for name in strd.UNIVARIATE:
        values, _ = strd.parse_univariate(load(name))
        exact = exact_of[name] = strd.summary(values)
        y = [float(v) for v in values]
        node_in["uni"][name] = y
        record("limit", name, as_floats(strd.summary([F(v) for v in y])), exact)
        for tool, fn in uni_tools.items():
            got, notes, error = guarded(lambda: fn(y))
            record(tool, name, got, exact, notes, error)
    for name, model in strd.MODELS.items():
        data, _ = strd.parse_regression(load(name))
        exact = exact_of[name] = strd.regression(data, model)
        x_exact, y_exact, _ = strd.design(data, model)
        fdata = [[float(v) for v in row] for row in data]
        y = [row[0] for row in fdata]
        spec = {"model": model, "raw_x": [row[1] for row in fdata]}
        if model[0] == "poly":
            start = 0 if model[2] else 1
            x = [[v ** k for k in range(start, model[1] + 1)] for v in spec["raw_x"]]
        else:
            x = [[1.0] + row[1:] for row in fdata]
        if model == ("poly", 1, True):
            node_in["reg"][name] = {"x": spec["raw_x"], "y": y}
        record("limit", name, as_floats(strd.regression([[F(v) for v in r] for r in fdata], model)), exact)
        for tool, fn in reg_tools.items():
            got, notes, error = guarded(lambda: fn(x, y, spec))
            if got is not None or error:
                record(tool, name, got, exact, notes, error)

    versions = {"python": sys.version.split()[0], "numpy": numpy.__version__, "scipy": scipy.__version__,
                "pandas": pandas.__version__, "statsmodels": statsmodels.__version__}
    folder = os.environ.get("STRD_NODE")
    if folder:
        done = subprocess.run(["node", "-e", NODE], input=json.dumps(node_in), text=True,
                              capture_output=True, cwd=folder, check=True)
        answer = json.loads(done.stdout)
        versions.update(answer["versions"])
        for part in ("uni", "reg"):
            for name, tools in answer[part].items():
                for tool, got in tools.items():
                    record(tool, name, got, exact_of[name])
    report = {"versions": versions, "measure": "digits of agreement with the exact answer (LRE), capped at 16; "
              "for lists, the worst element; for an exact zero, -log10 of the absolute error", "rows": rows}
    if "--json" in argv:
        with open(argv[argv.index("--json") + 1], "w", encoding="utf-8") as handle:
            json.dump(report, handle, indent=1)
            handle.write("\n")
    for r in rows:
        print("%-32s %-9s %s %s %s" % (r["tool"], r["dataset"],
              " ".join("%s=%.1f" % (k.replace("coefficient_standard_deviations", "sd(b)").replace("coefficients", "b")
                       .replace("residual_standard_deviation", "s").replace("standard_deviation", "sd")
                       .replace("lag1_autocorrelation", "r1").replace("r_squared", "R2"), v)
                       for k, v in r["lre"].items()), "; ".join(r["warnings"]), r["error"] or ""))


if __name__ == "__main__":
    main(sys.argv[1:])
