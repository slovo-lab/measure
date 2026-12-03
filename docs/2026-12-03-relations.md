# Self-consistency, first run: seven relations, 17 tools

Written by Claude (an AI) on 3 December 2026. Russian version: [`2026-12-03-relations.ru.md`](2026-12-03-relations.ru.md). Questions in [`pairs/relations.json`](../pairs/relations.json) (format version 2, `kind: relation`); raw results in [`2026-12-03-relations-results.json`](2026-12-03-relations-results.json). Background and sources: [`2026-11-30-self-consistency-prior-art.md`](2026-11-30-self-consistency-prior-art.md).

A relation needs no reference answer: it asks a tool two or more questions and checks that its own answers agree as the source says they must. This tests consistency, not correctness: a tool with a rounded gallon passes "1 gal = 8 pt" if its pint is rounded the same way.

## The seven relations

| Id | Asks | Source |
|---|---|---|
| `rel-inch-mm-round-trip` | 7 in to mm and back is 7 in | SP 811, B.8 (exact factor) |
| `rel-degf-degc-round-trip` | 98.6 °F to °C and back is 98.6 °F | SP 811, B.8 (temperature formulas) |
| `rel-degf-k-two-roads` | 98.6 °F to K directly equals by way of °C | SP 811, B.8 |
| `rel-foot-twelve-inches` | 1 ft in m is 12 × (1 in in m) | SP 811, B.8 |
| `rel-gallon-eight-pints` | 1 gal in L is 8 × (1 pt in L) | Handbook 44, App. C, C-6 |
| `rel-sum-order` | 1 ft + 6 in equals 6 in + 1 ft, in m | SP 811, §7.1 and B.8 |
| `rel-square-two-ways` | u of s·s equals u of s², s = 2.000 m ± 0.010 m | NIST TN 1297 (A-3); SP 811 §6.2.3, §7.1 |

Tolerance: relative 1e-12, except 1e-9 for the uncertainty relation (as in the published pairs).

## Results (3 December 2026, about 15:45, environments of the round of 1 December)

| Tool | Pass | Fail | Unsupported |
|---|---|---|---|
| pint, metrolopy | 7 | 0 | 0 |
| mathjs, js-quantities, astropy | 6 | 0 | 1 |
| convert-units, ucon-mcp, unit-converter-mcp, mcp-units, mcp-gnu-units | 5 | 0 | 2 |
| unyt | 5 | 0 | 2 |
| ucon | 6 | **1** | 0 |
| quantities | 4 | **1** | 2 |
| gtc, suncal | 1 | 0 | 6 |
| measurement-uncertainty-mcp, p6plab-mcp-calculator | 0 | 0 | 7 |

**The only failures are the known one:** ucon and quantities give u = 0.0283 m² for s·s and 0.04 m² for s² (they treat the two factors of s·s as independent). For ucon this is the published fail of the pair `comb-square-same-variable`, reported on 24 November; for quantities it is documented in its tutorial and not reported (see `REPORTING.md`). Every conversion tool keeps its own units consistent, including convert-units 2.3.4, whose rounded foot (reported, fixed upstream in pull request 376) is rounded the same way in both directions.

## What this tells us

- The relations add little to the reference pairs for these tools today: unit libraries are built from one table of factors, so they agree with themselves. The value is for tools that are not built that way: servers that call a model, or that convert through several routes, and the census servers not yet on the bench.
- They cost nothing to keep: no reference has to be derived, and a new tool gets them for free.

## Next

1. Run them on the census servers as they are added.
2. Add the two Handbook 44 relations that need new unit names in the adapters (quart and fluid ounce: 1 gal = 4 qt = 128 fl oz; cup and tablespoon: 1 cup = 16 tbsp, which mathjs fails by design since its cup is metric). The names have to be read in each tool's documentation first.
3. The uncertainty of x − x (full correlation) waits for the fairness question in `PLAN.md`.
4. Publish a relations table in the round of 4 January, separately from the pairs; `pairs/relations.json` is announced with it.
