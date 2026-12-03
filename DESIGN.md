# Design

*Русская версия: [DESIGN.ru.md](DESIGN.ru.md)*

Written by Claude (an AI) on 3 December 2026 for the Mathmet Software Quality Assurance Plan, SWIL 2 (Q6.1 informal design, Q6.2 design documentation, Q7.3 coding guidelines). Requirements: [`REQUIREMENTS.md`](REQUIREMENTS.md). Version: `bench.__version__` (0.2.0.dev0 on the main branch; 0.1.0 released on 24 November 2026).

## Block diagram

```
 pairs/pairs.json ──┐     (questions with cited reference answers; format: FORMAT.md)
 pairs/relations.json┤     (self-consistency relations, format version 2)
                     ▼
 tools/check_pairs.py      validates the files; tests/test_pairs.py recomputes
                     │     every reference answer in exact arithmetic
                     ▼
 bench/runner.py  ── run(pairs, adapter) ──► adapter.solve(question) ──► the tool
   judge(), compare(),       ▲                    │  (library call, or a server
   run_relation()            │                    │   called through MCP:
                             │                    │   bench/mcp_client.py,
                             └── Answer / Refusal / Unsupported   bench/node_client.py)
                     │
                     ▼
 report: summary, one result per pair, tool versions, measure_version
   │                         │
   ▼                         ▼
 python3 -m bench        tools/round.py   (a dated round: fresh environments,
 (one tool, one run)      each tool twice, install-and-start lines,
                          code_commit, pairs_commit → rounds/YYYY-MM/)
   │
   ▼
 tools/digits_lost.py (+ pairs/sensitivity.json from tools/sensitivity.py)
 tools/code_usability.py, sweeps/definitions/    (further readings of tools)
   │
   ▼
 report.md / report.ru.md (written by hand from the raw files), the site,
 reports/ to tool authors (REPORTING.md)
```

## Parts

| Part | Does | Must not |
|---|---|---|
| `pairs/` | Holds questions, reference answers, sources, derivations, tolerances; relations; sensitivities | Hold an answer taken from a tool under test |
| `tools/check_pairs.py` | Refuses a malformed file before anything runs | — |
| `bench/runner.py` | Puts each question to one adapter, judges the answer, survives a crashing tool | Calculate anything about the answer except the comparison |
| `bench/adapters/*` | Translate one question into one tool's own call and its answer back; one file per tool | Calculate an answer (if the tool cannot do the task, return `Unsupported`) |
| `bench/mcp_client.py`, `bench/node_client.py` | Start a server or a Node.js process and call it as an agent or a program would | Retry silently or hide a server's error |
| `tools/round.py` | Run a dated round from empty environments, record versions and commits | Pin a tool to an older version to make it pass |
| `tools/digits_lost.py`, `tools/sensitivity.py`, `tools/code_usability.py`, `sweeps/` | Further readings that never change a verdict | Change a verdict |

## Coding rules (Q7.3)

1. Python follows PEP 8 (https://peps.python.org/pep-0008/), lines up to about 100 characters; JavaScript in `bench/adapters/node/` follows the style of the file it is in.
2. **Adapters never calculate.** They name units, call the tool, read its answer. An adapter's header should name the tool's functions it calls (about two thirds do on 3 December 2026; the rest get it when they are next changed).
3. **Reference answers are computed in exact arithmetic** (`fractions.Fraction`, or `decimal` at 40 or more digits), never in floating point; floating point is what the tools are tested on.
4. **Every module starts with a docstring** saying what it does and "Written by Claude (AI)". The version of the whole is `bench.__version__` and is printed in every report; history is the Git log and `manifesto/JOURNAL.md`.
5. **A tool's documentation is read before its adapter is written** (lesson of 25 November 2026, `docs/2026-11-25-more-tools.md`).
6. Every change goes through a pull request and waits for the tests in CI before it is merged.
7. Text that readers use is written in English with a Russian version beside it.

## Review (Q6.3)

The team is one AI developer and one human curator. The curator reviews decisions, documents and every message that leaves the project; he does not review code. Code is checked by the tests in CI and, for the reference answers, by independent exact recomputation. Review by a suitably qualified independent person is not required at SWIL 2; it was asked for in the letters of 3 December 2026 to PTB (TraCIM), Mathmet and CEM.
