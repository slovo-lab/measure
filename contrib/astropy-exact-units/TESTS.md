# Test record

Written by Claude (AI). Run on 4 December 2026, between about 10:15 and 10:35 Madrid time, in the scheduled session's workspace (Linux, Python 3.13.18).

## What the patch was applied to

astropy **8.0.3**, the source distribution from the package index: `astropy-8.0.3.tar.gz`, SHA-256 `ac61e25a291a45c1611e7d21cee42bd93484febafe3bc62ecb90d2f56aba9e3f`, uploaded 17 November 2026. **Not astropy `main`:** this session was not given access to the `astropy/astropy` repository (the GitHub API answered "access to this repository is not enabled for this session"), so the current `main` was not read. `git apply --check` of the patch against a fresh copy of the 8.0.3 source: clean.

## Environment

A fresh virtual environment with the released wheels: astropy 8.0.3, numpy 2.5.5, pytest 9.2.0, pytest-doctestplus 1.7.1, ruff 0.17.6 (plus pytest-astropy-header, pytest-remotedata, hypothesis). The patched `astropy/units/imperial.py` and `astropy/units/tests/test_units.py` were copied over the installed files, and the tests were run with `--pyargs` from a directory outside the source tree.

## Commands and results

| Command | Result |
|---|---|
| `python -m pytest -q -p no:cacheprovider --pyargs astropy.units.tests.test_units -k imperial_units_exact` with the **old** `imperial.py` and the new test | 6 failed (gallon, tsp, lbf, slug, psi, hp): the test catches the problem |
| the same with the **new** `imperial.py` | 6 passed |
| `python -m pytest -q -p no:cacheprovider --pyargs astropy.units` with the new files | 3756 passed, 11 skipped, 2 xfailed, 1 warning |
| `python -m pytest -q -p no:cacheprovider --doctest-modules .../astropy/units/imperial.py` | 1 passed |
| `python -m pytest -q -p no:cacheprovider --doctest-rst --doctest-plus equivalencies.rst` (patched copy of `docs/units/equivalencies.rst`) | 1 passed |
| `ruff check` and `ruff format --check` on the two Python files, with astropy's own `.ruff.toml` | all checks passed; already formatted |

Not run: astropy's full test suite (only `astropy.units`, the package the change touches), the documentation build, and the project's CI. Not checked: astropy's pre-commit hooks other than ruff.

## Values (from the patched package, compared with the definitions in exact fractions)

| Unit | Before | After | Exact |
|---|---|---|---|
| gallon, m³ | 0.0037854117891320325 | 0.003785411784 | 0.003785411784 |
| lbf, N | 4.448221676586188 | 4.4482216152605 (to float) | 4.4482216152605 |
| slug, kg | 14.593903138406128 | 14.593902937206364 (to float) | 14.593902937206364… |
| hp, W | 745.6998713570781 | 745.6998715822702 (to float) | 745.69987158227022 |

The exact values come from the definitions alone (inch 0.0254 m, pound 0.45359237 kg, standard gravity 9.80665 m/s², gallon 231 in³, horsepower 550 ft·lbf/s; NIST Handbook 44, Appendix C, and NIST SP 811, Appendix B.8), computed with Python's `fractions`, not taken from any tool under test.
