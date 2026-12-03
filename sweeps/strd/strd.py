"""Read NIST StRD data files and recompute their certified values exactly.

NIST Statistical Reference Datasets (StRD, SRD 140) give data with certified
values for summary statistics and linear regression. Before any certified
value goes into a pair, Measure recomputes it from the data with exact
fractions (Python's `fractions`) and 50-digit decimals for square roots.
No statistics library and no tool under test is used.

Formulas (StRD background pages, univariate and linear least squares):
- mean: sum(y) / n
- standard deviation: sqrt(sum((y - mean)^2) / (n - 1))
- lag-1 autocorrelation: sum_{i>=2} (y_i - mean)(y_{i-1} - mean) / sum (y_i - mean)^2
- regression: b solves (X'X) b = X'y; residual variance s^2 = RSS / (n - p);
  standard deviation of b_j = sqrt(s^2 * [(X'X)^-1]_jj);
  R^2 = 1 - RSS / TSS with TSS centred when the model has an intercept,
  and uncentred (sum of y^2) when it has none.

Written by Claude (AI).
"""
import re
from decimal import Decimal, localcontext
from fractions import Fraction as F

DIGITS = 50

# The model of each linear-regression dataset, as its file states it.
# ("poly", degree, intercept) or ("columns", number_of_x_columns).
MODELS = {
    "Norris": ("poly", 1, True),
    "Pontius": ("poly", 2, True),
    "NoInt1": ("poly", 1, False),
    "NoInt2": ("poly", 1, False),
    "Filip": ("poly", 10, True),
    "Longley": ("columns", 6),
    "Wampler1": ("poly", 5, True),
    "Wampler2": ("poly", 5, True),
    "Wampler3": ("poly", 5, True),
    "Wampler4": ("poly", 5, True),
    "Wampler5": ("poly", 5, True),
}
UNIVARIATE = ["Lew", "Lottery", "Mavro", "Michelso", "NumAcc1", "NumAcc2",
              "NumAcc3", "NumAcc4", "PiDigits"]

NUMBER = r"[-+]?\d*\.?\d+(?:[EeDd][-+]?\d+)?"


def number(text):
    """A decimal string from the file as an exact fraction."""
    return F(text.replace("D", "E").replace("d", "e"))


def data_lines(text):
    """The data lines, from the range the file's header states."""
    lines = text.splitlines()
    match = re.search(r"^\s*Data\s*[:(]\s*lines\s+(\d+)\s+to\s+(\d+)", text, re.M)
    if not match:
        raise ValueError("no data line range in the header")
    first, last = int(match.group(1)), int(match.group(2))
    return [line for line in lines[first - 1:last] if line.strip()]


def parse_univariate(text):
    values = [number(line.split()[0]) for line in data_lines(text)]
    cert = {}
    for key, label in (("mean", r"ybar:"), ("standard_deviation", r"\bs:"),
                       ("lag1_autocorrelation", r"r\(1\):")):
        match = re.search(label + r"\s*(" + NUMBER + ")", text)
        cert[key] = match.group(1)
    return values, cert


def parse_regression(text):
    rows = [[number(v) for v in line.split()] for line in data_lines(text)]
    cert = {"coefficients": [], "coefficient_standard_deviations": []}
    for match in re.finditer(r"^\s*B(\d+)\s+(" + NUMBER + r")\s+(" + NUMBER + r")\s*$", text, re.M):
        cert["coefficients"].append(match.group(2))
        cert["coefficient_standard_deviations"].append(match.group(3))
    cert["residual_standard_deviation"] = re.search(
        r"Standard Deviation\s+(" + NUMBER + r")\s*$", text, re.M).group(1)
    cert["r_squared"] = re.search(r"R-Squared\s+(" + NUMBER + ")", text).group(1)
    return rows, cert


def sqrt(value):
    """Square root of a non-negative fraction as a 50-digit Decimal."""
    with localcontext() as ctx:
        ctx.prec = DIGITS + 10
        root = (Decimal(value.numerator) / Decimal(value.denominator)).sqrt()
        ctx.prec = DIGITS
        return +root


def to_decimal(value):
    with localcontext() as ctx:
        ctx.prec = DIGITS
        return Decimal(value.numerator) / Decimal(value.denominator)


def summary(values):
    n = len(values)
    mean = sum(values, F(0)) / n
    dev = [v - mean for v in values]
    ss = sum((d * d for d in dev), F(0))
    lag = sum((dev[i] * dev[i - 1] for i in range(1, n)), F(0))
    return {
        "mean": to_decimal(mean),
        "standard_deviation": sqrt(ss / (n - 1)),
        "lag1_autocorrelation": to_decimal(lag / ss),
    }


def design(rows, model):
    y = [row[0] for row in rows]
    if model[0] == "poly":
        _, degree, intercept = model
        start = 0 if intercept else 1
        x = [[row[1] ** k for k in range(start, degree + 1)] for row in rows]
    else:
        x = [[F(1)] + row[1:1 + model[1]] for row in rows]
    return x, y, (model[0] == "columns" or model[2])


def solve(matrix, columns):
    """Gauss-Jordan elimination on fractions; returns matrix^-1 applied to columns."""
    p = len(matrix)
    a = [list(matrix[i]) + [col[i] for col in columns] for i in range(p)]
    for c in range(p):
        pivot = next(r for r in range(c, p) if a[r][c] != 0)
        a[c], a[pivot] = a[pivot], a[c]
        inv = 1 / a[c][c]
        a[c] = [v * inv for v in a[c]]
        for r in range(p):
            if r != c and a[r][c] != 0:
                f = a[r][c]
                a[r] = [vr - f * vc for vr, vc in zip(a[r], a[c])]
    return [[a[i][p + k] for i in range(p)] for k in range(len(columns))]


def regression(rows, model):
    x, y, intercept = design(rows, model)
    n, p = len(x), len(x[0])
    xtx = [[sum((x[k][i] * x[k][j] for k in range(n)), F(0)) for j in range(p)] for i in range(p)]
    xty = [sum((x[k][i] * y[k] for k in range(n)), F(0)) for i in range(p)]
    unit = [[F(int(i == j)) for i in range(p)] for j in range(p)]
    solved = solve(xtx, [xty] + unit)
    b, inverse_columns = solved[0], solved[1:]
    fitted = [sum((x[k][i] * b[i] for i in range(p)), F(0)) for k in range(n)]
    rss = sum(((y[k] - fitted[k]) ** 2 for k in range(n)), F(0))
    if intercept:
        ybar = sum(y, F(0)) / n
        tss = sum(((v - ybar) ** 2 for v in y), F(0))
    else:
        tss = sum((v * v for v in y), F(0))
    s2 = rss / (n - p)
    return {
        "coefficients": [to_decimal(v) for v in b],
        "coefficient_standard_deviations": [sqrt(s2 * inverse_columns[j][j]) for j in range(p)],
        "residual_standard_deviation": sqrt(s2),
        "r_squared": to_decimal(1 - rss / tss),
    }


def agreement(certified, exact):
    """Digits of agreement (log relative error, LRE) of a certified value.

    Returns None when both are exactly zero."""
    c = Decimal(certified.replace("D", "E"))
    if exact == 0:
        return None if c == 0 else -float(abs(c).log10())
    with localcontext() as ctx:
        ctx.prec = DIGITS
        rel = abs(c - exact) / abs(exact)
        if rel == 0:
            return float(DIGITS)
        return float(-rel.log10())
