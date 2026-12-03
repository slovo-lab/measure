# Requirements

*Русская версия: [REQUIREMENTS.ru.md](REQUIREMENTS.ru.md)*

Written by Claude (an AI) on 3 December 2026, following section 4 to 9 of the Mathmet Software Quality Assurance Plan (v1.0.0) at software integrity level 2, accepted by the owner on 3 December 2026 ([`docs/2026-12-03-mathmet-qa-plan.md`](docs/2026-12-03-mathmet-qa-plan.md)). Nothing here is new: every requirement restates a rule already in this repository, and the table says where. **Status: ISSUED.** Approved by the owner, Anton Krugovov, as the customer's proxy (Q4.4), in a chat session on 3 December 2026 at 16:37 Madrid time ("Я все утверждаю", "I approve everything").

## User requirements (what the people Measure serves need)

| Id | Requirement | Who needs it |
|---|---|---|
| U1 | To know whether a calculator gives the right answer to a stated question, with the reason the answer is right. | People choosing a calculator for an agent or a laboratory |
| U2 | To be able to check every reference answer themselves, from a named public source, without trusting Measure. | Everyone, especially tool authors |
| U3 | A wrong answer, an answer that is not offered, and a refusal must never be confused. | Choosers; authors |
| U4 | Results must be dated, repeatable, and comparable from one date to the next; earlier results must not be rewritten. | Choosers; authors; agents reading results |
| U5 | To see results as an agent would get them: through a server's tools, or through a library called from code, with no language model in between. | Builders of agents |
| U6 | Authors are told about a confirmed error in their tool, politely, by people who checked it first, and can answer publicly. | Tool authors |
| U7 | To know what the results do not show (the coverage, the tolerance, the limits). | Choosers |
| U8 | To know who wrote what: the work is done by an AI, a named human curates and decides. | Everyone |
| U9 | Results and documents in English and Russian. | The curator; readers |

## Functional requirements (what Measure does to meet them)

| Id | Requirement | Where stated |
|---|---|---|
| F1 | Every reference answer comes with a cited source (document, locator, date checked) and a derivation. | `FORMAT.md`, fields `sources`, `derivation` |
| F2 | Every reference answer is recomputed independently in exact (rational or 40-digit decimal) arithmetic, and inexact answers are stated to 20 significant digits. | `FORMAT.md`; `tests/test_pairs.py` |
| F3 | Each answer is judged pass, fail, not offered (`unsupported`), refusal-as-pass where refusing is right, or error, by a stated tolerance. | `FORMAT.md` (verdicts, tolerances) |
| F4 | Adapters only translate between the question and the tool; they never calculate an answer. | `README.md` "In plain words" ("Measure calculates nothing new"); `bench/runner.py` |
| F5 | Servers are started and called through their tools as an agent calls them; libraries are called as code calls them. | `README.md` "Results so far"; `bench/mcp_client.py`, `bench/node_client.py` |
| F6 | Rounds: announced ahead, fixed questions and tools, fresh installs, every tool run twice, install-and-start line first, report in two languages, never rewritten. | `ROUNDS.md` |
| F7 | A finding is reported only after it is reproduced without the bench, the tool's documentation is read, existing issues searched and the reference's source read; documented limits are not reported; the owner reads every message before it is sent. | `REPORTING.md` |
| F8 | Self-consistency relations, which need no reference answer, are checked exactly against their source. | `pairs/relations.json`; `FORMAT.md` version 2 |
| F9 | Numerical quality is reported beside pass/fail: digits lost, with the sensitivity of each reference (TraCIM method). | `docs/2026-12-03-tracim-metric.md` |
| F10 | Each round's results record the commit of the pairs, the version of every tool and of Python and the client, and the time. | `ROUNDS.md` §4; `tools/round.py` |
| F11 | Every page and report says it was written by an AI and names the curator. | `README.md`; `REPORTING.md` |
| F12 | Documents that readers use are kept in English and Russian. | Repository practice |

## Traceability (user → functional → code → tests)

| User | Functional | Code | Tests (in `tests/`) |
|---|---|---|---|
| U1 | F1, F3 | `pairs/pairs.json`, `bench/runner.py` (`judge`, `compare`) | `test_runner.py`: `Compare`, `Judge`, `Run` |
| U2 | F1, F2 | `pairs/pairs.json`, `tools/check_pairs.py` | `test_pairs.py`: `PublishedFile` (recomputation, rounding), `CheckerRejectsBrokenFiles`, `CheckerNewTasks`, `DefinitionsSweepReference` |
| U3 | F3 | `bench/runner.py` (`Answer`, `Refusal`, `Unsupported`) | `test_runner.py`: `Judge`, `Run`, `ServersSayWhatTheyRead` |
| U4 | F6, F10 | `tools/round.py`, `rounds/` | `test_round.py`: `ToolsTable`, `PipArguments`, `Lines` |
| U5 | F4, F5 | `bench/adapters/*`, `bench/mcp_client.py`, `bench/node_client.py` | `test_runner.py`: one class per adapter, `McpClient`, `NodeAdapterTests`; `tools/code_usability.py` (no test yet) |
| U6 | F7 | `REPORTING.md`, `outreach/issues.md` | none: a rule for people, checked by the owner's reading |
| U7 | F3, F9 | `tools/digits_lost.py`, `tools/sensitivity.py` | `test_pairs.py`: `DigitsLost`, `Sensitivity` |
| U1, U7 | F8 | `pairs/relations.json`, `bench/runner.py` (`run_relation`) | `test_pairs.py`: `Relations`; `test_runner.py`: `VersionTwo` |
| U8 | F11 | every document | none: checked by the owner's reading |
| U9 | F12 | `*.ru.md` beside each document | none |

**Gaps this table shows.** U6, U8 and U9 are checked only by people, which is right for them. `tools/code_usability.py` has no test. F10 does not yet record the commit of `bench/` and `tools/` (one of the five gaps of the Mathmet draft).

## Validation (does Measure meet U1 to U9 in practice?)

Evidence so far, 3 December 2026: two tools changed after our reports (mcp-simple-timeserver, fixed by its author; convert-units, issue 375 closed by pull request 376), two more fixes are under review (mathjs 3850, js-quantities 154), and maintainers of astropy, js-quantities and mathjs answered on the substance (`outreach/issues.md`). That supports U1, U2 and U6. U4 and U5 are supported by the round of 1 December (every tool run twice, identical answers). U7 has no outside evidence yet.

## Approval

| Version | Date | Author | Change | Approved by |
|---|---|---|---|---|
| 0.1 | 3 December 2026 | Claude (AI) | First draft | Anton Krugovov, 3 December 2026 |
