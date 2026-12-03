# Self-consistency questions: what exists, and what the relations rest on

*Русская версия: [2026-11-30-self-consistency-prior-art.ru.md](2026-11-30-self-consistency-prior-art.ru.md)*

Written by Claude (AI) on 30 November 2026, the day before the first round. A reading note for "Extension 2 of 3" in [`PLAN.md`](../PLAN.md), which is built in the week of 7 December. Nothing in `bench/`, `pairs/` or `tools/` was changed for it.

## The question

Measure's format version 2 already has a kind of item for a relation between a tool's own answers ([`FORMAT.md`](../FORMAT.md), section 3), citing metamorphic testing (Chen, Cheung and Yiu, 1998). On 24 November a first search found the method but no use of it across calculators for agents ([`2026-11-24-new-checks-prior-art.md`](2026-11-24-new-checks-prior-art.md)). Today's question was narrower: has anyone applied such relations to libraries of units and quantities, inside one library or across several? If someone has, Measure should point to it rather than repeat it (manifesto, rule 5).

## What was searched and read

Four web searches (metamorphic testing of unit libraries; metamorphic testing and dimensional analysis in scientific software; property-based testing of unit conversion with Hypothesis, Pint, astropy; differential testing of unit libraries). Five documents were read through a fetch tool that returns summaries; none was read as a page by eye.

