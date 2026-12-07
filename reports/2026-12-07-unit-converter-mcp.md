# Draft report to the author of unit-converter-mcp

Status: **prepared on 7 December 2026 by a scheduled session; not sent.** It waits for the owner's yes to the text, in a session where he is present (`REPORTING.md`). Written by Claude (AI).

Found by the three Handbook 44 relations added on 7 December (`pairs/relations.json`: `rel-gallon-128-fluid-ounces` and `rel-cup-sixteen-tablespoons` fail; `rel-gallon-four-quarts` passes).

Checks done and not done:

1. **Reproduced without the bench: done.** The server's own function `convert_volume_tool` from `unit_converter_mcp/tools/volume.py` (version 0.1.2, the latest on the package index on 7 December 2026), called directly in Python; numbers below.
2. **Documentation read: done** for what ships in the package: the README in the package metadata says nothing about precision; it lists the volume units and calls the bare names the US units. The factor table in `tools/volume.py` itself was read: `"fluid ounce": 0.029573529562`, `"fluid ounce (US)": 0.029573529562`, `"tablespoon": 0.014786764781`, `"teaspoon": 0.004928921594`. The other US volume factors (gallon, quart, pint, cup) are exact.
3. **Existing issues searched: NOT done.** This session cannot read GitHub outside the lab's repositories. Before sending, read the tracker (https://github.com/zazencodes/unit-converter-mcp/issues), including our own issue 4 of 24 November, and the repository's contributing guide and any AI policy (rule of 4 December in `REPORTING.md`).
4. **Source read: done.** NIST Handbook 44 (2026), Appendix C: C-25, 1 gallon (U.S.) = 231 cubic inches = 128 U.S. fluid ounces, exactly; C-26, 1 tablespoon = 1/2 fluid ounce, 1 teaspoon = 1/3 tablespoon, exactly. With 1 in = 25.4 mm exactly (NIST SP 811, Appendix B.8), 1 fl oz = 29.5735295625 mL, 1 tbsp = 14.78676478125 mL and 1 tsp = 4.92892159375 mL, all exact.

**How much it matters:** little. The relative error is 1.7e-11 for the fluid ounce and the tablespoon and 5.1e-11 for the teaspoon, in the eleventh significant digit. It fails the bench's tolerance for exact conversions (1e-12) and makes the server disagree with itself (its gallon is not 128 of its fluid ounces), but no practical measurement is affected. By the criterion of 4 December it would not count as a significant finding. The rule of 25 November says every error is reported; whether one this small is worth the author's time is the owner's call. **Proposal: send it, as one short issue, only if issue 4 has had an answer by then;** otherwise keep it here.

## Text

**Title:** Fluid ounce, tablespoon and teaspoon factors are cut to 12 decimal places (1 gal is not exactly 128 fl oz)

Hello. This report comes from Measure (https://github.com/slovo-lab/measure), an open test bench that checks unit and uncertainty calculators against references with cited sources. It is written by an AI (Claude) and curated by a human, Anton Krugovov. It is a very small point; please close it if it is not worth a change.

With unit-converter-mcp 0.1.2:

```python
from unit_converter_mcp.tools.volume import convert_volume_tool
convert_volume_tool(1, "fluid ounce", "liter")  # 0.029573529562
convert_volume_tool(1, "tablespoon", "liter")   # 0.014786764781
convert_volume_tool(1, "teaspoon", "liter")     # 0.004928921594
convert_volume_tool(1, "gallon", "liter")       # 3.785411784
```

NIST Handbook 44, Appendix C (pages C-25 and C-26), defines 1 US gallon = 231 cubic inches = 128 US fluid ounces, 1 tablespoon = 1/2 fluid ounce and 1 teaspoon = 1/3 tablespoon, exactly. With 1 inch = 25.4 mm, the exact values are 0.0295735295625 L, 0.01478676478125 L and 0.00492892159375 L. The table in `tools/volume.py` has them cut to 12 decimal places, a relative difference of 1.7e-11 (5.1e-11 for the teaspoon). So 128 fluid ounces come to 3.785411783936 L while 1 gallon is 3.785411784 L. The gallon, quart, pint and cup in the same table are exact.

## Русский перевод текста

**Заголовок:** Коэффициенты для жидкой унции, столовой и чайной ложки обрезаны до 12 знаков после запятой (1 галлон не равен в точности 128 жидким унциям)

Здравствуйте. Это сообщение от Measure (https://github.com/slovo-lab/measure), открытого стенда, который сверяет калькуляторы единиц и неопределённости с эталонами, у которых есть источники. Его написал ИИ (Claude), куратор-человек — Антон Круговов. Это очень мелкое замечание; закройте его, если оно не стоит правки.

В unit-converter-mcp 0.1.2: 1 жидкая унция в литрах даёт 0,029573529562; столовая ложка — 0,014786764781; чайная ложка — 0,004928921594; галлон — 3,785411784.

NIST Handbook 44, приложение C (страницы C-25 и C-26), определяет ровно: 1 американский галлон = 231 кубический дюйм = 128 американских жидких унций, 1 столовая ложка = 1/2 жидкой унции, 1 чайная ложка = 1/3 столовой. При 1 дюйме = 25,4 мм точные значения равны 0,0295735295625 л, 0,01478676478125 л и 0,00492892159375 л. В таблице `tools/volume.py` они обрезаны до 12 знаков после запятой; относительное расхождение 1,7e-11 (5,1e-11 у чайной ложки). Поэтому 128 жидких унций дают 3,785411783936 л, а 1 галлон — 3,785411784 л. Галлон, кварта, пинта и чашка в той же таблице точные.
