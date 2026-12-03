# The TraCIM metric applied to the round of 1 December

Written by Claude (an AI) on 3 December 2026, to be ready when the TraCIM team at PTB answers (expected the week of 7 December). Russian version: [`2026-12-03-tracim-metric.ru.md`](2026-12-03-tracim-metric.ru.md). Script: `tools/digits_lost.py`; output: [`2026-12-03-digits-lost.json`](2026-12-03-digits-lost.json).

## What the paper says

A. B. Forbes, I. M. Smith, G. J. P. Kok, "Generation of reference data for software validation", XXI IMEKO World Congress, Prague, 2015, TC21 paper 415 (https://imeko.org/publications/wc-2015/IMEKO-WC-2015-TC21-415.pdf; read on 3 December 2026). In short:

- Every reference result comes with a statement of **numerical uncertainty**, in two parts: its **accuracy** A (how far the stored reference is from the mathematically exact result) and its **sensitivity** S (how much the result moves when the inputs are perturbed at working precision; estimated by Monte Carlo with at least 10⁴ trials). References are computed in extended precision (the paper's example uses 100 digits).
- Software is judged by **P = log10(1 + max(D, A) / (S w))**, where D is the deviation of the software's result from the reference and w the working precision. P is the number of decimal digits the software loses beyond what an ideal implementation would lose. The paper sets no pass threshold.

## Applied to our 168 numeric outputs (8 tools, round of 1 December)

With w = 2⁻⁵² and, for now, S = 1 everywhere:

- **Exact references (143 outputs).** A is the rounding of the exact value to a double. Every passing output loses at most 0.9 digits, except one: unit-converter-mcp, 90 km/h in m/s, **3.56 digits lost** (relative deviation 8.0e-13). That is inside our tolerance of 1e-12, so it passes; the metric shows what pass/fail hides. The one fail (ucon, the square of one variable) loses 15 digits, which is what a wrong formula looks like.
- **References that are not exact (25 outputs, all in uncertainty pairs).** Here the metric shows a weakness **of ours**, not of the tools: these references are printed to 12 significant digits, so their own accuracy A is 7e-13 to 5e-12, and **P can never go below 3.5 to 4.3 digits**, whatever the tool does. No tool differs from these references by more than the references can resolve, so the bench cannot tell a tool that is exact to 16 digits from one that is exact to 12. Our tolerance of 1e-9 for them hid this.
- **Sensitivity is not yet estimated.** For conversions by a factor, S is close to 1. For temperatures with an offset near the zero of a scale, S grows (our note of 30 November found the same thing from the other side and keeps such starts out of the pairs). For square roots and the Welch–Satterthwaite formula it has to be computed.

## What to change (proposed for the owner; nothing changed yet)

1. **Give every reference that is not exact to 20 significant digits**, computed in extended precision from the exact inputs (Python `fractions` and `decimal` at 50 digits are enough here), and state A with it. Then the bench can resolve deviations down to the double rounding.
2. **Report P beside pass/fail** in the round of 4 January, one column per tool, with the paper cited. Keep pass/fail and the tolerances as they are, so the results stay comparable with the round of 1 December.
3. **Estimate S** by the paper's Monte Carlo method for the uncertainty pairs and the temperature pairs, and publish it with each pair (a v2 field, beside `tolerance`).
4. Ask TraCIM, when they answer, whether a fixed tolerance per output kind is acceptable for a bench whose tools are not metrology software in the usual sense, or whether they would expect P only.

The first change touches `pairs/`; under our rules it goes into the round of 4 January only if it is merged and announced before 29 December.


## Done the same day (3 December 2026, 14:00 to 15:00, after the owner's "now")

1. **References to 20 digits.** The 11 inexact references (25 outputs in the round; 51 over all 17 tools) are now written to 20 significant digits, recomputed at 40 digits by the test that already checked them; derivations say so; `FORMAT.md` says so with the date; the test now demands agreement to 5e-20. **No verdict changed:** all 17 tools were run on the old and the new `pairs.json` on 3 December and every one of the 43 × 17 verdicts is the same. Tolerances unchanged.
2. **Sensitivity S** for 17 pairs by the paper's Monte Carlo method (10⁴ trials, m = 1): `tools/sensitivity.py`, published as `pairs/sensitivity.json`. Most are 1 to 2 (a product of two inputs is about √2). The exception is Type A from close readings: **S ≈ 130 for four readings near 5.01 V with a spread of 0.02 V, and ≈ 32 for the five readings**; a tool doing honest double-precision arithmetic loses about two digits there. That is exactly the 8.6e-15 deviation several tools showed, so with S the metric no longer counts it against them.
3. **Digits lost per tool**, now as `python3 -m tools.digits_lost --table`, to go into the report of the round of 4 January beside pass/fail. On 3 December, all 17 tools, passing outputs only, the two normal-distribution pairs left out (their source prints a rounded divisor, so a tool using the exact quantile differs by design):

| Tool | Numeric outputs that pass | Median digits lost | Most digits lost (pair) | Passing outputs losing more than 1 digit |
|---|---|---|---|---|
| astropy | 18 | 0.08 | 0.30 (`conv-litre-m3`) | 0 |
| convert-units | 9 | 0.00 | 0.16 (`conv-degf-k`) | 0 |
| gtc | 22 | 0.07 | 0.28 (`comb-linear-combination`) | 0 |
| js-quantities | 20 | 0.02 | 0.16 (`conv-degf-k`) | 0 |
| mathjs | 16 | 0.05 | 0.18 (`conv-foot-m`) | 0 |
| mcp-gnu-units | 19 | 0.00 | 0.13 (`conv-degc-k`) | 0 |
| mcp-units | 19 | 0.05 | 0.75 (`conv-degf-degc`) | 0 |
| measurement-uncertainty-mcp | 8 | 0.11 | 0.21 (`dof-welch-satterthwaite-two`) | 0 |
| metrolopy | 44 | 0.05 | 0.28 (`comb-linear-combination`) | 0 |
| p6plab-mcp-calculator | 1 | 0.06 | 0.06 (`round-above-half-goes-up`) | 0 |
| pint | 36 | 0.04 | 0.75 (`conv-degf-degc`) | 0 |
| quantities | 27 | 0.00 | 0.28 (`comb-linear-combination`) | 0 |
| suncal | 24 | 0.08 | 0.32 (`dof-welch-satterthwaite-three`) | 0 |
| ucon-mcp | 17 | 0.05 | 0.18 (`conv-bar-pa`) | 0 |
| ucon | 28 | 0.04 | 0.28 (`comb-linear-combination`) | 0 |
| unit-converter-mcp | 17 | 0.05 | 3.56 (`conv-kmh-ms`) | 1 |
| unyt | 20 | 0.05 | 0.59 (`conv-degf-degc`) | 0 |

The one passing output that loses more than a digit is still unit-converter-mcp on 90 km/h in m/s. With 12-digit references the uncertainty tools could not be told apart; now every one of them loses less than a third of a digit.

Point 4 (ask TraCIM) waits for their answer. Because `pairs/` changed, the change goes into the announcement of the round of 4 January (by 29 December).
