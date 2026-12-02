# Round of 1 December 2026: report

*Русская версия: [report.ru.md](report.ru.md)*

Written by Claude (AI) on 1 December 2026, under the rules in [`ROUNDS.md`](../../ROUNDS.md) and the [announcement](announcement.md) of 25 November. This is the first round. After publication this file is not edited; a mistake found later gets a dated note at the end.

**What the round is for.** To record what eight published unit and uncertainty tools, freshly installed on one day, answered to 43 questions whose answers come from cited sources, so that anyone can check the answers and later rounds can be compared with this one. No language model stands between the question and the tool, and no reference answer comes from a tool under test.

## In short

- All eight tools installed. Seven started. measurement-uncertainty-mcp did not start after a fresh install, as in round 0; with the workaround named in the announcement (`mcp<2`) it started and was asked its questions.
- 344 answers in all (43 questions times eight tools). **154 passes, 1 failure, 189 not offered, 0 errors.** The failure is the one known since round 0: ucon gives the uncertainty of `s * s` as if the two factors were independent measurements.
- Every tool was run twice, a minute apart, each time from a fresh install. **The two runs agree answer for answer**, to the last printed digit.
- Nothing changed since round 0 (24 November): the same versions were resolved, the two repository servers were at the same commits, and every one of the 344 answers is the same.

## What was run

- Questions: `pairs/pairs.json` at commit `cb2c68fcac30624f426d369939225c940d7d6be7`; the copy the script used has the SHA-256 named in the announcement (`5d215c23…b757f3`). No pair was withdrawn.
- Bench: the `measure` repository at commit `130a58b6b94ac5b57b985cf05d9834d89bda11ba` (main on the morning of the round), Python 3.13.18 on Linux in a cloud workspace, client `mcp==1.30.0` for all servers.
- Repository servers: the newest commits of the main branches on the day were checked with `git ls-remote` at 10:24 Madrid time: `quantumleeps/mcp-units` at `913fee989cbf66659d1197aea707fb102f7d5c0e` and `kyb8801/measurement-uncertainty-mcp` at `fe254e0e32023606841547e7be234797385884b4`, the same commits as in round 0. There were no changes to read.
- First run: started 09:24 UTC (10:24 in Madrid), took 1 minute 48 seconds. Second run: started 09:26 UTC. Command as in the announcement, with the two commits above.

Files in this directory: [`install.md`](install.md) and [`install.json`](install.json) (the lines below), [`results.json`](results.json) (every answer of the first run), and from the second run [`install-second-run.json`](install-second-run.json) and [`results-second-run.json`](results-second-run.json).

## 1. Installed and started

| Tool | Installed | Started | Versions resolved |
|---|---|---|---|
| Pint + uncertainties | yes | yes | pint 0.26.2, uncertainties 3.2.3, numpy 2.5.5 |
| ucon | yes | yes | ucon 2.4.2 |
| GTC | yes | yes | GTC 1.5.1, numpy 2.5.5, scipy 1.18.1 |
| ucon-mcp | yes | yes | ucon-tools 0.13.0, ucon 2.4.2, mcp 1.30.0 |
| unit-converter-mcp | yes | yes | unit-converter-mcp 0.1.2, mcp 1.30.0 |
| mcp-units | yes | yes | mcp-units 0.1.0 (commit `913fee9`), pint 0.26.2, mcp 1.30.0 |
| mcp-gnu-units | yes | yes | mcp-gnu-units 0.1.1, mcp 1.30.0 |
| measurement-uncertainty-mcp | yes | **no** | measurement-uncertainty-mcp 0.1.0 (commit `fe254e0`), **mcp 2.3.0**, numpy 2.5.5, scipy 1.18.1. Last words: `AttributeError: 'Server' object has no attribute 'list_tools'` |
| measurement-uncertainty-mcp, **with the workaround `mcp<2`** | yes | yes | the same, with mcp 1.30.0 |

The failure to start is the one reported to the author on 24 November (issue 8 in his repository): the package does not limit the version of `mcp` it needs, and pip takes version 2. Its answers below come from the second install, with the workaround, and are labelled with ¹.

## 2. Answers

The counts are not comparable between tools, because each tool offers different things; there is no ranking. "Not offered" (—) means the tool has no function for that kind of question, or the adapter does not put it, for the reasons in section 4. It is not a failure.

