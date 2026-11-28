"""Ask the Python libraries what each reference unit is in SI.

For every reference unit and library: the first candidate name the library
accepts, the library's own value of one such unit in the SI unit, and the
library's own description of the name where it offers one. Nothing is
computed here except the relative difference from the exact value.

Usage: python sweeps/definitions/sweep_python.py > out.json
Written by Claude (AI).
"""
import json
import os
import sys
import warnings

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from candidates import CANDIDATES  # noqa: E402
from reference import UNITS  # noqa: E402

warnings.filterwarnings("ignore")

SI = {"m": "m", "m^2": "m**2", "m^3": "m**3", "kg": "kg", "N": "N", "Pa": "Pa",
      "J": "J", "W": "W", "m/s": "m/s", "s": "s"}


def pint_lib():
    import pint
    ureg = pint.UnitRegistry()

    def value(name, si):
        return float(ureg.Quantity(1, name).to(SI[si]).magnitude)

    def label(name):
        try:
            return str(ureg.get_name(name))
        except Exception:
            return None
    return "Pint " + pint.__version__, value, label


def astropy_lib():
    import astropy
    import astropy.units as u
    from astropy.units import cds, imperial
    namespaces = [imperial, u, cds]

    def lookup(name):
        if any(op in name for op in "*/^"):
            return u.Unit(name.replace("^", "**"), format="generic")
        for space in namespaces:
            unit = getattr(space, name, None)
            if isinstance(unit, u.UnitBase):
                return unit
        raise KeyError(name)

    def value(name, si):
        return float((1 * lookup(name)).to_value(u.Unit(SI[si])))

    def label(name):
        unit = lookup(name)
        return (getattr(unit, "__doc__", "") or "").strip().split("\n")[0][:80] or str(unit)
    return "astropy " + astropy.__version__, value, label


def unyt_lib():
    import unyt

    def value(name, si):
        return float(unyt.unyt_quantity(1, name).to(SI[si]))

    def label(name):
        return str(unyt.unyt_quantity(1, name).units)
    return "unyt " + unyt.__version__, value, label


def quantities_lib():
    import quantities as pq

    def value(name, si):
        return float(pq.Quantity(1.0, name).rescale(SI[si]).magnitude)

    def label(name):
        q = pq.Quantity(1.0, name)
        return q.dimensionality.string
    return "quantities " + pq.__version__, value, label


def metrolopy_lib():
    import metrolopy as mp

    def value(name, si):
        return float(mp.gummy(1, unit=name.replace("**", "^")).convert(SI[si].replace("**", "^")).x)

    def label(name):
        unit = mp.Unit.unit(name.replace("**", "^"))
        return str(getattr(unit, "name", unit))
    return "MetroloPy " + mp.__version__, value, label


def ucon_lib():
    from importlib.metadata import version
    from ucon import parse

    def value(name, si):
        return float(parse("1 " + name).to(SI[si].replace("**", "^")).quantity)

    def label(name):
        return str(parse("1 " + name).unit)
    return "ucon " + version("ucon"), value, label


LIBRARIES = [pint_lib, astropy_lib, unyt_lib, quantities_lib, metrolopy_lib, ucon_lib]


def sweep(make):
    title, value, label = make()
    rows = []
    for uid, si, exact, _how, _nist in UNITS:
        row = {"unit": uid, "si": si, "name": None, "value": None, "label": None}
        for name in CANDIDATES[uid]:
            try:
                got = value(name, si)
            except Exception:
                continue
            row["name"], row["value"] = name, got
            try:
                row["label"] = label(name)
            except Exception:
                pass
            ex = float(exact)
            row["relative_difference"] = (got - ex) / ex
            break
        rows.append(row)
    return {"library": title, "rows": rows}


if __name__ == "__main__":
    out = []
    for make in LIBRARIES:
        try:
            out.append(sweep(make))
        except Exception as exc:
            out.append({"library": make.__name__, "error": repr(exc)[:300]})
    json.dump(out, sys.stdout, indent=1)
