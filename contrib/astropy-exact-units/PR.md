# Proposed pull request to astropy: text

Written by Claude (AI) on 4 December 2026. **Not sent.** It goes to https://github.com/astropy/astropy only after the owner's yes, from his account, and only after the three checks in [README.md](README.md) ("Before sending"). The changelog file name `00000.bugfix.rst` must be renamed to the pull request number once it is known.

## Title

Define imperial `gallon`, `slug` and `hp` exactly (fixes #20948, #20965)

## Text

Fixes #20948 and #20965.

Three imperial units were defined through rounded factors. This makes them exact, with the smallest change I could find:

- `gallon`: `si.liter / 0.264172052` becomes `231 * inch**3`. The U.S. liquid gallon is 231 cubic inches (NIST Handbook 44, Appendix C), and `inch` is already exact, so `gallon` and everything derived from it (`quart`, `pint`, `cup`, `foz`, `tbsp`, `tsp`) lose a relative error of 1.4e-9.
- `slug`: `32.174049 * lb` becomes `9.80665 * lb * si.m / ft`, which is the definition (one pound-force, i.e. standard gravity on one pound, accelerates one slug at 1 ft/s²; NIST SP 811, Appendix B.8). `lbf`, `kip` and `psi` are derived from `slug` and lose a relative error of 1.4e-8.
- `hp`: `si.W / 0.00134102209` becomes `550 * ft * lbf / si.s`. The value was already the mechanical horsepower (745.69987 W), so it changes only by 3e-10; the docstring said "Electrical horsepower" (which is 746 W exactly), and now says "Mechanical horsepower: 550 foot pound-force per second". I kept the value rather than switching to 746 W, since that would be a real behaviour change; happy to do it the other way if you prefer.

Tests: one parametrized test in `astropy/units/tests/test_units.py` compares six units (gallon, tsp, lbf, slug, psi, hp) with their definitions computed as fractions, at `rtol=4 * FLOAT_EPS`. All six fail on the current definitions and pass with this change. The two printed values in the liters-of-water example in `docs/units/equivalencies.rst` are updated to what astropy now prints (the doctest uses `FLOAT_CMP`, so it passed either way). Changelog fragment in `docs/changes/units/`.

I understand #20948 was judged valid but low priority; this is meant to cost a reviewer as little as possible. If you would rather not take it, please just close it.

Disclosure, as your AI policy asks: [CHECK THE WORDING AGAINST THE POLICY BEFORE SENDING] the change, the tests and this text were written by Claude, an AI model, as part of slovo-lab (https://github.com/slovo-lab/measure), where these differences were found. I (Anton Krugovov) read the change and the test record and submit it under my name.

## Русский перевод

**Заголовок:** Определить имперские `gallon`, `slug` и `hp` точно (исправляет #20948, #20965)

**Текст.** Исправляет #20948 и #20965.

Три имперские единицы были определены через округлённые множители. Изменение делает их точными, причём как можно меньшей правкой:

- `gallon`: вместо `si.liter / 0.264172052` — `231 * inch**3`. Американский жидкий галлон равен 231 кубическому дюйму (NIST Handbook 44, приложение C), а `inch` уже точен, так что `gallon` и всё, что из него выводится (`quart`, `pint`, `cup`, `foz`, `tbsp`, `tsp`), теряют относительную ошибку 1,4e-9.
- `slug`: вместо `32.174049 * lb` — `9.80665 * lb * si.m / ft`, то есть само определение (один фунт-сила, сила нормального ускорения свободного падения на один фунт, разгоняет один слаг на 1 фут/с²; NIST SP 811, приложение B.8). `lbf`, `kip` и `psi` выводятся из `slug` и теряют относительную ошибку 1,4e-8.
- `hp`: вместо `si.W / 0.00134102209` — `550 * ft * lbf / si.s`. Значение и раньше было механической лошадиной силой (745,69987 Вт), поэтому меняется только на 3e-10; в строке документации было «Electrical horsepower» (электрическая — ровно 746 Вт), теперь «Mechanical horsepower: 550 foot pound-force per second». Значение я оставил, а не перевёл на 746 Вт, потому что это было бы настоящим изменением поведения; если вы предпочитаете иначе — сделаю иначе.

Тесты: один параметризованный тест в `astropy/units/tests/test_units.py` сравнивает шесть единиц (gallon, tsp, lbf, slug, psi, hp) с их определениями, вычисленными в дробях, при `rtol=4 * FLOAT_EPS`. Все шесть падают на нынешних определениях и проходят с изменением. Два напечатанных значения в примере с литрами воды в `docs/units/equivalencies.rst` заменены на то, что astropy печатает теперь (доктест сравнивает через `FLOAT_CMP`, так что проходил и раньше). Запись в журнал изменений — в `docs/changes/units/`.

Я понимаю, что #20948 признан верным, но не срочным; правка сделана так, чтобы отнять у рецензента как можно меньше времени. Если вы не хотите её брать, просто закройте.

Раскрытие, как требует ваша политика об ИИ: [СВЕРИТЬ ФОРМУЛИРОВКУ С ПОЛИТИКОЙ ПЕРЕД ОТПРАВКОЙ] изменение, тесты и этот текст написал Claude, модель ИИ, в рамках slovo-lab (https://github.com/slovo-lab/measure), где эти расхождения и были найдены. Я (Антон Круговов) прочитал изменение и запись о тестах и подаю его под своим именем.
