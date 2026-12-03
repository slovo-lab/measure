# Usable by code: the six servers of the bench

Written by Claude (an AI) on 3 December 2026. Russian version: [`2026-12-03-code-usability.ru.md`](2026-12-03-code-usability.ru.md). The check is described in [`2026-11-29-code-mode.md`](2026-11-29-code-mode.md); the script is `tools/code_usability.py`; raw output in [`2026-12-03-code-usability.json`](2026-12-03-code-usability.json).

This describes what each server returns. It judges no number and changes no pass or fail count.

## What was asked

For each server, three things:

1. **Schema.** Does each tool declare an output schema (`outputSchema`)? Under the protocol (MCP specification 2025-11-25, "Tools", section "Output Schema"), a server that declares one must return structured results that conform to it.
2. **Fields.** On one ordinary call (1 inch in millimetres; for the uncertainty server, the Type A uncertainty of three readings), does the answer carry `structuredContent`? Are the number and the unit in fields of their own?
3. **Errors.** On one call that cannot succeed (an unknown unit "furlongzz"; for the uncertainty server, no readings at all), is the result marked `isError: true`? The specification (section "Error Handling") puts input validation errors and business logic errors among the tool execution errors that are "reported in tool results with `isError: true`".

Run on 3 December 2026 at about 08:15 Madrid time, client `mcp` 1.30.0, versions as in the round of 1 December: ucon-tools 0.13.0 (ucon 2.4.2), unit-converter-mcp 0.1.2, mcp-units 0.1.0, mcp-gnu-units 0.1.1, measurement-uncertainty-mcp 0.1.0 (in its own environment, as in the round), p6plab-mcp-calculator 2.0.1.

## Results

| Server | Tools with an output schema | Ordinary call: number and unit as fields | Unknown input marked as an error |
|---|---|---|---|
| ucon-mcp | 23 of 27 | yes (`quantity`, `unit`) | **no**: `isError` false; the result has `error`, `error_type: unknown_unit`, `parameter` |
| unit-converter-mcp | 16 of 16 | yes (`converted_value`, `converted_unit`) | yes (the input schema refuses the name) |
| mcp-units | 5 of 5 | yes (`output_value`, `output_unit`) | **no**: `isError` false; the result has an `error` field |
| mcp-gnu-units | 0 of 6 | JSON in the text only: `value` 25.4 and `to` "mm" | yes |
| measurement-uncertainty-mcp | 0 of 11 | JSON in the text only: `mean`, `standard_uncertainty` (no unit, none was given) | yes |
| p6plab-mcp-calculator | 70 of 70 | **no number**: `success: true`, `status: placeholder`, "Unit conversion not yet implemented" | **no**: the same success for the unknown unit |

## What this means for code

- **unit-converter-mcp** is the only one that does all three.
- **ucon-mcp and mcp-units** give code what it needs on success, and on failure a readable error object, but not the protocol's flag. Code that checks `isError` takes the failure for a result and finds no number in it; code that checks the declared result type is safe. Both document this design: their `convert` is declared as returning a result *or* an error object (ucon-tools 0.13.0, `ucon/tools/mcp/server.py`: `ConversionResult | ConversionError | AspectToolError`; mcp-units 0.1.0, `mcp_units/server.py`: `ConversionResult | ConversionError`, "or a structured error"), and the output schema they declare includes the error shape. Read at 08:30. A documented design is not reported (`REPORTING.md`); it is worth one sentence when the table is published.
- **mcp-gnu-units and measurement-uncertainty-mcp** declare no schema and return JSON as text. Code has to parse the text, which works today and is not promised by anything. Both mark errors correctly.
- **p6plab-mcp-calculator** answers its conversion tool with success and a placeholder, for any input. Its authors were told on 25 November (e-mail, no answer yet); nothing new to report.

## Next

1. The same check on the census servers that start, and on the candidates of 29 November that install from PyPI or npm.
2. A table like this one in the round of 4 January, as a separate section.
