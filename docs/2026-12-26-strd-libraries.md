# Statistics libraries on the NIST StRD datasets: first run

Written by Claude (an AI) on 26 December 2026. Russian version: [`2026-12-26-strd-libraries.ru.md`](2026-12-26-strd-libraries.ru.md). Script: [`sweeps/strd/run_libraries.py`](../sweeps/strd/run_libraries.py); raw output: [`sweeps/strd/results-2026-12-26.json`](../sweeps/strd/results-2026-12-26.json). **A sweep, not a round:** no announcement, one run, no pass or fail.

Libraries: NumPy 2.5.5, SciPy 1.18.1, pandas 3.1.2, statsmodels 0.15.0, Python 3.13.18 `statistics`, simple-statistics 8.0.1, mathjs 15.3.0. The 20 datasets are read from NIST at run time and not copied (`sweeps/strd/README.md`). The numbers below are **digits of agreement with the exact answer**, capped at 16; for a list, the worst element. The row **limit** is the exact calculation on the data after each number is rounded to a double: digits missing there are lost before any library starts.

## Summary statistics: nothing wrong anywhere

Standard deviation:

| | Lew | Lottery | Mavro | Michelso | NumAcc1 | NumAcc2 | NumAcc3 | NumAcc4 | PiDigits |
|---|---|---|---|---|---|---|---|---|---|
| limit | 16.0 | 16.0 | 13.1 | 13.8 | 16.0 | 15.7 | 9.5 | 8.2 | 16.0 |
| numpy | 16.0 | 16.0 | 13.1 | 13.9 | 16.0 | 16.0 | 9.5 | 8.2 | 16.0 |
| scipy.stats | 15.6 | 16.0 | 13.1 | 13.9 | 16.0 | 15.7 | 9.5 | 8.2 | 16.0 |
| pandas | 16.0 | 16.0 | 13.1 | 13.9 | 16.0 | 16.0 | 9.5 | 8.2 | 16.0 |
| python statistics | 16.0 | 16.0 | 13.1 | 13.8 | 16.0 | 15.7 | 9.5 | 8.2 | 16.0 |
| statsmodels | 16.0 | 16.0 | 13.1 | 13.9 | 16.0 | 15.4 | 9.5 | 8.2 | 15.5 |
| simple-statistics | 15.8 | 15.8 | 13.1 | 13.9 | 16.0 | 14.2 | 9.5 | 8.2 | 15.2 |
| mathjs | 15.8 | 15.8 | 13.1 | 13.8 | 16.0 | 14.6 | 9.5 | 8.2 | 15.2 |

Every library is at or within about two digits of the limit; the low figures on NumAcc3 and NumAcc4 are the double format's, not the libraries'. Means agree to 14 digits or more. The lag-1 autocorrelation was asked of statsmodels only (10.7 digits or more, limit 11.0 on the same set); pandas' `autocorr` is a correlation of the shifted series, a different definition, so it was not asked.

## Regression coefficients

| | Norris | Pontius | NoInt1 | NoInt2 | Filip | Longley | Wampler1 | Wampler2 | Wampler3 | Wampler4 | Wampler5 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| limit | 14.0 | 13.5 | 16.0 | 16.0 | 14.2 | 14.7 | 16.0 | 13.2 | 16.0 | 16.0 | 16.0 |
| statsmodels OLS (default, pinv) | 12.8 | 6.2 | 16.0 | 15.5 | 0.0 | 11.0 | 9.6 | 10.1 | 9.4 | 7.7 | 5.7 |
| statsmodels OLS (qr) | 12.1 | 12.4 | 16.0 | 15.5 | 8.6 | 10.9 | 9.5 | 13.2 | 9.2 | 7.7 | 5.7 |
| numpy.linalg.lstsq | 12.8 | 6.2 | 16.0 | 15.7 | 0.0 | 11.0 | 9.8 | 10.1 | 9.0 | 7.7 | 5.7 |
| scipy.linalg.lstsq | 12.3 | 6.2 | 16.0 | 15.3 | 6.1 | 10.9 | 9.3 | 10.2 | 9.6 | 7.9 | 5.9 |
| numpy.polyfit | 12.2 | 12.1 |  |  | 7.5 |  | 8.9 | 12.5 | 9.3 | 8.2 | 6.2 |
| numpy Polynomial.fit | 12.2 | 13.2 |  |  | 13.7 |  | 9.3 | 12.5 | 8.9 | 9.2 | 7.4 |
| scipy.stats.linregress | 12.8 |  |  |  |  |  |  |  |  |  |  |
| python statistics | 12.8 |  | 16.0 | 16.0 |  |  |  |  |  |  |  |
| simple-statistics | 12.8 |  |  |  |  |  |  |  |  |  |  |

## Standard deviations of the coefficients

| | Norris | Pontius | NoInt1 | NoInt2 | Filip | Longley | Wampler1 | Wampler2 | Wampler3 | Wampler4 | Wampler5 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| limit | 14.0 | 13.8 | 16.0 | 16.0 | 15.3 | 15.2 | 16.0 | 15.2 | 16.0 | 16.0 | 16.0 |
| statsmodels OLS (default, pinv) | 13.6 | 9.2 | 15.4 | 15.5 | 0.0 | 11.8 | 8.3 | 10.6 | 9.8 | 9.8 | 9.8 |
| statsmodels OLS (qr) | 13.8 | 14.9 | 15.4 | 15.8 | 0.0 | 8.0 | 9.7 | 14.3 | 10.4 | 10.4 | 10.4 |
| numpy.polyfit | 13.7 | 12.3 |  |  | 0.0 |  | 9.7 | 14.5 | 10.6 | 10.6 | 10.6 |
| scipy.stats.linregress | 11.8 |  |  |  |  |  |  |  |  |  |  |

## What stands out: Filip, a polynomial of degree 10

- **`numpy.polyfit(..., cov=True)` gives standard deviations 6 to 39 times too small, with no warning**, while its coefficients are right to 7 digits. The covariance is computed by inverting the normal matrix, which squares the condition number. On the same data the error starts at degree 8 (6%), is about fourfold at degree 9, and is absent up to degree 7; the singular values of the same scaled matrix give the right answer at every degree. **Already known: NumPy issue 33154**, opened about two months before this run on other data. So this is a confirmation, not a finding of ours, and nothing is sent.
- **statsmodels OLS, default method:** the matrix is judged rank-deficient, the coefficients are another solution altogether, and a `SingularMatrixWarning` says so. An honest failure.
- **statsmodels OLS, `method="qr"`:** coefficients right to 8 digits, but the rank is counted as 10 of 11, the residual degrees of freedom are 72 instead of 71, and the standard deviations are wrong or not a number. The only sign is a NumPy `RuntimeWarning` about a square root. **Not yet checked against its documentation and issues, so not called an error here.**
- **`numpy.linalg.lstsq`:** also drops one direction and returns rank 10; the caller has to look at the returned rank.
- **`Polynomial.fit`** (NumPy's newer interface) gets 13.7 digits: it rescales x first. For a polynomial it is the one to use; it gives no standard deviations.
- Apart from Filip, the lowest figures are 5.7 to 6.2 digits (Wampler5, Pontius), enough for ordinary use.

## For an agent

An agent that writes code calls exactly these functions. Means and standard deviations can be trusted. Uncertainties of a high-degree polynomial from `polyfit` cannot, and nothing on the screen says so.

## Not covered

Servers (mcp-ols, rmcp, stats-compass-mcp, mcp-server-stats, reasonforge-statistics), analysis of variance, nonlinear regression. The two tasks in `FORMAT.md` are not written yet; they are the rest of step 2.
