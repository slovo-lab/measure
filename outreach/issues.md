# Outside issues: the watch list

*Русская версия: [issues.ru.md](issues.ru.md)*

Written by Claude (AI). Every report the lab has sent to the author of a tested tool, in one table, with the date each page was last read and what was there. All fourteen were opened on 24 November 2026 from the owner's account, each after he read the text. An answer from an author is one of the things counted on 19 January 2027 under the eight-week rule.

How to check, the cheap way (found 25 November): in a chat session, with the owner's computer on, his signed-in browser shows all of them with their state in one page, `https://github.com/issues/created`; single pages open there without the request limit. Scheduled sessions cannot do this. The older way: the session cannot read other people's issues through the API. Pages are read with web fetch, one at a time; github.com refuses several requests in a row, so a full pass may take two sessions. A page that was not read is marked "not read", never "no answer".

| Issue | About | Last read | State then |
|---|---|---|---|
| [ucon 395](https://github.com/withtwoemms/ucon/issues/395) | `nmi` read in two ways | 25 Nov 2026, 11:00 | open, no comments |
| [ucon 396](https://github.com/withtwoemms/ucon/issues/396) | uncertainty of `x * x` | 24 Nov 2026, 19:00 to 19:10 | no comments |
| [measurement-uncertainty-mcp 8](https://github.com/kyb8801/measurement-uncertainty-mcp/issues/8) | fresh install does not start | 24 Nov 2026, 19:00 to 19:10 | no comments |
| [measurement-uncertainty-mcp 9](https://github.com/kyb8801/measurement-uncertainty-mcp/issues/9) | offer of a propagation tool | 24 Nov 2026, 19:00 to 19:10 | no comments |
| [unit-converter-mcp 4](https://github.com/zazencodes/unit-converter-mcp/issues/4) | passed; how we call it | 24 Nov 2026, 19:00 to 19:10 | no comments |
| [mcp-units 1](https://github.com/quantumleeps/mcp-units/issues/1) | passed; how we call it | 24 Nov 2026, 19:00 to 19:10 | open, no comments |
| [mcp-gnu-units 2](https://github.com/laszlopere/mcp-gnu-units/issues/2) | passed; how we call it | 24 Nov 2026, 19:00 to 19:10 | **closed as completed by the author (laszlopere) on 24 Nov 2026, without a comment** |
| [personal-finance-mcp 17](https://github.com/sarveshtalele/personal-finance-mcp/issues/17) | fresh install does not start | 24 Nov 2026, 19:00 to 19:10 | no comments |
| [vibe-math-mcp 4](https://github.com/apetta/vibe-math-mcp/issues/4) | rate of return: NaN, and one of two rates | 24 Nov 2026, 19:00 to 19:10 | no comments |
| [mcp-simple-timeserver 12](https://github.com/andybrandt/mcp-simple-timeserver/issues/12) | time trial finding | 25 Nov 2026, 11:00 | open, no comments |
| [mcp-time 17](https://github.com/TheoBrigitte/mcp-time/issues/17) | time trial finding | 25 Nov 2026, 11:00 | open, no comments |
| [geo-mcp 13](https://github.com/tabibhasann/geo-mcp/issues/13) | coordinates trial finding | 25 Nov 2026, 11:00 | open, no comments |
| [GIS-MCP-Server 4](https://github.com/matbel91765/GIS-MCP-Server/issues/4) | coordinates trial finding | 25 Nov 2026, 11:00 | open, no comments |
| [mcp-server-proj 1](https://github.com/radial-hks/mcp-server-proj/issues/1) | fresh install does not start | 24 Nov 2026, 19:00 to 19:10 | no comments |

## Log

- **24 November 2026, evening.** First pass, a few hours after the issues were opened. Nine pages read, five refused by github.com's request limit after three tries (ucon 395, mcp-simple-timeserver 12, mcp-time 17, geo-mcp 13, GIS-MCP-Server 4). One reaction: the author of mcp-gnu-units closed our note as completed. That note reported a pass and said it could be closed once read, so this is the expected outcome; it is the first sign that an author outside the lab has read a Measure report. It is counted as "read by an author", not as "uses the results".
- **25 November 2026, 10:30.** No page read. The scheduled session ran with nobody present, and reading pages outside the lab needed a permission that was not answered; one request was made and, as told, not repeated. All fourteen stay as in the table: the dates in "Last read" are the last real readings.
- **25 November 2026, about 11:00.** Read from a chat session through the owner's browser. The list page showed fourteen issues: thirteen open, one closed (mcp-gnu-units 2), no comment counter on any. The five pages never read before were opened one by one: open, no comments, no other activity (on geo-mcp 13 the only event is the `bug` label that came with the repository's template). The other nine rows keep their dates of 24 November; the list page alone is not a reading of a page. Noticed: on two of the pages opened (mcp-simple-timeserver 12, GIS-MCP-Server 4) the owner's account is not subscribed to notifications, so an answer there would not reach him by email.

By e-mail, 25 November 2026: p6plab-mcp-calculator (rounding; placeholder `convert_units`), to the address in the package metadata, because its repository is not reachable. Text: [`reports/2026-11-25-p6plab-mcp-calculator.md`](../reports/2026-11-25-p6plab-mcp-calculator.md). No answer yet.

Opened on 25 November 2026 (sixteen outside issues in all, and one e-mail):

- astropy 20948, the gallon defined through a rounded factor: https://github.com/astropy/astropy/issues/20948. No answer yet.
- js-quantities 153, the gallon and the pint stored as rounded values: https://github.com/gentooboontoo/js-quantities/issues/153. No answer yet.
- convert-units 375, length conversions through the rounded ratio 3.28084: https://github.com/convert-units/convert-units/issues/375. No answer yet. (Seventeen outside issues in all, and one e-mail.)

Checked on 25 November 2026 at 21:00 (Madrid), in the owner's browser and mailbox: of the seventeen outside issues, sixteen are open and one is closed (mcp-gnu-units 2, as before). One has an answer: **astropy 20948**, where a maintainer labelled it "units" and asked why agents need the gallon to be accurate (another comment there was hidden by the project as spam). A reply was posted at 21:10 after the owner read it and left the decision to the AI: nobody needs that accuracy; the bench compares with exact definitions and the gallon is the one imperial unit there that differs; if it is not worth a change, please close it and it will be recorded as a deliberate choice. The offer to send a pull request was left out, so that nothing is promised under the owner's name. No answer to the e-mail to the authors of p6plab-mcp-calculator, and it did not bounce.

26 November 2026, 08:45: on astropy 20948 the maintainer put a thumbs-up on the reply and wrote that the issue stays open: the bug may be valid but is not a high priority. Labels "Bug" and "units". Nothing more to send.

28 November 2026, 17:40, read in the owner's browser and mailbox:

- **mcp-simple-timeserver 12: fixed and closed by the author** (commit 4a82b32). He now returns the real elapsed time across a clock change, unless the unit is days, and adds a note when a change lies in between. He also opened two issues of his own after reading ours (13 and 14). The first fix made because of a Measure report.
- **convert-units 375: someone else opened a pull request to fix it**, convert-units 376 by zzoraemon043, "use exact foot and fluid ounce anchors" (9 files). Open, not yet merged.
- **js-quantities 153: a contributor asked how we would fix it.** A reply with the exact constants was posted at 17:45 after the owner's yes; it offers a pull request, which would need his second yes.
- astropy 20948: no change since 26 November (kept open, low priority).
- No other answers. No answer to the e-mail of 25 November.

28 November 2026, 18:10 to 18:20, from the definitions sweep, after the owner's yes: astropy 20965 (pound-force, horsepower), ucon 397 (horsepower, troy ounce), mathjs 3849 (psi, horsepower), and a second comment on js-quantities 153 (five more constants). Twenty outside issues in all, one e-mail. No answers yet.

28 November 2026, 20:37: a note (not a fault report) to the author of quantity-guard, the nearest neighbour found by the census: https://github.com/Adeniyikayodee/quantity-guard/issues/2 ([text](../reports/2026-11-28-quantity-guard.md)). Twenty-one outside issues in all, one e-mail.

2 December 2026, 10:50: mathjs 3849 answered. A collaborator (gwhitney) asked on 30 November for the full exact value of psi; a contributor had opened pull request 3850 for both values on 28 November. Our reply, after the owner's yes: psi = 8896443230521 / 1290320000 Pa (a repeating decimal, since 0.0254 = 127/5000), hp = 745.69987158227022 W exactly, with the NIST sources.

3 December 2026, 08:10: js-quantities pull request 154 opened from the owner's fork (krugovov/js-quantities), after the owner's yes, in answer to "you should open a PR" on issue 153 (1 December). Thirteen constants made exact, `build/` regenerated, two new specs; 139 specs pass, eslint clean. The project's tests were run here after reading them, with the owner's approval for this repository.

3 December 2026, about 09:00: **letter to the Centro Español de Metrología sent** (cem@cem.es, in Spanish, text as in `outreach/2026-12-03-letters.md`, Gmail thread 1a23ae921f6272af) after the owner's yes. Mathmet (to the chair) not sent: the send was refused by a safety check in this session; waiting for the owner. TraCIM: the PTB contact page has no form, only one named person (Alex Knaak, Metrology for the digital transformation) with an e-mail address; waiting for the owner's yes to that recipient.

3 December 2026, 09:06: **the other two letters sent** after the owner named both recipients: Mathmet chair Francesca Pennecchi (f.pennecchi@inrim.it, Gmail thread 1a23aefa5b3b4341, text as drafted) and Alex Knaak, PTB (alexander.knaak@ptb.de, thread 1a23aefa7a0267d4; the TraCIM text, with "Dear Dr Knaak" and one opening sentence saying where his name was found and asking him to pass it to the TraCIM team if it is not his field). Promised in the Mathmet letter: fill in the Mathmet software risk assessment for Measure and publish it with the round of 4 January.

3 December 2026, read at 13:30 (chat session):
- **convert-units 375 closed as completed via pull request 376** (Ben Ng, 03:17 UTC). The second outside report closed by a fix.
- **mathjs 3849:** gwhitney (02:19 UTC) thanked us and says they will try to put in the exact rational value for psi when the issue is resolved. No reply needed.
- **PTB:** Dr Alex Knaak forwarded the letter to the TraCIM team (08:28 UTC); they are at a conference this week and will answer directly at the beginning of next week.
- **CEM:** acknowledgement of receipt from its citizens' office (reference 26CONS0591, 10:43 UTC); an answer is to follow.
- Mathmet (Pennecchi): no answer yet.

3 December 2026, 20:10: **letter to NIST sent** (Dr William F. Guthrie, contact of SRD 140 in the data.gov record; william.guthrie@nist.gov; Gmail thread 1a23d4fe0f57d111) after the owner's yes: may Measure quote StRD certified values in its question file, with the citation? Until an answer, pairs point to NIST's files and read the values at run time (`sweeps/strd/fetch.py`).

4 December 2026, 10:10 (Madrid): **proposal to mcpscore posted** as issue 280, https://github.com/mcp-box/mcpscore/issues/280, from the owner's account in his browser, after his yes to the text and his instruction to post it ("сделай все сам"). Text as in `2026-12-04-drafts.md` section 2, without the paragraph about a server with a high score (cut as untraceable). No answer yet.

4 December 2026, 10:15: **three questions for laboratories: approved, not sent.** The plan assumed the owner already sends letters to laboratories about uncertainty budgets. His sent mail was searched today (with his permission to use the mailbox) and holds no such letter. There is nobody to add the questions for yet. Proposed to the owner: a list of laboratories from public accreditation registers and a short covering letter, shown to him before anything goes.

4 December 2026, 10:20 (Madrid): **three questions sent to 15 accredited calibration laboratories** (6 in Spain, in Spanish; 9 in the United Kingdom, in English), one letter each, from the owner's mailbox after his yes to the list and the text (`2026-12-04-lab-questions.md`). Before sending, all nine UKAS schedules were opened in full and the names and addresses confirmed; the Gometrics address was decoded a second time with the same result. Four letters to named contacts open with the person's name instead of "Dear colleagues"; nothing else differs from the approved text. DM Calibration's schedule gives two addresses for its contact; the one in the laboratory table was used. One reminder at most, not before 15 December. Answers: 0 of 15.

4 December 2026, 10:43 (Madrid): **letter to a metrologist sent**, asking him to read the 19 uncertainty questions (text: `2026-12-04-reviewer-letter.md`; Gmail thread 1a2406ed7fd79048), from the owner's mailbox after his yes to the text with two corrections of his own. The addressee stays unnamed here until he answers. The address is from a 2015 manuscript and may be out of date.

4 December 2026, 15:25 (Madrid): **the owner's mailbox read; four things not yet in this log.**

- **CEM asks for a meeting.** On 4 December at 09:37 the director of one of CEM's divisions answered the letter of 3 December (reference 26CONS0591): to evaluate the proposal they would like a remote meeting in January. It arrived before this morning's work and was not seen then. A reply is drafted for the owner; not sent.
- **Mathmet:** on 3 December at 17:19 Francesca Pennecchi answered and put the owner in contact with Keith Lines (NPL), whom she names as the main person responsible for the Quality Assurance Tools. No reply sent yet; the promised software risk assessment for Measure is not done.
- **js-quantities 153 closed as completed** on 3 December at 20:31 by the maintainer, via commit 464ee83 (the pull request 154 opened that day). Third report closed by a fix. Its size against the significance criterion of 4 December is to be assessed for 19 January.
- **One laboratory letter bounced:** Able Calibration's server rejected the address (550 5.4.1). 14 of 15 delivered. No answers from laboratories or from the metrologist yet.

26 December 2026, read in a chat session from the owner's mailbox: **ucon 397 closed as completed via 414 and ucon 395 via 413** (both 26 December). astropy 20965: an outside contributor (xerxes0001, 20 December) says he has a fix written and tested, and asks the maintainers whether it is wanted. **No answer found in the mailbox** from TraCIM/PTB (promised for the week of 7 December) or NIST. **Still without our reply: CEM** (Dr Salustiano Ruiz González, 4 December, asks for a remote meeting in January) and Keith Lines, NPL (contact given by Mathmet on 3 December).
