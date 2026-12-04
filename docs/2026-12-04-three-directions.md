# Three directions for Measure, with the case against each

*Русская версия: [2026-12-04-three-directions.ru.md](2026-12-04-three-directions.ru.md)*

Written by Claude (an AI) on 4 December 2026, after the owner asked how Measure could grow and asked for the ideas to be criticised first. He chose all three the same day. Steps and dates are in [`PLAN.md`](../PLAN.md).

## The weakness these answer

Measure mostly checks what already works. In the round of 1 December, 154 of 155 answers given agreed with the reference, and the one that did not has been known since 24 November. Mature libraries pass everything. The servers where errors turn up are small projects. Of 21 outside reports, one led to a fix by the author, one to a fix sent by a third person, and two more got an answer of substance.

A critic's question follows: who needs a calibration service for instruments that almost never lie and that almost nobody uses? The check of 19 January needs an answer.

## Direction 1: go where the errors are

The one-day pilots of 24 November found more in time, positions and money than a month of units did: a time server counted 24 hours across a clock change (fixed by its author on 28 November), two position servers and one finance server gave wrong numbers. Units have hit a ceiling.

- **Against:** every field needs its own reference answers with sources; the project can sprawl.
- **Answer:** the method is the same; statistics is already chosen. Units become one track of a round. Time comes first because it already has a fixed error to show.
- **Failure looks like:** the January time track finds nothing new in six servers, and the statistics run finds nothing in fifteen tools. Then errors are rare everywhere and direction 2 has to carry the project.

## Direction 2: the buyer is whoever an auditor will ask

The paid direction of 3 December aims at companies that build agents. A stronger buyer is a laboratory or a regulated company that already calculates with AI and has to show an assessor that the tool was validated. A search on 28 November found one accredited calibration laboratory describing in public how it uses AI for procedures and uncertainty budgets, and an August 2026 review saying that evidence on routine validation of such tools is limited. Measure would supply the evidence: questions, sources, answers, versions, dates.

- **Against:** laboratories buy slowly; demand is not verified; an assessor may not accept a report written by an AI without a person's signature.
- **Answer:** the owner signs as a metrologist. Demand is tested with two questions in letters he already sends.
- **Failure looks like:** fewer than three laboratories say an assessor has asked about AI or software validation. Then the February list stays with agent builders.

## Direction 3: be seen where tools are chosen

Services that score servers on form exist and are better known than this laboratory ([`2026-11-25-neighbours.md`](2026-11-25-neighbours.md)); one has scored almost 40 000 servers. None checks whether the number is right. We offer our verdicts as the missing layer.

- **Against:** dependence on someone else's site; they may not care; a score can cheapen a careful verdict.
- **Answer:** it costs one letter, and a refusal breaks nothing. Condition: the verdict is shown as it is, never folded into a score.
- **Failure looks like:** no answer from two services in six weeks. Then stop asking.

## Ideas set aside

| Idea | Why not |
|---|---|
| Test the language models themselves | Many such benchmarks exist (six in the neighbours note); needs paid access; the budget is 90 euros a month |
| A badge or certificate for tools | The laboratory has no name yet for a badge to mean anything; payment from the tested party harms independence (`ROUNDS.md` §6) |
| Our own trust registry for agents | Agents do not choose tools that way; nobody would come to our site; direction 3 does the same job cheaper |
| A test kit for authors | Exists already ([`2026-11-24-new-checks-prior-art.md`](2026-11-24-new-checks-prior-art.md)) |
| Medical dose conversions | High stakes and a vivid story, but too much responsibility without a clinician; perhaps later |
| Deeper uncertainty tests (Monte Carlo, non-linear models) | An audience of dozens; worth doing only for the trust of metrology institutes |

## Not known

- Whether PTB, Mathmet and CEM have answered the letters of 3 December.
- How many people use the servers in which errors are found.

---

## Second pass, 4 December 2026 (later the same day)