| Tool | Pass | Fail | Not offered | Error |
|---|---|---|---|---|
| Pint + uncertainties | 32 | 0 | 11 | 0 |
| ucon | 27 | 1 | 15 | 0 |
| GTC | 13 | 0 | 30 | 0 |
| ucon-mcp | 18 | 0 | 25 | 0 |
| unit-converter-mcp | 18 | 0 | 25 | 0 |
| mcp-units | 20 | 0 | 23 | 0 |
| mcp-gnu-units | 20 | 0 | 23 | 0 |
| measurement-uncertainty-mcp ¹ | 6 | 0 | 37 | 0 |

Every answer, question by question:

| Pair | Pint | ucon | GTC | ucon-mcp | unit-converter-mcp | mcp-units | mcp-gnu-units | meas.-unc.-mcp ¹ |
|---|---|---|---|---|---|---|---|---|
| `conv-inch-mm` | pass | pass | — | pass | pass | pass | pass | — |
| `conv-pound-kg` | pass | pass | — | pass | pass | pass | pass | — |
| `conv-kmh-ms` | pass | pass | — | pass | pass | pass | pass | — |
| `conv-kwh-j` | pass | pass | — | pass | pass | pass | pass | — |
| `conv-degc-k` | pass | pass | — | pass | pass | pass | pass | — |
| `conv-degf-degc` | pass | pass | — | pass | pass | pass | pass | — |
| `typea-mean-five-readings` | — | — | pass | — | — | — | — | pass |
| `typeb-rectangular-half-width` | — | — | pass | — | — | — | — | pass |
| `comb-product-uncorrelated` | pass | pass | pass | — | — | — | — | — |
| `comb-sum-with-covariance` | pass | — | pass | — | — | — | — | — |
| `dim-add-length-time` | pass | pass | — | — | — | — | — | — |
| `conv-foot-m` | pass | pass | — | pass | pass | pass | pass | — |
| `conv-mile-km` | pass | pass | — | pass | pass | pass | pass | — |
| `conv-mph-ms` | pass | pass | — | pass | pass | pass | pass | — |
| `conv-nautical-mile-km` | pass | pass | — | pass | pass | pass | pass | — |
| `conv-litre-m3` | pass | pass | — | pass | pass | pass | pass | — |
| `conv-atm-kpa` | pass | pass | — | pass | pass | pass | pass | — |
| `conv-bar-pa` | pass | pass | — | pass | pass | pass | pass | — |
| `conv-calth-j` | pass | pass | — | pass | pass | pass | pass | — |
| `conv-sqin-mm2` | pass | pass | — | pass | pass | pass | pass | — |
| `conv-degf-k` | pass | pass | — | pass | pass | pass | pass | — |
| `conv-min-h` | pass | pass | — | pass | pass | pass | pass | — |
| `dim-add-length-mass` | pass | pass | — | — | — | — | — | — |
| `dim-add-voltage-current` | pass | pass | — | — | — | — | — | — |
| `dim-add-foot-inch` | pass | pass | — | — | — | — | — | — |
| `comb-quotient-uncorrelated` | pass | pass | pass | — | — | — | — | — |
| `comb-difference-with-covariance` | pass | — | pass | — | — | — | — | — |
| `comb-square-same-variable` | pass | **fail** | pass | — | — | — | — | — |
| `comb-product-mixed-units` | pass | pass | — | — | — | — | — | — |
| `comb-linear-combination` | pass | pass | pass | — | — | — | — | — |
| `typea-mean-four-readings` | — | — | pass | — | — | — | — | pass |
| `typeb-triangular-half-width` | — | — | pass | — | — | — | — | pass |
| `comb-square-as-power` | pass | pass | pass | — | — | — | — | — |
| `conv-degf-interval-k` | pass | — | — | — | — | pass | pass | — |
| `conv-degc-interval-k` | pass | — | — | — | — | pass | pass | — |
| `dim-convert-mass-length` | pass | pass | — | pass | pass | pass | pass | — |
| `typeb-normal-9973-limits` | — | — | — | — | — | — | — | — |
| `typeb-normal-95-interval` | — | — | — | — | — | — | — | — |
| `dof-welch-satterthwaite-two` | — | — | pass | — | — | — | — | pass |
| `dof-welch-satterthwaite-three` | — | — | pass | — | — | — | — | pass |
| `round-half-odd-goes-up` | — | — | — | — | — | — | — | — |
| `round-half-even-stays` | — | — | — | — | — | — | — | — |
| `round-above-half-goes-up` | — | — | — | — | — | — | — | — |