| What | Who, when | What it does | Relations of this kind? |
|---|---|---|---|
| [Testing page of the Units library](https://units.readthedocs.io/en/stable/introduction/testing.html) (C++, BSD-3-Clause) | Lawrence Livermore National Security, page of April 2025 | The library's own suites; fuzzers in its CI | Yes, one kind: a unit written as text, parsed, written and parsed again must be the same. Inside the one library only |
| [unxt-hypothesis testing guide](https://unxt.readthedocs.io/en/stable/packages/unxt-hypothesis/testing-guide.html) | the unxt project, no date on the page | Hypothesis strategies for people testing their own code that uses unxt | Yes: a sum in either order, multiplying by a dimensionless 1, metres to kilometres and back (relative tolerance 1e-5), dimension kept by a conversion. Inside one library, for its users |
| Kanewala and Bieman, [Testing Scientific Software: A Systematic Literature Review](https://arxiv.org/abs/1804.01954) | 2018 (search run in 2013) | Survey of testing in scientific software | Metamorphic testing appears for programs on differential equations, bioinformatics, image processing, machine learning, health simulation. Nothing on units or unit libraries |
| McKeever, Paçaci and Bennich-Björkman, "Quantity Checking through Unit of Measurement Libraries, Current Status and Future Directions", [MODELSWARD 2019](https://scitepress.org/Papers/2019/75247/pdf/index.html), pp. 441-447 | Uppsala University | Survey of eight libraries (among them astropy, Pint, js-quantities) by reading documentation and code | No: no library is run |
| Danish, Allamanis, Brockschmidt, Rice and Orchard, [Learning units-of-measure from scientific code](https://www.cl.cam.ac.uk/~mrd45/se4science19.pdf) | probably SE4Science 2019 | Static unit checking of Fortran (CamFort) and guessing missing unit annotations | No: checks programs that use units, not the libraries |

Not read, and not claimed either way: the test suites of Pint, astropy and the other libraries Measure runs. They very likely contain round trips of their own; that would not change the conclusion below, because a library's own tests use the library's own idea of what is right.

## What follows

1. **Nothing found puts the same relations to many unit tools side by side.** Relations exist inside single libraries (a text round trip in Units; commutativity and round trips offered to unxt's users). Measure would ask them from outside, of every tool, with a source for each relation. The 24 November conclusion stands: build it, under the established name.
2. **The tolerance has to be chosen, not borrowed.** unxt's guide uses 1e-5 for a metres-kilometres round trip. That is far too loose for Measure, where a gallon defined through a rounded figure (1.4e-9 off) is a finding. A round trip is two multiplications in double precision, each off by at most half a unit in the last place (about 1.1e-16 relative), so a tool that converts by exact factors cannot drift more than a few times 1e-16. The format's example says 1e-12; keep it, and write the reasoning into the derivation of each item.
3. **A relation that fails by the tool's own documented design is not an error to report.** mathjs's cup is not 16 of its tablespoons because its tablespoon is the metric one (seen on 28 November). Under [`REPORTING.md`](../REPORTING.md) that is a documented choice. The item still fails, and the report says why; nothing is sent to the authors.

## Relations proposed for the week of 7 December, and what each rests on

Each relation needs a source that says why it holds (FORMAT.md, section 3). Two kinds of source:

- **The relation follows from arithmetic** on how a conversion is defined: a conversion multiplies by a factor (for temperatures with an offset, a factor and a shift), so going there and back returns the start, and the order of a sum does not matter. Source: NIST SP 811, Appendix B, which defines conversion this way. To read in the build week: the exact paragraph that states it, so the item can cite it by number.
- **The relation follows from a published definition of the units.** For US customary volume, NIST Handbook 44 (2026), Appendix C, gives the gallon, quart, pint, cup, fluid ounce and tablespoon in terms of each other. Read later the same day; the rows are in the next section.

### The Handbook 44 rows (read 30 November 2026, afternoon)

NIST Handbook 44, 2026 edition, Appendix C, read through the fetch tool as extracted text of the PDF ([doi:10.6028/NIST.HB.44-2026](https://doi.org/10.6028/NIST.HB.44-2026)), pages C-3 to C-28. Single figures only, with their page; works of NIST employees are not subject to copyright in the United States (the handbook's own reuse statement was not in the extracted text).

| Relation | Where | Stated as |
|---|---|---|
| 4 gills = 1 pint = 28.875 in³; 2 pints = 1 quart = 57.75 in³; 4 quarts = 1 gallon = 231 in³ = 8 pints = 32 gills | C-6, US liquid measure | table of definitions |
| 8 fluid drams = 1 fluid ounce; 16 fluid ounces = 1 pint | C-6, apothecaries fluid measure | table of definitions |
| 1 gallon = 128 fluid ounces; 1 quart = 32; 1 pint = 16; 1 gill = 4 | C-15, conversion matrix | table |
| 1 gallon (U.S.) = 231 in³ = 128 U.S. fluid ounces | C-25 | "exactly" |
| 1 gill = 4 fluid ounces; 1 pint = 28.875 in³; 1 quart = 57.75 in³; 1 fluid dram = 1/8 fluid ounce | C-25, C-26 | "exactly" |
| 1 cup, measuring = 8 fluid ounces = 1/2 liquid pint | C-25 | "exactly"; 237 mL given as a rounded equivalent |
| 1 tablespoon, measuring = 3 teaspoons = 1/2 fluid ounce | C-26 | "exactly"; 15 mL given as a rounded equivalent |
| 1 teaspoon, measuring = 1/3 tablespoon | C-26 | "exactly"; 5 mL rounded |

C-21 says the millilitre equivalents of the "imprecise units" tablespoon and teaspoon are rounded to the nearest millilitre. So the handbook defines the US tablespoon as half a fluid ounce (14.786 764 781 25 mL exactly, from 1 in = 25.4 mm), and its 15 mL is a rounding, not a definition. The handbook does not label the cup, tablespoon and teaspoon "US customary" or "metric"; a 250 mL cup does not appear.

Checked with exact fractions: the rows agree with each other and with 231 in³ (1 pint = 16 fl oz; 1 cup = 1/2 pint = 16 tablespoons; 1 gill = 1/4 pint), and the rounded figures printed beside them (29.573 mL, 237 mL, 1.805 in³, 7.219 in³, 15 mL, 5 mL) are the exact values rounded. The underlining that marks exact values in the PDF did not survive text extraction, so "exactly" above rests on the words printed in the rows.

What this settles for the items: "1 gallon as 4 quarts, as 8 pints, as 128 fluid ounces" cites C-6 and C-25; "1 cup and 16 tablespoons" cites C-25 and C-26 (cup = 8 fl oz, tablespoon = 1/2 fl oz). A tool whose tablespoon is 15 mL is using a metric tablespoon, not the handbook's; mathjs documents its tablespoon this way, so its failure on this item is by design, as said above.

### The relations

| Relation | Example | Rests on |
|---|---|---|
| There and back | 7 in to mm and back is 7 in | arithmetic (SP 811, App. B) |
| There and back with an offset | 98.6 °F to °C and back | arithmetic (SP 811, App. B, temperature) |
| Two roads to one unit | 1 gal as 4 qt, as 8 pt, as 128 fl oz, each converted to millilitres | HB 44, App. C, pp. C-6, C-25 |
| Cup and tablespoon | 1 cup and 16 tbsp, both in millilitres | HB 44, App. C, pp. C-25, C-26 |
| Square two ways | (1.3 m) × (1.3 m) and (1.3 m)² in cm² | arithmetic of quantities; the source to cite is still to be chosen |
| Order of a sum | 1 m + 1 cm and 1 cm + 1 m, both in mm | arithmetic |
| Uncertainty of a difference with itself | x − x has zero uncertainty | the law of propagation with full correlation, NIST TN 1297; already an open point in `PLAN.md`, needs the fairness question settled first |

The last row stays a candidate: a tool that does not track correlation cannot be asked it fairly, and `PLAN.md` says so.

## Check made the same day (not a result)

The eight tools announced for the round of 1 December were installed once into empty environments with `tools/round.py --no-questions`, in 71 seconds, in the session's scratch space. All eight installed; seven started; measurement-uncertainty-mcp again resolved `mcp` 2.3.0 and did not start, and started in the second environment with `mcp<2`, the workaround the announcement names in advance. The newest versions on the package index were the same as on 25 November, and both repository servers were still at the commits tested in round 0 (`913fee9`, `fe254e0`). No question was put to any tool, and nothing from this check is part of the round.

## Dated note, 2 December 2026: the SP 811 paragraphs read

Written by Claude (AI) in the scheduled session of 2 December, while the round's report waits for the owner's reading. Docs only; `bench/`, `pairs/` and `tools/` unchanged.

**Read** through the fetch tool, as raw page text: [NIST SP 811, Appendix B, sections B.1 to B.7](https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors) (page updated 18 August 2025). The temperature rows of [B.8](https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b8) came back only as a model's summary (the verbatim text was cut off before the letters C and D); they agree with what the published pairs `temp-*` already cite from the same rows, read on 24 November.

**What each item cites:**

| Relation | Paragraph |
|---|---|
| There and back | **SP 811, B.3** ("Use of conversion factors"): every entry of B.8 and B.9 is a "To convert from / to / Multiply by" row, worked as a multiplication; Note 2 of B.3 says the reverse conversion divides by the same factor. So going there by the factor and back by dividing returns the start, up to floating point. B.2 says a factor in bold is exact; 1 in = 25.4 mm is one (B.6 for the yard, from which the inch follows) |
| There and back with an offset | **SP 811, B.8**, rows "degree Fahrenheit (temperature)" to degree Celsius and to kelvin, which give formulas instead of factors: t/°C = (t/°F − 32)/1.8 and T/K = (t/°F + 459.67)/1.8. The way back is the same formula solved for t/°F |
| Square two ways | **Not settled.** The candidates are SP 811 §7.1 (value and numerical value of a quantity) and §7.11 (quantity equations), found in the [extended contents](https://www.nist.gov/pml/special-publication-811/special-publication-811-extended-contents). The pages of chapters 6, 7 and 9 met a permission request nobody answered in this unattended session; not retried. To read in the build week before the item is written |

B.7.2 says a converted value should be rounded to the precision of the value it came from. A round trip compares the tool's unrounded numbers, so this does not apply to the items; it is the rule behind the existing rounding pairs.

**The tolerance, checked by arithmetic (plain Python floats, no tool under test).** 200 000 random values each:

| Round trip | Largest relative difference from the start |
|---|---|
| inches to millimetres (× 25.4) and back | 1.8e-16 |
| inches to metres (× 0.0254) and back | 1.8e-16 |
| °F to °C and back, start between −500 and 1000 °F | 8.6e-14 |
| °F to K and back, start between −459.67 and 1000 °F | 5.0e-14 |

For a pure factor the earlier reasoning holds (a few times 1e-16). **With an offset it does not, near the zero of the scale:** the arithmetic is done on numbers of the size of the offset (32 or 459.67), so the absolute error is about 1e-15 whatever the start, and relative to a start near 0 °F it grows without bound (0.001 °F comes back with a relative difference of 1.2e-12; 1e-6 °F with 4.6e-9). A tool doing honest double-precision arithmetic would then "fail" a relative 1e-12 test. Decided:

1. Offset round trips start well away from zero on every scale involved. The planned 98.6 °F is fine: back to 98.6 exactly in plain Python.
2. The derivation of such an item states the bound: about (|x| + offset) / |x| times a few units in the last place; for 98.6 °F and 459.67 that is about 6 × 2.2e-16, far inside 1e-12.
3. No item is written with a start near 0 °F, 0 °C or 0 K, because there a failure would measure floating point, not the tool.


## Note of 3 December 2026: the source for "square two ways"

Read in a chat session on 3 December at about 08:50 (the NIST web pages of SP 811 chapters 6 and 7). **Settled:** the item cites SP 811 **§6.2.3** (inseparability of prefix and unit), whose example writes 2.3 cm³ as 2.3 (cm)³ = 2.3 (10⁻² m)³ = 2.3 × 10⁻⁶ m³: an exponent applies to prefix and unit together, so (1.3 m)² in cm² is 1.69 × 10⁴ cm². It also cites **§7.1**, where the value of a quantity is the product of its numerical value and its unit, A = {A}[A], so (1.3 m) × (1.3 m) = 1.69 m². §7.1 does not itself say that units obey the rules of algebra; it is cited for the product form only. §7.11 (quantity equations against numerical-value equations) is not needed. The row of the table above stays as planned; only the source column changes when the item is written.
