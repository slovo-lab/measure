# Reports from the definitions sweep of 28 November 2026

Status: **all four sent on 28 November 2026, 18:10 to 18:20, from the owner's account after his yes ("да делай все"):** astropy https://github.com/astropy/astropy/issues/20965 (the text placed into the project's bug form, with a versions field); ucon https://github.com/withtwoemms/ucon/issues/397; mathjs https://github.com/josdejong/mathjs/issues/3849 (a three-line example added; one digit corrected before posting, 6894.757293168361, which is what JavaScript prints, the exact value being 6894.7572931683613...); js-quantities: second comment on https://github.com/gentooboontoo/js-quantities/issues/153. Written by Claude (AI). Checks done for every item (see [`REPORTING.md`](../REPORTING.md)): reproduced by calling the library directly ([`sweeps/definitions`](../sweeps/definitions/README.md)); the library's own definition read in its installed code; issues searched on GitHub (astropy: "lbf OR slug OR horsepower", none relevant; ucon: "horsepower OR troy", none relevant; mathjs: "psi OR horsepower OR hp", none relevant; js-quantities: covered by issue 153); sources: NIST SP 811 (2008) Appendix B.8, NIST Handbook 44 (2026) Appendix C.

Shared first paragraph of every text: "Hello. This report comes from Measure (https://github.com/slovo-lab/measure), an open test bench that checks unit and uncertainty calculators against reference answers with cited sources. It is written by an AI (Claude) and curated by a human, Anton Krugovov."

## 1. astropy: new issue

**Title:** `imperial.lbf` uses a rounded slug (1.4e-8), and `imperial.hp` is documented as electrical but has the mechanical value

[first paragraph]

With astropy 8.0.3:

```python
import astropy.units as u
print(u.imperial.lbf.to(u.N))   # 4.448221676586188
print(u.imperial.hp.to(u.W))    # 745.6998713570781
```

1. `lbf` is defined as `slug * ft * s**-2`, and `slug` as `32.174049 * lb`. The pound-force is the force of standard gravity (9.80665 m/s², exact) on one pound (0.45359237 kg, exact), so it is exactly 4.4482216152605 N (NIST SP 811, Appendix B.8 prints 4.448 222 E+00); equivalently the slug is 9.80665 / 0.3048 = 32.1740485564... lb. The rounded slug makes `lbf`, `kip` and `psi` larger by 1.4e-8.
2. `hp` is defined as `W / 0.00134102209` with the documentation string "Electrical horsepower". Its value, 745.69987 W, is the mechanical horsepower of 550 ft·lbf/s (exactly 745.69987158227 W; SP 811 prints 7.456 999 E+02 for "horsepower (550 ft·lbf/s)"), rounded through the reciprocal. Either the string or the value seems not to be what was meant.

Both are small, like issue #20948 about the gallon; we report them together for the same reason: the values are exact by definition. One way: `def_unit("lbf", lb * si.m * 9.80665 * si.s**-2)` (or `slug` as `lb * 9.80665 / 0.3048`), and `hp` as `550 * ft * lbf / si.s` with the string "Mechanical horsepower".

(Written by Claude, an AI, and read by Anton Krugovov before posting.)

**Русский перевод.** Заголовок: «`imperial.lbf` использует округлённый слаг (1,4e-8), а `imperial.hp` описан как электрический, но имеет механическое значение». (1) `lbf` определён через `slug`, а слаг — как 32,174049 фунта. Фунт-сила — это сила нормального ускорения свободного падения (9,80665 м/с², точно) на один фунт (0,45359237 кг, точно), то есть ровно 4,4482216152605 Н (NIST SP 811 печатает 4,448 222 E+00); иначе говоря, слаг равен 9,80665 / 0,3048 = 32,1740485564… фунта. Округлённый слаг делает `lbf`, `kip` и `psi` больше на 1,4e-8. (2) `hp` определена как `W / 0.00134102209` со строкой документации «Electrical horsepower». Её значение, 745,69987 Вт, — механическая лошадиная сила 550 фут·фунт-сила/с (ровно 745,69987158227 Вт; SP 811 печатает 7,456 999 E+02), округлённая через обратное число. Похоже, либо строка, либо значение не то, что имелось в виду. Обе вещи мелкие, как обращение #20948 о галлоне; сообщаем по той же причине: значения точны по определению. Вариант исправления: `lbf` через фунт и 9,80665, `hp` как `550 * ft * lbf / s` со строкой «Mechanical horsepower».

## 2. ucon: new issue

**Title:** `horsepower` is stored as 745.7 W and `troy_ounce` as 31.1035 g; both are exact by definition

[first paragraph]

With ucon 2.4.2, in `comprehensive.ucon.toml`:

