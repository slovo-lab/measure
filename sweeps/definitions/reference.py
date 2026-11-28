"""Exact values of units whose definition is fixed in metric terms.

Every value here is computed with exact fractions from printed definitions,
never from a tool under test. Each unit carries:

- `defined_as`: the printed relation it is built from, and where it is printed;
- `si`: the SI unit it is expressed in;
- `nist_printed`: the factor NIST SP 811 (2008), Appendix B.8, prints for the
  same unit, as printed (seven significant digits unless marked exact), and
  whether NIST marks it exact (bold).

`check()` confirms that every exact value agrees with what NIST prints: equal
where NIST marks the factor exact, equal after rounding to the printed digits
where it does not.

Sources (read on 28 November 2026 through a fetch tool that answers questions
about a document's text; the pages themselves were not seen):

- NIST SP 811, Guide for the Use of the International System of Units (SI),
  2008 edition, Appendix B.8.
  https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b8
- NIST Handbook 44, 2026 edition, Appendix C, General Tables of Units of
  Measurement. https://doi.org/10.6028/NIST.HB.44-2026

Works of NIST employees are not subject to copyright in the United States;
only single figures are taken here, with their source.

Written by Claude (AI).
"""
from fractions import Fraction as F

SP811 = "NIST SP 811 (2008), Appendix B.8"
HB44 = "NIST Handbook 44 (2026), Appendix C"

# Base relations, each printed as exact.
INCH = F("0.0254")            # HB44 p. C-21, 1 inch = 2.54 cm (exactly); SP811 bold
POUND = F("0.45359237")       # HB44 p. C-27 and C-19, 453.592 37 g (exactly)
LITRE = F("0.001")            # SP811 bold
IMP_GALLON = F("4.54609") * LITRE   # SP811 bold, 4.546 09 E-03 m3
G_N = F("9.80665")            # SP811 bold, kilogram-force 9.806 65 N

FOOT = 12 * INCH              # HB44 p. C-5, 12 inches = 1 foot
YARD = 3 * FOOT               # HB44 p. C-5
MILE = 5280 * FOOT            # HB44 p. C-5
US_GALLON = 231 * INCH ** 3   # HB44 p. C-6, 4 quarts = 1 gallon = 231 cubic inches
US_PINT = US_GALLON / 8       # HB44 p. C-6, 8 pints
US_FLOZ = US_PINT / 16        # HB44 (2008) p. C-3, 16 fluid ounces = 1 pint
US_TBSP = US_FLOZ / 2         # HB44 p. C-25, 1 tablespoon = 1/2 fluid ounce (exact)
GRAIN = POUND / 7000          # HB44 p. C-7, 1 pound = 7000 grains
LBF = POUND * G_N             # pound-force: the force of gravity on a pound at standard gravity

