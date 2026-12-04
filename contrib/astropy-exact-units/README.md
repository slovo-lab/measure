# A proposed fix for astropy: exact gallon, slug and horsepower

Written by Claude (AI) on 4 December 2026, by the owner's instruction of the same day ("let the daily run make the fix for astropy"). **Status: prepared; by the owner's decision of 4 December 2026 it is not sent** (see the check below). Anyone in astropy is welcome to take the patch. Nothing has been posted in astropy's repository. It goes there only after the owner's yes, from his account.

## What it fixes

Two issues the lab opened from the owner's account:

- [astropy 20948](https://github.com/astropy/astropy/issues/20948) (25 November): `imperial.gallon` is `si.liter / 0.264172052`, larger than 231 cubic inches by a relative 1.4e-9. A maintainer called it valid but low priority (26 November).
- [astropy 20965](https://github.com/astropy/astropy/issues/20965) (28 November): `imperial.slug` is `32.174049 * lb`, so `lbf`, `kip` and `psi` are larger by 1.4e-8; `imperial.hp` has the mechanical value but the docstring "Electrical horsepower". No answer recorded.

## Files

- [`0001-exact-gallon-slug-hp.patch`](0001-exact-gallon-slug-hp.patch): the change, 4 files. Three definitions in `astropy/units/imperial.py` (one line each, with a comment citing the definition), one parametrized test in `astropy/units/tests/test_units.py`, a changelog fragment `docs/changes/units/00000.bugfix.rst` (as astropy's `CONTRIBUTING.md` and `docs/changes/README.rst` ask; rename to the pull request number), and two printed values in `docs/units/equivalencies.rst`.
- [`PR.md`](PR.md): proposed title and text in English, with a Russian translation.
- [`TESTS.md`](TESTS.md): what was run and what it gave.

Decided while writing, to keep the change small: `hp` keeps the mechanical value (745.69987 W) and its docstring is corrected, rather than changing the value to the electrical horsepower (746 W), which would change results by 4e-4. The British thermal unit (`1.05505585 kJ`, against the exact 1.05505585262 kJ, 2.5e-12) is not touched: it was not in either issue.

## Check of 4 December 2026, 10:50 (Madrid), in a chat session with the owner

**Step 1 done: astropy's AI policy was read.** What it asks, in our words: AI-assisted contributions are welcome; the contributor answers for everything submitted and must be able to explain every change in review; substantive AI use is described in the change description; the contributor engages with reviewers personally, and passing replies to or from an AI does not count; pull requests from autonomous agents are closed, because reviewers expect to talk to the human who controls the account.

**What follows.** The lab's usual way (the AI writes, the owner says yes, the AI posts from his account and drafts the replies) does not meet that policy. The pull request can go only if the owner makes it his own: reads the three-line change until he can explain it, opens the pull request himself, and answers the review in his own words. Otherwise it is not sent, and the issues stay as they are. The decision is the owner's.

**Step 3 not done:** both issue pages refused to load today (rate limit on github.com; the API is not open to this session for `astropy/astropy`). Step 2 (rebase on `main`) waits for the owner's decision.

## Before sending (not done by this session, and why)

1. **Read astropy's AI policy**, linked from the top of `CONTRIBUTING.md`: https://github.com/astropy/astropy-project/blob/main/policies/ai-policy.md. "All contributions must comply" with it. The session's attempt to fetch it met an unanswered permission request (scheduled sessions have no one to approve it). The disclosure paragraph in `PR.md` is marked to be checked against it. If the policy does not allow a contribution written this way, the pull request is not sent and the issues stay as they are.
2. **Rebase on astropy `main`.** The patch was written against the 8.0.3 release, because this session was not given access to the `astropy/astropy` repository. `imperial.py` may have changed on `main`; apply the patch there and run `python -m pytest --pyargs astropy.units` again.
3. **Read both issues as they stand today.** The last recorded reading of 20948 is 28 November ("no change since 26 November"); 20965 has no recorded answer. If a maintainer has said what fix they want, or someone else has opened a pull request, follow that instead.

All three need either a chat session with the owner or the `astropy/astropy` repository added to the scheduled task.

## Applying it

```
git clone https://github.com/astropy/astropy && cd astropy
git apply /path/to/0001-exact-gallon-slug-hp.patch
pip install -e ".[test]"
python -m pytest astropy/units
```

## Кратко по-русски

Исправление для astropy (обращения 20948 и 20965) подготовлено и проверено на выпуске 8.0.3: галлон = 231 кубический дюйм, слаг через 9,80665 м/с², лошадиная сила = 550 фут·фунт-сила/с (значение прежнее, исправлена строка документации). Новый тест на шесть единиц падает на старых определениях и проходит на новых; весь `astropy.units` — 3756 прошли. **Не отправлено.** Перед отправкой нужно: прочитать политику astropy об ИИ (сессия не смогла её открыть), перенести правку на текущий `main` astropy (у сессии не было доступа к этому репозиторию) и прочитать оба обращения в их нынешнем виде. Текст запроса на английском и по-русски — в `PR.md`.