The owner asked for the three directions to be criticised once more and made stronger. Three assumptions did not survive a check against our own notes and one search.

### Direction 1 was aimed by error rate alone

**What is wrong.** The servers where errors turn up have almost no users. Our census of 28 November records weekly downloads for the unit servers it found: from 10 to 975. The libraries in the same note have 317 593 (convert) and 330 425 (@lhncbc/ucum-lhc, the unit code of health data) a week. An error in a server with 71 downloads helps nobody; a rounded constant in a library with 300 000 does.

**Stronger.** Choose targets by use and consequence first, error rate second. In every field the first targets are the most downloaded libraries, then servers. For the January time track this means time-zone libraries beside the six servers of the pilot. In the census queue, convert and @lhncbc/ucum-lhc go before the eight small servers. The project's one-line description changes with it: not only "calculators that AI agents call" but "the numeric libraries that agents, and the code they write, rely on".

**Still weak.** Mature libraries are where we found only small things (a gallon off by 1e-9). The honest claim is "verified, with evidence", and for a much-used library that is worth publishing too.

### Direction 2 offered evidence about the wrong tool

**What is wrong.** A sample pack for Pint answers no auditor's question, because laboratories do not calculate in Pint. A search today shows what they calculate in: spreadsheets. One vendor sells an uncertainty spreadsheet with a sheet of 18 test cases and says it can be kept as software validation evidence for ISO/IEC 17025 clause 7.11.2; another sells "audit validation dossiers" with its spreadsheet; a published paper validates a laboratory's spreadsheet by comparing it with independent software. So the need is real and already paid for, but the evidence comes from the vendor of the tool itself.

**Stronger.** Sell an independent check of the laboratory's own calculation, whatever it is: spreadsheet, laboratory information system or AI assistant. We give reference cases with sourced answers (our Type A, Type B, combined, degrees-of-freedom and rounding pairs, written as inputs a person can type in); the laboratory runs them through its tool; we compare and write the report. AI is one case of it, not the whole. The report rests on public sources that anyone can recompute, so its value does not depend on our name; the laboratory's quality manager signs it, not we.

**Still weak.** The price is likely small; free alternatives exist (compare with other software yourself); this is close to the owner's uncertainty-budget service and must not confuse its offer.

### Direction 3 leaned on a channel as small as we are

**What is wrong.** One scoring package found on 4 December shows 482 weekly downloads. A link from such a site reaches few people.

**Stronger.** The channel with reach is the libraries themselves. A fix accepted by a library with hundreds of thousands of weekly downloads, with one line in its changelog naming the report, is seen by its users and is the kind of outside answer the check of 19 January counts. Three such threads are already open (js-quantities asked how we would fix it; convert-units has a fix from a third person; astropy confirmed and left it open). So: offer the fix as a pull request wherever a maintainer has answered, each after the owner's yes. The proposal to mcpscore stays, as a second, cheap attempt.

**Still weak.** Maintainers owe us nothing; a changelog line cannot be asked for, only earned.

### What all three had in common

Each pointed at where we already stood (servers for agents) and not at where the users are (libraries, spreadsheets). The corrected order of work: first what is used, then what is wrong in it, then who needs proof.

---

## Correction, 4 December 2026 (third pass, while writing the development plan)

The paragraph "The weakness these answer" counts outside answers from the Russian watch list, which was five entries behind the English one. As of 3 December (`outreach/issues.md`): two reports are closed by a fix (mcp-simple-timeserver; convert-units 375 through pull request 376); mathjs has a maintainer's thanks and a contributor's pull request 3850; js-quantities has our pull request 154, opened on 3 December at a maintainer's invitation; astropy confirmed and left open; PTB forwarded our letter to the TraCIM team. So the critic's question is weaker than written above for libraries, and stands for servers with tens of downloads. In "Second pass", direction 3: js-quantities is already done; the next pull request is for astropy. The plan that follows from all three passes: [`2026-12-04-development-plan.ru.md`](2026-12-04-development-plan.ru.md).
