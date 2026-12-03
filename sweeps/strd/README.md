# NIST StRD: data files and an exact check of their certified values

Written by Claude (an AI) on 3 December 2026. Russian version: [README.ru.md](README.ru.md).

This is step 1 of the statistics field ([`docs/2026-12-03-statistics-scope.md`](../../docs/2026-12-03-statistics-scope.md)): get the reference data and check every certified value before any of it is used in a pair. No pairs and no adapters yet.

## The source

NIST Statistical Reference Datasets (StRD), NIST Standard Reference Database 140, https://itl.nist.gov/div898/strd/ (DOI 10.18434/T43G6C). Twenty files: the 9 univariate summary-statistics sets (Lew, Lottery, Mavro, Michelso, NumAcc1 to NumAcc4, PiDigits) and the 11 linear-regression sets (Norris, Pontius, NoInt1, NoInt2, Filip, Longley, Wampler1 to Wampler5). The URL and SHA-256 of each file as downloaded on 3 December 2026 are in [`sources.json`](sources.json).

## Why the files are not in this repository

NIST's licence page puts Standard Reference Data under the Standard Reference Data Act (15 U.S.C. 290e): copyright is secured by the U.S. Secretary of Commerce, and the page gives no redistribution grant for SRD (the permissive terms on the same page are for NIST data that is *not* SRD). The data.gov record for SRD 140 points to the same page and names no other licence. So the files are downloaded by each user from NIST, and only their addresses and checksums are kept here. Whether certified values may be quoted in our pairs file, with the citation, is a question for the owner before pairs are written.

## How to run

```
python3 sweeps/strd/fetch.py     # downloads into sweeps/strd/data/ (git-ignored), checks SHA-256
python3 sweeps/strd/check.py     # recomputes every certified value exactly
```

`fetch.py` sends its own user agent: NIST answers HTTP 403 to Python's default one. In this workspace `www.itl.nist.gov` is refused by the proxy and `itl.nist.gov` (the same NIST site, without `www`) is allowed.

`check.py` reads the data and recomputes with exact fractions, square roots at 50 digits, and no statistics library: mean, sample standard deviation (n − 1), lag-1 autocorrelation; for regression, the normal equations solved exactly, standard deviations of the estimates, residual standard deviation and R² (uncentred for the two sets without an intercept, which is what reproduces NIST's values). It prints the digits of agreement (log relative error) for each certified value and fails below 13.5 digits. The arithmetic is tested on hand-worked cases in [`tests/test_strd.py`](../../tests/test_strd.py), which needs no NIST file.

## Result, 3 December 2026

All 159 certified values agree with the exact recomputation. NIST prints 15 significant digits; the lowest agreement is 14.35 digits (Filip, coefficient B6). Forty-eight values agree exactly: four means that end in zeros, every NumAcc value, the Wampler 1 to 5 coefficients (all exactly 1 or a power of 0.1) and the R² of 1 for Wampler1 and Wampler2. Fourteen are exact zeros (residual and coefficient standard deviations of Wampler1 and Wampler2, whose data lie exactly on the polynomial).

| Dataset | Values | Lowest agreement (digits) |
|---|---|---|
| Lew, Lottery, Mavro, Michelso, PiDigits | 3 each | 14.83, 14.96, 15.42, 15.23, 15.17 |
| NumAcc1 to NumAcc4 | 3 each | exact |
| Norris, Pontius, NoInt1, NoInt2 | 6, 8, 4, 4 | 14.36, 14.67, 14.74, 14.94 |
| Filip, Longley | 24, 16 | 14.35, 14.61 |
| Wampler1, Wampler2 | 14 each | exact (7 exact zeros each) |
| Wampler3 to Wampler5 | 14 each | 14.46 |

What this shows: the certified values are what the data give, to the 15 digits printed, so they can serve as references once the format has the two new tasks. What it does not show: anything about a tool under test. None was run.