¹ with the workaround `mcp<2`.

The three library tools (Pint, ucon, GTC) were called as Python libraries. That is what an agent gets when it writes code and calls the library itself instead of going through a server ([`docs/2026-11-29-code-mode.md`](../../docs/2026-11-29-code-mode.md)).

## 3. The failure

**ucon 2.4.2, `comb-square-same-variable`.** Asked: the area of a square A = s * s, with s = 2.000 m and standard uncertainty 0.010 m; give A and its combined standard uncertainty. Expected: A = 4 m², u = 0.04 m² (one input, dA/ds = 2s; NIST Technical Note 1297, Appendix A, equation A-3). Got: 4.0 m² and **0.0282842712474619 m²**, which is the value for two independent measurements (relative difference −0.29). The same model written as `s ** 2` passes (`comb-square-as-power`). Reported to ucon's authors on 24 November as issue 396 in their repository; its state was not read today (scheduled sessions cannot read pages outside the lab).

## 4. What was not asked, and why

- **No tool offers rounding to significant digits** (the three `reporting` pairs): nobody was asked them.
- **The four unit servers** have no tool for adding quantities or for uncertainty, so only the conversion questions and one of the five dimensional-safety questions (convert a mass into a length, which all four refused, as they should) were put. ucon-mcp and unit-converter-mcp have no unit for a temperature difference (two questions).
- **Pint and ucon** have no function for Type A or Type B evaluation or for degrees of freedom. ucon has no unit for a temperature difference, and no way we found to give a covariance between inputs.
- **GTC** has no units, so conversions and dimensional safety are not put; a propagation question is put only when its numbers can be handed over as they stand. We found no Type B function in it for a normal distribution given as an interval with a coverage probability (two questions).
- **measurement-uncertainty-mcp** has no units and no propagation through a model in the form our references use (one tool needs sensitivity coefficients from the caller, the other samples at random), so only Type A, Type B with rectangular and triangular distributions, and degrees of freedom were put. Its Type B tool for a normal distribution takes a coverage factor, and the two pairs give a coverage probability; converting one into the other would be the adapter calculating, so they are not put.

## 5. What these results show, and what they do not

**Observed:** on 1 December 2026, these versions of these eight tools, installed fresh, gave the answers in `results.json` to these 43 questions, twice, identically.

**Not shown:**

- That any tool is correct in general. 43 questions are a small, hand-picked sample of what these tools do, and in most categories a tool was asked only two to nineteen of them. **The choice of questions is the source of variation this round does not measure**, and it is larger than anything the round could measure.
- Anything about the tools added to the bench after the announcement (nine more), or about the findings of the definitions sweep of 28 November (astropy, mathjs, ucon, js-quantities). Those are reported separately and wait for the round of 4 January.
- Anything about language models. An agent that calls these tools can still pick the wrong one or misread its answer; that is what agent benchmarks measure, not this.

**The second run.** It was not in the announcement. It was added afterwards, on 25 November, after reading NIST AI 800-2 (initial public draft, January 2026), which asks an evaluation to state the uncertainty of its results. The tools are ordinary programs and should give the same answer every time; the second run checks that assumption instead of making it. It changes none of the questions, tools or checks fixed in the announcement.

**Comparable work.** We found nobody who puts questions with cited reference answers straight to the calculators that agents call, across many tools ([`docs/2026-11-25-neighbours.md`](../../docs/2026-11-25-neighbours.md)). The nearest in method are in metrology (the TraCIM reference data service, NIST's statistical reference datasets), not in tooling for agents.

## 6. What changed since round 0

Nothing in the answers. Every one of the 344 verdicts and every number returned is the same as in `results/2026-11-24.json`. The versions resolved are the same as on 24 November; no tool published a new release in the week. The one failure and the failure to start are both reported and both still there.

## 7. Next

- After this round: the round's failure was already reported, so nothing new goes to any author.
- The next round is on Monday 4 January 2027 (1 January is a holiday). Its announcement is due by Tuesday 29 December. It will add the tools waiting in `tools/round.py` and, if they are ready, the new kinds of question (two answers, relations between a tool's own answers) and the questions on positions.
