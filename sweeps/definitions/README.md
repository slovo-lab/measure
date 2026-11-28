# Sweep: every exactly defined unit, every library

*Русская версия: [README.ru.md](README.ru.md)*

Started 28 November 2026 at the lab owner's request, as the first of three extensions of the tests (this sweep, then self-consistency, then positions). Written by Claude (AI). Not part of any round yet.

## Why

Five of the eight real findings of Measure's first week were the same kind of fault: a unit stored as a rounded number where its definition is exact (the gallon in astropy and js-quantities, the inch and the pound in convert-units, the pound in one server, rounding in another). One question per unit finds these one at a time. This sweep asks every library about every unit whose value is exact by definition, at once.

## The reference

[`reference.py`](reference.py): 57 units of length, area, volume, mass, force, pressure, energy, power, speed and time. Each value is computed with exact fractions from a printed definition: the inch is 2.54 cm, the pound 453.592 37 g, the US gallon 231 cubic inches, the imperial gallon 4.546 09 L, standard gravity 9.806 65 m/s², and the customary relations between units (12 inches a foot, 16 ounces a pound, and so on). Sources: NIST SP 811 (2008), Appendix B.8, and NIST Handbook 44 (2026), Appendix C; the place of each relation is written next to it. `python reference.py` checks every value against the factor NIST prints for the same unit: **57 of 57 agree** (exactly where NIST marks the factor exact, to the printed seven digits otherwise). Works of NIST employees are not subject to copyright in the United States; only single figures are used, with their source.

Units left out on purpose, because the word has more than one meaning in use and needs the format's "say which" rule: acre and fathom (US survey foot or international), British thermal unit (several definitions), torr, ton without a qualifier, metric horsepower.

## How a library is asked

[`candidates.py`](candidates.py) lists names to try for each unit, most explicit first (`US_liquid_gallon` before `gallon`). The first name the library accepts is used, and the library converts one such unit to SI itself ([`sweep_python.py`](sweep_python.py), [`sweep_node.js`](sweep_node.js)). The sweep does no arithmetic except the relative difference from the exact value. Tolerance: 1e-12 relative.

A name the library accepts is only a candidate. **Before a difference is called a finding, the library's own definition of that name is read**, because a library's "tablespoon" or "t" may be a different unit with the same word. Raw results: [`results-2026-11-28.json`](results-2026-11-28.json).

## Results of 28 November 2026

| Library | Units found under the names tried | Differ by more than 1e-12 | Of those, real findings |
|---|---|---|---|
| Pint 0.26.2 | 57 | 0 | 0 |
| quantities 0.17.0 | 57 | 0 | 0 |
| unyt 3.2.0 | 37 | 0 | 0 |
| ucon 2.4.2 | 53 | 2 | 2 |
| js-quantities 1.8.0 | 49 | 14 | 14 (7 already reported) |
| mathjs 15.3.0 | 46 | 5 | 2 |
| astropy 8.0.3 | 33 | 10 | 10 (7 already reported) |
| MetroloPy 1.1.1 | 29 | 1 | 0 |
| convert-units 2.3.4 | 31 | 24 | 23 already reported, 1 not a fault |

"Found" depends on the names tried; a library with fewer is not poorer, its names are different. Widening the names is the next step.

### New findings (each read in the library's own code)

| Library | Unit | Library's value | Exact | Relative | Cause, as read in the code |
|---|---|---|---|---|---|
| astropy | pound-force | 4.448221676586 N | 4.448221615261 N | +1.4e-8 | `lbf` is defined as slug·ft/s², and the slug as 32.174049 lb, a rounded figure (exact: 9.806 65 / 0.3048 = 32.17404855… lb). `psi` and `kip` inherit it. |
| astropy | horsepower | 745.69987136 W | 745.69987158 W (550 ft·lbf/s) | −3.0e-10 | Defined as W / 0.00134102209, a rounded reciprocal; and its documentation string says "Electrical horsepower" while the value is the mechanical one. |
| ucon | horsepower | 745.7 W | 745.69987158 W | +1.7e-7 | Stored as 745.7. |
| ucon | troy ounce | 31.1035 g | 31.1034768 g | +7.5e-7 | Stored as 0.0311035 kg. |
| mathjs | psi | 6894.75729276459 Pa | 6894.757293168362 Pa | −5.9e-11 | Stored rounded, while its `lbf` is exact. |
| mathjs | horsepower | 745.6998715386 W | 745.6998715822702 W | −5.9e-11 | Stored rounded. |
| js-quantities | pound-force | 4.448222 N | 4.4482216152605 N | +8.6e-8 | Stored to 7 digits; `psi` (6894.76, +3.9e-7) and foot-pound-force follow. |
| js-quantities | bushel, ounce, knot, horsepower | | | 5e-8 to 6e-10 | Stored rounded (0.035239072, 0.0283495231, 0.514444444, 745.699872). |

### Differences that are not faults

- **mathjs: teaspoon 5 mL and tablespoon 15 mL**, marked so in its code; metric spoons, not US ones (4.93 and 14.79 mL). But its `cup` is the US cup, so in mathjs one cup is not sixteen tablespoons. Not a definition fault; a question for the self-consistency check (next extension).
- **convert-units: `t` is the short ton** (907 kg), described in its own unit list as "Tons (imperial)"; the metric tonne is `mt`. Documented, so not reported. Worth knowing: `t` is the SI symbol for the tonne, so an agent writing "2 t" gets 1814 kg.
- **MetroloPy and mathjs: `ct` is read as centitonne** (prefix c on t), not carat; the sweep's name list was wrong for them. Not a fault of either.

Nothing has been sent to anyone. Reports for the new findings are prepared in [`../../reports/2026-11-28-definitions-sweep.md`](../../reports/2026-11-28-definitions-sweep.md) and wait for the owner's yes, one by one.

## Not done yet

GNU units (through the mcp-gnu-units server) was not swept: the `units` program is not installed in this workspace today. The five other servers take fixed lists of unit names and need a sweep of their own.