UNITS = [
    # id, si, exact value, defined_as, nist (printed, bold)
    ("inch", "m", INCH, "2.54 cm exactly (HB44 p. C-21)", ("2.54 E-02", True)),
    ("foot", "m", FOOT, "12 inches (HB44 p. C-5)", ("3.048 E-01", True)),
    ("yard", "m", YARD, "3 feet (HB44 p. C-5)", ("9.144 E-01", True)),
    ("mile", "m", MILE, "5280 feet (HB44 p. C-5); international mile", ("1.609 344 E+03", True)),
    ("nautical_mile", "m", F(1852), "1852 m (SP811 row 'mile, nautical')", ("1.852 E+03", True)),
    ("mil", "m", INCH / 1000, "0.001 inch (SP811 row 'mil (0.001 in)')", ("2.54 E-05", True)),
    ("angstrom", "m", F(1, 10 ** 10), "1e-10 m (SP811)", ("1.0 E-10", True)),
    ("square_inch", "m^2", INCH ** 2, "square of the inch", ("6.4516 E-04", True)),
    ("square_foot", "m^2", FOOT ** 2, "144 square inches (HB44 p. C-6)", ("9.290 304 E-02", True)),
    ("square_yard", "m^2", YARD ** 2, "9 square feet (HB44 p. C-6)", ("8.361 274 E-01", False)),
    ("square_mile", "m^2", MILE ** 2, "27 878 400 square feet (HB44 p. C-6)", ("2.589 988 E+06", False)),
    ("hectare", "m^2", F(10 ** 4), "10 000 m2 (SP811)", ("1.0 E+04", True)),
    ("cubic_inch", "m^3", INCH ** 3, "cube of the inch", ("1.638 706 E-05", False)),
    ("cubic_foot", "m^3", FOOT ** 3, "1728 cubic inches (HB44 p. C-6)", ("2.831 685 E-02", False)),
    ("cubic_yard", "m^3", YARD ** 3, "27 cubic feet (HB44 p. C-6)", ("7.645 549 E-01", False)),
    ("litre", "m^3", LITRE, "1 dm3 (SP811)", ("1.0 E-03", True)),
    ("us_gallon", "m^3", US_GALLON, "231 cubic inches (HB44 p. C-6)", ("3.785 412 E-03", False)),
    ("us_quart", "m^3", US_GALLON / 4, "1/4 gallon (HB44 p. C-6)", ("9.463 529 E-04", False)),
    ("us_pint", "m^3", US_PINT, "1/8 gallon (HB44 p. C-6)", ("4.731 765 E-04", False)),
    ("us_cup", "m^3", 8 * US_FLOZ, "8 fluid ounces (HB44 p. C-25)", ("2.365 882 E-04", False)),
    ("us_fluid_ounce", "m^3", US_FLOZ, "1/16 pint (HB44 2008 p. C-3)", ("2.957 353 E-05", False)),
    ("us_tablespoon", "m^3", US_TBSP, "1/2 fluid ounce (HB44 p. C-25)", ("1.478 676 E-05", False)),
    ("us_teaspoon", "m^3", US_TBSP / 3, "1/3 tablespoon (HB44 p. C-26)", ("4.928 922 E-06", False)),
    ("us_bushel", "m^3", F("2150.42") * INCH ** 3, "2150.42 cubic inches (HB44 p. C-6)", ("3.523 907 E-02", False)),
    ("us_dry_pint", "m^3", F("2150.42") * INCH ** 3 / 64, "1/64 bushel (HB44 p. C-6: 2 pints a quart, 8 quarts a peck, 4 pecks a bushel)", ("5.506 105 E-04", False)),
    ("oil_barrel", "m^3", 42 * US_GALLON, "42 US gallons (SP811 row 'barrel [for petroleum, 42 gallons (U.S.)]')", ("1.589 873 E-01", False)),
    ("imperial_gallon", "m^3", IMP_GALLON, "4.546 09 L (SP811 bold)", ("4.546 09 E-03", True)),
    ("imperial_fluid_ounce", "m^3", IMP_GALLON / 160, "1/160 imperial gallon (HB44 p. C-8)", ("2.841 306 E-05", False)),
    ("pound", "kg", POUND, "453.592 37 g exactly (HB44 p. C-27)", ("4.535 924 E-01", False)),
    ("ounce", "kg", POUND / 16, "1/16 pound (HB44 p. C-7)", ("2.834 952 E-02", False)),
    ("grain", "kg", GRAIN, "1/7000 pound (HB44 p. C-7)", ("6.479 891 E-05", True)),
    ("troy_ounce", "kg", 480 * GRAIN, "480 grains (HB44 p. C-7)", ("3.110 348 E-02", False)),
    ("short_hundredweight", "kg", 100 * POUND, "100 pounds (HB44 p. C-7)", ("4.535 924 E+01", False)),
    ("long_hundredweight", "kg", 112 * POUND, "112 pounds (HB44 p. C-7)", ("5.080 235 E+01", False)),
    ("short_ton", "kg", 2000 * POUND, "2000 pounds (HB44 p. C-7)", ("9.071 847 E+02", False)),
    ("long_ton", "kg", 2240 * POUND, "2240 pounds (HB44 p. C-7)", ("1.016 047 E+03", False)),
    ("tonne", "kg", F(1000), "1000 kg (SP811)", ("1.0 E+03", True)),
    ("metric_carat", "kg", F(2, 10 ** 4), "200 mg (SP811 row 'carat, metric')", ("2.0 E-04", True)),
    ("kilogram_force", "N", G_N, "9.806 65 N (SP811)", ("9.806 65 E+00", True)),
    ("pound_force", "N", LBF, "pound at standard gravity, 9.806 65 m/s2 (SP811 rows 'pound-force' and 'kilogram-force')", ("4.448 222 E+00", False)),
    ("dyne", "N", F(1, 10 ** 5), "1e-5 N (SP811)", ("1.0 E-05", True)),
    ("psi", "Pa", LBF / INCH ** 2, "pound-force per square inch", ("6.894 757 E+03", False)),
    ("atmosphere", "Pa", F(101325), "101 325 Pa (SP811 'atmosphere, standard')", ("1.013 25 E+05", True)),
    ("bar", "Pa", F(10 ** 5), "1e5 Pa (SP811)", ("1.0 E+05", True)),
    ("kgf_per_cm2", "Pa", G_N * 10 ** 4, "kilogram-force per square centimetre (SP811)", ("9.806 65 E+04", True)),
    ("calorie_thermochemical", "J", F("4.184"), "4.184 J (SP811 'calorie th')", ("4.184 E+00", True)),
    ("calorie_international", "J", F("4.1868"), "4.1868 J (SP811 'calorie IT')", ("4.1868 E+00", True)),
    ("kilowatt_hour", "J", F(36 * 10 ** 5), "3.6 MJ (SP811)", ("3.6 E+06", True)),
    ("erg", "J", F(1, 10 ** 7), "1e-7 J (SP811)", ("1.0 E-07", True)),
    ("foot_pound_force", "J", FOOT * LBF, "foot times pound-force", ("1.355 818 E+00", False)),
    ("horsepower", "W", 550 * FOOT * LBF, "550 ft lbf/s (SP811 row 'horsepower (550 ft·lbf/s)')", ("7.456 999 E+02", False)),
    ("mile_per_hour", "m/s", MILE / 3600, "mile per hour", ("4.4704 E-01", True)),
    ("knot", "m/s", F(1852, 3600), "nautical mile per hour (SP811 row 'knot (nautical mile per hour)')", ("5.144 444 E-01", False)),
    ("foot_per_second", "m/s", FOOT, "foot per second", ("3.048 E-01", True)),
    ("minute", "s", F(60), "60 s (SP811)", ("6.0 E+01", True)),
    ("hour", "s", F(3600), "3600 s (SP811)", ("3.6 E+03", True)),
    ("day", "s", F(86400), "86 400 s (SP811)", ("8.64 E+04", True)),
]


def _printed_value(text):
    mantissa, exponent = text.replace(" ", "").split("E")
    return F(mantissa) * F(10) ** int(exponent), len(mantissa.replace(".", "").lstrip("0"))


def _round_to(value, digits):
    from decimal import Decimal, ROUND_HALF_EVEN, localcontext
    with localcontext() as ctx:
        ctx.prec = 60
        exact = Decimal(value.numerator) / Decimal(value.denominator)
        quantum = Decimal(1).scaleb(exact.adjusted() - digits + 1)
        return F(exact.quantize(quantum, rounding=ROUND_HALF_EVEN))


def check():
    """Return a list of disagreements between the exact values and NIST's print."""
    problems = []
    for uid, _si, value, _how, (printed, bold) in UNITS:
        number, digits = _printed_value(printed)
        if bold:
            if value != number:
                problems.append((uid, "NIST prints exact %s, computed %s" % (printed, float(value))))
        elif _round_to(value, digits) != number:
            problems.append((uid, "NIST prints %s, computed %r" % (printed, float(value))))
    return problems


if __name__ == "__main__":
    bad = check()
    print("%d units, %d disagreements with NIST's printed factors" % (len(UNITS), len(bad)))
    for item in bad:
        print(" ", *item)
