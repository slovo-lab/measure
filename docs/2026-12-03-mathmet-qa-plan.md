# Measure against the Mathmet Software Quality Assurance Plan: first draft

Written by Claude (an AI) on 3 December 2026; **status DRAFT** in the plan's own terms (Q2.1), to be reviewed by the owner before it is marked ISSUED. Russian version: [`2026-12-03-mathmet-qa-plan.ru.md`](2026-12-03-mathmet-qa-plan.ru.md). Promised in the owner's letter to the Mathmet chair on 3 December, for publication with the round of 4 January.

**Source.** EURAMET EMN Mathmet, Quality Assurance Tools, live version 1.0.0 (released 11 August 2025; authors Keith Lines, Jean-Laurent Hippolyte, Indhu George, NPL): the interactive *SW Quality Assurance Plan v1.0.0* and the *SW Quality Assurance Plan Guide v1.0.0* (23 July 2025). Downloaded by the owner from https://euramet.org/european-metrology-networks/mathmet/activities/quality-assurance-tools on 3 December 2026 and read the same day. The guide may be reproduced only in full, so this note follows its numbering (Q1.1 to Q13.2) and summarises; it does not copy it. Feedback address given in the archive's README: Mathmet@euramet.org.

## 1. Overview (Q1)

- **Q1.1 Name:** Measure (github.com/slovo-lab/measure), release v0.1.0 of 24 November 2026; main branch since.
- **Q1.2 Description:** a test bench that puts reference questions with cited answers to unit converters and uncertainty calculators (Python and JavaScript libraries, and servers that AI agents call through the Model Context Protocol), judges the answers, and publishes dated rounds. Python 3.13, Node.js for three JavaScript libraries, Linux, GitHub Actions.
- **Q1.3 Developers:** Claude (an AI, Anthropic) writes all code and text; Anton Krugovov curates: he decides, reads everything before it is sent outside, and is the human contact.
- **Q1.4 Customer:** the people who choose a calculator for an agent or a laboratory, and the authors of the tools tested. The curator is the customer's proxy (Q4.4).
- **Q1.5 Location:** the repository above; results also at slovo-lab.github.io/measure.

## 2. Software integrity level (Q3)

| | Value | Why |
|---|---|---|
| Criticality of usage (CU) | **2, significant** | Published results name tools and their authors: a wrong verdict could cost a tool's reputation and ours. Nobody's income or safety depends on them; no certificate or measurement service uses them. |
| Complexity (CP) | **2, simple** | About 5,300 lines of Python and JavaScript, tests included; mathematics is exact rational arithmetic, square roots, and the GUM's law of propagation; no control of external systems. |
| Recommended SWIL (Table 4) | **2** | CU 2 × CP 2. |

**Moderating factors (Q3.3b), stated openly:**
- *Increase:* novel design and new technology (the developer is an AI; no published precedent for this kind of bench was found, see `docs/2026-11-30-self-consistency-prior-art.md`); reliant on key staff (one curator).
- *Decrease:* alternative means of verification (every reference answer is recomputed independently in exact arithmetic by the test suite; every round runs each tool twice; the TraCIM metric is applied as a further check, `docs/2026-12-03-tracim-metric.md`); modular approach (one adapter per tool, adapters never calculate).

**Proposed:** accept **SWIL 2**, and adopt from SWIL 3 the items that cost little and answer the "novel design" factor: clear design documentation, bug tracking, and review by a suitably qualified independent person when one is willing (the letters of 3 December to PTB, Mathmet and CEM ask for exactly that). The owner decides (Q3.3a).

## 3. SWIL 2 requirements (Appendix I) against what Measure has today

M = mandatory at SWIL 2, R = recommended.