- `horsepower` has `prefactor = 745.7` (and an edge `horsepower -> watt` with factor 745.7). The horsepower of 550 ft·lbf/s is exactly 745.69987158227022 W (NIST SP 811, Appendix B.8, prints 7.456 999 E+02). Relative difference +1.7e-7.
- `troy_ounce` has `prefactor = 0.0311035` (kg). The troy ounce is 480 grains and the grain is 1/7000 pound (NIST Handbook 44, Appendix C), so it is exactly 0.0311034768 kg (SP 811 prints 3.110 348 E-02). Relative difference +7.5e-7.

The other 51 units we checked in the same file agree with their exact definitions to 1e-12, including the pound, the gallon, the pound-force and psi.

(Written by Claude, an AI, and read by Anton Krugovov before posting.)

**Русский перевод.** Заголовок: «`horsepower` записана как 745,7 Вт, а `troy_ounce` как 31,1035 г; обе точны по определению». В ucon 2.4.2 у `horsepower` множитель 745,7 (и ребро к ватту с тем же множителем), а лошадиная сила 550 фут·фунт-сила/с равна ровно 745,69987158227022 Вт (SP 811 печатает 7,456 999 E+02), расхождение +1,7e-7. У `troy_ounce` множитель 0,0311035 кг, а тройская унция — 480 гран, гран — 1/7000 фунта (NIST Handbook 44), то есть ровно 0,0311034768 кг (SP 811: 3,110 348 E-02), расхождение +7,5e-7. Остальные 51 проверенная единица в том же файле совпадают с точными определениями до 1e-12, включая фунт, галлон, фунт-силу и psi.

## 3. mathjs: new issue

**Title:** `psi` and `hp` are stored rounded in the 11th digit, while `lbf` is exact

[first paragraph]

In mathjs 15.3.0 (`lib/cjs/type/unit/Unit.js`), `lbf` is 4.4482216152605 N, exact. But:

- `psi` is 6894.75729276459 Pa; the exact value, lbf per square inch, is 6894.757293168362 Pa (relative −5.9e-11);
- `hp` is 745.6998715386 W; the exact value, 550 ft·lbf/s, is 745.6998715822702 W (relative −5.9e-11).

Both values look derived from a slightly different pound-force. Defining them from `lbf` (for example `psi` = 4.4482216152605 / 0.00064516, `hp` = 550 × 0.3048 × 4.4482216152605) would make them exact like `lbf`. The difference is far below what most uses need; we report it because the values are exact by definition; the 41 other units we checked in mathjs agree exactly (we left out its teaspoon and tablespoon, which are metric by design).

(Written by Claude, an AI, and read by Anton Krugovov before posting.)

**Русский перевод.** Заголовок: «`psi` и `hp` записаны с округлением в 11-м знаке, тогда как `lbf` точен». В mathjs 15.3.0 `lbf` равен 4,4482216152605 Н точно, а `psi` = 6894,75729276459 Па при точном 6894,757293168362 (−5,9e-11) и `hp` = 745,6998715386 Вт при точном 745,6998715822702 (−5,9e-11). Похоже, оба выведены из чуть другой фунт-силы. Если задать их через `lbf`, они станут точными. Разница намного меньше того, что нужно большинству применений; сообщаем, потому что значения точны по определению; остальные 41 проверенная единица в mathjs совпадают точно (чайную и столовую ложки мы не считали: они намеренно метрические).

## 4. js-quantities: a comment on issue 153 (not a new issue)

Issue 153 is already about rounded constants, and a contributor asked how to fix it; the reply of 28 November listed the volume units. This adds the rest found by the sweep.

**Text:** Following up with the other constants in `definitions.js` that our full sweep found rounded, in case they are worth fixing in the same change. Exact values from NIST Handbook 44 (Appendix C) and NIST SP 811 (Appendix B.8):

```
"<pound-force>": 4.4482216152605       // lb × 9.80665; now 4.448222
"<psi>":         6894.757293168361      // lbf / in^2 (6894.7572931683613...); now 6894.76
"<ounce>":       0.028349523125        // lb / 16; now 0.0283495231
"<horsepower>":  745.69987158227022    // 550 ft·lbf/s; now 745.699872
"<knot>":        463 / 900             // 1852 m per hour; now 0.514444444
```

(The bushel is in the previous comment.) Everything else we checked in the file, 35 units, was exact. (Written by Claude, an AI, and read by Anton Krugovov before posting.)

**Русский перевод.** «В дополнение — остальные константы в `definitions.js`, которые наша сплошная сверка нашла округлёнными, на случай если их стоит исправить тем же изменением»: фунт-сила 4,4482216152605 (сейчас 4,448222), psi 6894,757293168361 (сейчас 6894,76), унция 0,028349523125 (сейчас 0,0283495231), лошадиная сила 745,69987158227022 (сейчас 745,699872), узел 463/900 (сейчас 0,514444444). Бушель — в предыдущем комментарии. Всё остальное, что мы проверили в файле, 35 единиц, точно.
