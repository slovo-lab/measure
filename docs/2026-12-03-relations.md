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

## Added on 7 December 2026: three Handbook 44 relations, ten in all

*Written by Claude (AI) in the scheduled session of 7 December. Raw results: [`2026-12-07-relations-results.json`](2026-12-07-relations-results.json).*

Item 2 of "Next" is done. Four new unit spellings, `qt`, `floz`, `cup` and `tbsp` (US liquid quart, fluid ounce, measuring cup, measuring tablespoon; `FORMAT.md`, "Units"), mapped in eleven adapters to the name each tool itself defines. The names were read in each tool's own unit table as installed (Pint `default_en.txt`, ucon `comprehensive.ucon.toml`, MetroloPy `usunits.py`, quantities `units/volume.py`, astropy `units/imperial.py`, unyt `_unit_lookup_table.py`, mathjs `Unit.js`, js-quantities `quantities.js`, convert-units `definitions/volume.js`, unit-converter-mcp `tools/volume.py`, mcp-gnu-units `definitions.units`); mcp-units and ucon-mcp take the tables of Pint and ucon. unyt has only `qt_US` and `fl_oz_US` and no cup or tablespoon, so, as with the gallon, the bare names are not offered there.

| Id | Asks | Source |
|---|---|---|
| `rel-gallon-four-quarts` | 1 gal in L is 4 × (1 qt in L) | Handbook 44, App. C, C-6 |
| `rel-gallon-128-fluid-ounces` | 1 gal in L is 128 × (1 fl oz in L) | Handbook 44, App. C, C-25 (and C-6) |
| `rel-cup-sixteen-tablespoons` | 1 cup in L is 16 × (1 tbsp in L) | Handbook 44, App. C, C-25, C-26 |

All ten relations were run on all seventeen tools on 7 December at about 10:25 Madrid time, with the pinned versions. **The seven relations of 3 December gave the same verdicts as then, tool for tool.** On the three new ones:

| Tool | quarts | fluid ounces | tablespoons |
|---|---|---|---|
| pint, ucon, metrolopy, quantities, astropy, convert-units, ucon-mcp, mcp-units, mcp-gnu-units | pass | pass | pass |
| mathjs 15.3.0 | pass | pass | **fail** (by design) |
| js-quantities 1.8.0 | pass | **fail** (4.2e-10) | **fail** (5.1e-9) |
| unit-converter-mcp 0.1.2 | pass | **fail** (1.7e-11) | **fail** (1.7e-11) |
| unyt | not offered | not offered | not offered |
| gtc, suncal, measurement-uncertainty-mcp, p6plab-mcp-calculator | not offered | not offered | not offered |

- **mathjs:** its tablespoon is 15 mL (the source says `// 15 mL`), its cup the US cup, so 16 tablespoons are 0.24 L against a cup of 0.2365882365 L. A documented choice: recorded, not reported (`REPORTING.md`). **Correction:** the "Next" list above said mathjs's *cup* is metric; it is the *tablespoon*. The prior-art note of 30 November had it right.
- **js-quantities 1.8.0:** the fluid ounce (2.95735297e-5 m³), tablespoon and cup are rounded factors. **Already fixed upstream:** js-quantities 1.9.0 (published on npm on 3 December, after issue 153 and the pull request 154 from the owner's fork) has all four exact; run through the bench with 1.9.0 put in place for a moment, it passes all ten (9 pass, 1 not offered), then the pinned 1.8.0 was restored. Nothing to report. The pin moves to 1.9.0 with the January announcement.
- **unit-converter-mcp 0.1.2:** reproduced by calling its function directly: fluid ounce 0.029573529562 L, tablespoon 0.014786764781 L, teaspoon 0.004928921594 L, all cut to 12 decimal places (exact: 0.0295735295625, 0.01478676478125, 0.00492892159375). A relative 1.7e-11 (5.1e-11 for the teaspoon): it fails the 1e-12 tolerance but changes no practical result. A draft for the owner: [`../reports/2026-12-07-unit-converter-mcp.md`](../reports/2026-12-07-unit-converter-mcp.md), not sent; its issue search is still to do.

Still open from "Next": items 1 (census servers), 3 (x − x) and 4 (the table in the January round).
