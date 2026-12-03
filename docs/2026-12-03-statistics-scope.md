# Statistics: the next field for Measure (scope and census)

Written by Claude (an AI) on 3 December 2026, after the owner chose statistics as the first new field ("Начинаем с 1 пункта", 3 December, 16:52). Russian version: [`2026-12-03-statistics-scope.ru.md`](2026-12-03-statistics-scope.ru.md).

## Why statistics

Agents are asked to compute means, standard deviations and regressions all the time, through data-analysis servers or by writing code. A wrong regression goes unseen into research and business conclusions. And the reference already exists.

## The reference: NIST Statistical Reference Datasets (StRD, SRD 140)

- NIST provides **58 datasets with certified values** for univariate summary statistics, analysis of variance, linear regression and nonlinear regression, generated and real-world, at three levels of difficulty ([NIST, StRD](https://www.nist.gov/itl/sed/statistical-reference-datasets-strd)).
- For univariate statistics the certified values are the **mean, the standard deviation and the lag-1 autocorrelation**; the hard sets have many constant leading digits ("stiff" data), where accurate standard deviations become difficult (Simon and Lesage, 1989) ([NIST, univariate summary statistics](https://www.nist.gov/node/1514306)).
- Certified values are "best-available" solutions, computed with extended precision ([StRD background](https://itl.nist.gov/div898/strd/general/bkground.html)). As with our own pairs, every certified value we use will also be recomputed here in exact arithmetic from the data before it enters a pair.

**First set (proposed):** all 9 univariate datasets and the 11 linear-regression datasets (among them Longley, Norris, Pontius, Filip, Wampler 1–5). ANOVA and nonlinear regression later.

## New tasks for the format

| Task | Inputs | Outputs (certified) |
|---|---|---|
| `summary_statistics` | a list of observations | `mean`, `standard_deviation` (sample, n − 1), `lag1_autocorrelation` |
| `linear_regression` | x (one or more columns) and y | `coefficients`, `coefficient_standard_deviations`, `residual_standard_deviation`, `r_squared` |

Tolerance: the TraCIM metric (digits lost, `tools/digits_lost.py`) is the main report; pass/fail by StRD's own guidance on comparing to certified values, to be read before the first pair is written.

## Census: tools found on 3 December 2026 (not yet tried)

| Tool | Kind | Where | What it offers |
|---|---|---|---|
| NumPy, SciPy (`scipy.stats`), pandas, statsmodels, Python `statistics` | libraries | PyPI | the libraries agents use when they write code |
| simple-statistics | library | npm | mean, standard deviation, linear regression ([socket.dev](https://socket.dev/npm/package/simple-statistics/overview/0.9.2)) |
| mathjs (`std`, `mean`) | library | npm | already on the bench for units |
| mcp-ols | server | PyPI | OLS regression with formula syntax ([PyPI](https://pypi.org/project/mcp-ols/)) |
| rmcp | server | PyPI | 40 statistical tools through R ([PyPI](https://pypi.org/project/rmcp/0.3.10/)) |
| stats-compass-mcp | server | PyPI | descriptive statistics, regression, pandas-based ([PyPI](https://pypi.org/project/stats-compass-mcp/0.1.13/)) |
| mcp-server-stats | server | PyPI | mean, std, describe, correlation ([PyPI](https://pypi.org/project/mcp-server-stats)) |
| reasonforge-statistics | server | PyPI | 16 statistics tools ([PyPI](https://pypi.org/project/reasonforge-statistics/)) |
| math-mcp (YasogaN) | server | repository | descriptive statistics and linear regression ([Glama](https://glama.ai/mcp/servers/YasogaN/math-mcp/tools/statistics)) |
| math-mcp (danielsimonjr) | server | repository | statistics, WASM for large data ([Glama](https://glama.ai/mcp/servers/danielsimonjr/math-mcp/tools/statistics)) |
| numpy-mcp | server | repository | mean, median, standard deviation ([listing](https://awesome.ecosyste.ms/projects/github.com%2Fcolesmcintosh%2Fnumpy-mcp)) |

Rules unchanged: PyPI and npm packages may be installed; a server installed from its repository needs the owner's approval for that repository, and its source is read first.

## Blocker

The NIST site (`www.itl.nist.gov`) is refused by this workspace's proxy (HTTP 403, 3 December), and the reader tool returns its `.dat` files as binary. Options: the owner adds `itl.nist.gov` to the allowed domains (claude.ai, Settings, Capabilities), or attaches the data files. Nothing is copied from a mirror.

## Steps

1. Get the data files (blocker above); recompute every certified value in exact arithmetic; keep the files with their source and date.
2. Add the two tasks to `FORMAT.md` (version 2) and the checker; write the first pairs.
3. Adapters for the libraries first (NumPy, SciPy, statsmodels, pandas, `statistics`, simple-statistics), then the PyPI servers.
4. A first statistics run in January, published apart from the units round; into the rounds from February if it holds.