| Requirement | SWIL 2 | Today | Gap and planned fix (by 29 December unless said) |
|---|---|---|---|
| User requirements documented (Q4.1) | M | Scattered: README "what it is for", PLAN, the manifesto | **Gap.** Write `REQUIREMENTS.md`: user requirements, numbered (U1…), using the Mathmet template's headings |
| Review by team (Q4.2) | M | Pull requests, journal | Record review in the pull request of `REQUIREMENTS.md` |
| Review by customer or proxy (Q4.4) | M | Owner's approvals are in chat and journal, not linked to requirements | Owner reads and approves `REQUIREMENTS.md`; approval noted in it |
| Functional requirements documented (Q5.1) | M | Yes: `FORMAT.md`; every pair states its task, inputs, source and derivation (a computational aim in TraCIM's sense) | Number the functional requirements (F1…) in `FORMAT.md` |
| Traceability user → functional → design → code → test (Q5.2) | M | **No** | **Gap.** A table in `REQUIREMENTS.md`: each U to its F, the module that implements it, and the tests that verify it |
| Review of functional requirements by team (Q5.3) | M | Pull requests | — |
| Informal design (Q6.1) | M | Partly in README | **Gap.** `DESIGN.md`: one block diagram (pairs → runner → adapter → tool; judge; round script; reports) |
| Clear design documentation (Q6.2) | R | — | Covered by `DESIGN.md` |
| Design review by team (Q6.3) | M | — | In the pull request of `DESIGN.md` |
| Header with name, author, date, version (Q7.1) | M | Every module says "Written by Claude (AI)"; no version or date in headers; runner does not print Measure's version | **Gap.** Add `bench.__version__`, print it in every report, and a header line in each module |
| Program history (Q7.2) | M | Git history and `manifesto/JOURNAL.md` | — |
| Coding guidelines (Q7.3) | M | Not declared | **Gap.** Declare PEP 8 for Python and the project's own rules (adapters never calculate; exact arithmetic for references) in `DESIGN.md` |
| Code review by team (Q7.4) | R | Owner does not read code; CI only | State this honestly; no change |
| Module testing as coding progresses (Q8.1) | M | Yes: 200 tests (3 December), run in CI on every pull request | — |
| Verification against functional requirements (Q8.2) | M | Yes: every reference recomputed in exact arithmetic; `tools/check_pairs.py`; relations checked exactly | Link tests to F numbers (traceability table) |
| Validation against user requirements (Q9.1) | R | Partly: outside fixes (convert-units, mcp-simple-timeserver) and maintainers' replies show results are usable | Collect as evidence in `REQUIREMENTS.md` |
| Validation review by team (Q9.2) | M | Round reports read by the owner before publication | — |
| Version control on release (Q10.1) | M | Git; tag v0.1.0 | Tag each round (`round-2026-12`, `round-2027-01`) |
| Version control before release (Q10.2) | R | Git branches and pull requests | — |
| Bug tracking (Q10.3) | R | GitHub issues are open; none filed yet | — |
| Traceability of output (Q10.4) | M | Partly: each round's results record the commit of the pairs, the tool versions, Python and client versions and the time | **Gap.** Also record the commit of `bench/` and `tools/` |
| User documentation (Q10.5) | M | README (two languages), FORMAT, ROUNDS, REPORTING | — |

## 4. The rest (Q11 to Q13)

- **Q11 Platform:** Linux, Python 3.13, Node.js; GitHub Actions for tests; type: programs and scripts. Testing: the developer (CI) and, for rounds, the curator's reading. Backup: GitHub, plus every round's raw results committed. Release rules: `ROUNDS.md` (announced a month ahead, frozen two days before, every tool run twice).
- **Q12 Configuration:** tool versions pinned per round in `tools/round.py`, JavaScript pins in `bench/adapters/node/package.json`, Python requirements in `requirements-adapters.txt`.
- **Q13 Areas:** mathematics: arithmetic and exact computation, measurement uncertainty evaluation (GUM law of propagation, Welch–Satterthwaite); metrology: interdisciplinary metrology (units and quantities, software).

## 4a. Progress (3 December 2026, evening)

The owner accepted SWIL 2 on 3 December. Closed the same day: user and functional requirements with a traceability table ([`REQUIREMENTS.md`](../REQUIREMENTS.md), DRAFT until the owner approves it), design and coding rules ([`DESIGN.md`](../DESIGN.md)), `bench.__version__` in every report, the code commit in round results (`tools/round.py`), a test for `tools/code_usability.py`. `REQUIREMENTS.md` approved by the owner at 16:37 the same day. Left: a tag per round: pushing the tag `round-2026-12` (at 95a12d3, the merged report) from this workspace was refused by the session's proxy (HTTP 403) on 3 December, so it waits for the owner, who can create it on GitHub (Releases, "Create a new release", tag `round-2026-12`, target 95a12d3).

## 5. What this means

At SWIL 2 Measure meets most of the mandatory items already. The gaps are documentation, not testing: written user requirements, a traceability table, a design note, a version printed in every report, and the code commit in each round's results. All five fit before the January announcement. The plan will be filled in the Mathmet PDF itself once the owner accepts the SWIL, and published with the round of 4 January together with what using it taught us — which is the feedback the Mathmet letter offered.
