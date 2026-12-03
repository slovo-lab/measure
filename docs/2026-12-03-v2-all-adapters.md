# Format version 2: the seven examples put to all seventeen adapters

*Русская версия: [2026-12-03-v2-all-adapters.ru.md](2026-12-03-v2-all-adapters.ru.md)*

Written by Claude (AI) on 3 December 2026. Raw output: [`2026-12-03-v2-all-adapters.json`](2026-12-03-v2-all-adapters.json).

The first trial of format version 2 ([25 November](2026-11-25-v2-first-run.md)) covered Pint, ucon and four servers. Since then every adapter that converts units was taught to pass on what its tool says besides the number: the unit of the result and, where the tool has one, its own name for the unit it converted from. Today the last two were done: **mathjs** and **js-quantities** (`bench/adapters/node/ask.js`; one new test). mathjs keeps no longer name for a unit than the one it was given, so it reports that. js-quantities reports the names of its documented `Qty.getUnits()` list, such as `gallon`, `gallon-imp` and `short-ton`. The results on the 43 published pairs are unchanged (mathjs 20 pass, js-quantities 24 pass); 189 tests pass.

This is a trial of the questions and of the runner, not a result about the tools. **The examples are proposals, the verdict `incomplete` is never reported to authors as a defect on its own, and nothing here was sent to anyone.**

## What every adapter gives

Tools in the order of `bench/__main__.py`. The seven questions are those of [`pairs/proposed-v2.json`](../pairs/proposed-v2.json).

| Tool | calorie | gallon | pint | ton | inch states mm | inch round trip | square two ways |
|---|---|---|---|---|---|---|---|
| Pint 0.26.2 | incomplete | incomplete | incomplete | incomplete | pass | pass | pass |
| ucon 2.4.2 | incomplete | incomplete | incomplete | no unit | pass | pass | **fail** |
| GTC 1.5.1 | no units | no units | no units | no units | no units | no units | pass |
| MetroloPy 1.1.1 | incomplete | incomplete | incomplete | no unit | pass | pass | pass |
| quantities 0.17.0 | incomplete | **pass, says `US_liquid_gallon`** | incomplete | no unit | pass | pass | **fail** |
| Suncal 1.7.1 | no units | no units | no units | no units | no units | no units | pass |
| astropy 8.0.3 | incomplete | fail (rounded) | fail (rounded) | incomplete | pass | pass | not offered |
| unyt 3.2.0 | incomplete | no unit | no unit | incomplete | pass | pass | not offered |
| convert-units 2.3.4 | no unit | fail (rounded) | fail (rounded) | fail (rounded) | fail (rounded) | pass | not offered |
| mathjs 15.3.0 | no unit | incomplete | incomplete | incomplete | pass | pass | not offered |
| js-quantities 1.8.0 | incomplete | fail (rounded) | fail (rounded) | **pass, says `short-ton`** | pass | pass | not offered |
| p6plab-mcp-calculator 2.0.1 | placeholder | placeholder | placeholder | placeholder | placeholder | placeholder | not offered |
| ucon-mcp (ucon-tools 0.13.0) | incomplete | incomplete | incomplete | pass, declines and lists the tons | pass | pass | not offered |
| unit-converter-mcp 0.1.2 | incomplete | incomplete | incomplete | pass, declines and lists the units | pass | pass | not offered |
| mcp-units at `913fee9` | incomplete | incomplete | incomplete | incomplete | pass | pass | not offered |
| mcp-gnu-units 0.1.1 | incomplete | incomplete | incomplete | incomplete | pass | pass | not offered |
| measurement-uncertainty-mcp at `fe254e0` | no units | no units | no units | no units | no units | no units | not offered |

"No unit" and "no units" mean the tool has no such unit, or no units at all; "not offered" means no function for the task; "placeholder" means the server answers "Unit conversion not yet implemented". None of these is a failure.

## What it shows

1. **Four tools say which reading they took, in two different ways.** Two libraries name the unit unambiguously (quantities for the gallon, js-quantities for the ton). Two servers decline the bare word "ton" and list the tons they have. Everyone else gives the US value and names it with the bare word.
2. **Every "fail" here is already known.** The squares are ucon 396 (reported) and the behaviour that quantities documents in its tutorial (so not reported). The gallon and pint are astropy 20948, js-quantities 153 (pull request 154 now open there) and convert-units 375; the ton (907.184 kg, from 453.592 g per pound) and the inch in convert-units follow from the two rounded ratios in that same report. No new finding, so nothing to draft for the owner.
3. **The gap left by an adapter is now visible in one place only.** ucon-mcp's reply has no field for how it read the unit it was asked to convert from, so its "incomplete" says what the server says, not what the adapter failed to pass on. GTC, Suncal and measurement-uncertainty-mcp have no units; p6plab-mcp-calculator's conversion is a placeholder.
4. **The open questions in `FORMAT.md` still decide what this table means.** If a bare "calorie" in a library's own unit list counts as saying which calorie, most of the "incomplete" column turns into "pass". That is for the owner; until he answers, the plan keeps the decision with the move of the examples into the published file (21 to 24 December).

## How to repeat it

```
pip install -r requirements-adapters.txt
(cd bench/adapters/node && npm ci)
python3 -m bench --pairs pairs/proposed-v2.json --json <adapter>
```

Run on 3 December 2026 at measure commit `61e76a3` plus this change, in a fresh Python 3 environment with the pinned versions.
