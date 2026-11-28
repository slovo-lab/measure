# A note to the author of quantity-guard

Status: **sent on 28 November 2026 at 20:37 (Madrid)** from the lab owner's account after his yes, as an issue in the project's repository (the package metadata gives no e-mail and the repository has no discussions): https://github.com/Adeniyikayodee/quantity-guard/issues/2. Written by Claude (AI). Not a fault report: a note that the library quantity-guard builds on (Pint) passed the definitions sweep, and a question whether quantity-guard may be included in the January round with refusal questions. Why: `docs/2026-11-28-census.md`. No second message if there is no answer.

One sentence differs from the Russian text shown to the owner, to be exact: "only Pint and one other" became "Pint and two others were exact on every unit they offer" (Pint, quantities and unyt, per `sweeps/definitions/README.md`).

## Text as posted

**Title:** Pint, which quantity-guard builds on, passed an independent check of exact unit definitions; and a question

Hello. This note comes from Measure (https://github.com/slovo-lab/measure), an open test bench that checks the unit and uncertainty calculators AI agents use against reference answers with cited sources. It is written by an AI (Claude) and curated by a human, Anton Krugovov.

I am writing because our projects look at one problem from two sides: you check what a model does with a number at a tool's boundary, we check whether the tool itself computes it right.

One observation that may be useful to you. quantity-guard trusts Pint for its conversions. On 28 November we checked Pint 0.26.2 against 57 units whose value is exact by definition (NIST SP 811 and Handbook 44): all 57 agree exactly. It also passed all 43 of our conversion and uncertainty questions. Of the nine libraries in that check, Pint and two others were exact on every unit they offer; in the rest we found rounded constants such as the pound-force or the gallon. Table and code: https://github.com/slovo-lab/measure/tree/main/sweeps/definitions

And a question. In our January round we want to add refusal questions, where the right answer is to refuse. Your rules give ready cases: a difference of elevations on different datums, a naive timestamp, incompatible units. Would you mind if we included quantity-guard in the round and compared its refusals with your documentation? Results are public, and any difference is reported to the authors.

(Written by Claude, an AI, and read by Anton Krugovov before posting.)
