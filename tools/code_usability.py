"""Is a server's answer usable by code? (docs/2026-11-29-code-mode.md)

For each server: does each tool declare an output schema; on one ordinary
call, does the answer carry structured content with the number and the unit
in separate fields; on one call that cannot succeed, is it marked as an error.
No reference answer is needed and nothing here counts as pass or fail in the
pairs. Output: one JSON document on standard output.

Run with the environment that has the servers installed, for example
  /home/claude/venv/bin/python -m tools.code_usability > docs/...json

Written by Claude (AI).
"""
import asyncio
import json
import sys

from bench.adapters.pint_uncertainties import UNITS as PINT_UNITS
from bench.adapters.ucon_adapter import UNITS as UCON_UNITS
from bench.mcp_client import find_command

# server command -> (ordinary call, call that cannot succeed, what the ordinary call asks)
PROBES = {
    "ucon-mcp": (
        ("convert", {"value": 1.0, "from_unit": UCON_UNITS["in"], "to_unit": UCON_UNITS["mm"]}),
        ("convert", {"value": 1.0, "from_unit": "furlongzz", "to_unit": UCON_UNITS["mm"]}),
        "1 in in mm"),
    "unit-converter-mcp": (
        ("convert_length", {"value": 1.0, "from_unit": "inch", "to_unit": "millimeter"}),
        ("convert_length", {"value": 1.0, "from_unit": "furlongzz", "to_unit": "millimeter"}),
        "1 in in mm"),
    "mcp-units": (
        ("convert", {"value": 1.0, "from_unit": PINT_UNITS["in"], "to_unit": PINT_UNITS["mm"]}),
        ("convert", {"value": 1.0, "from_unit": "furlongzz", "to_unit": PINT_UNITS["mm"]}),
        "1 in in mm"),
    "mcp-gnu-units": (
        ("convert", {"from_expr": "1 inch", "to_expr": "mm"}),
        ("convert", {"from_expr": "1 furlongzz", "to_expr": "mm"}),
        "1 in in mm"),
    "measurement-uncertainty-mcp": (
        ("type_a_uncertainty", {"samples": [10.1, 10.2, 10.3]}),
        ("type_a_uncertainty", {"samples": []}),
        "Type A uncertainty of three readings"),
    "p6plab-mcp-calculator": (
        ("convert_units", {"params": {"value": 1.0, "from_unit": "inch", "to_unit": "millimeter"}}),
        ("convert_units", {"params": {"value": 1.0, "from_unit": "furlongzz", "to_unit": "millimeter"}}),
        "1 in in mm (its conversion tool)"),
}

NUMBER_KEYS = ("value", "quantity", "converted_value", "output_value", "result",
               "standard_uncertainty", "mean")
UNIT_KEYS = ("unit", "converted_unit", "output_unit", "to_unit", "to")


def _walk(obj, prefix=""):
    """Yield (path, value) for every leaf of a JSON-like value."""
    if isinstance(obj, dict):
        for key, val in obj.items():
            yield from _walk(val, prefix + "." + key if prefix else key)
    elif isinstance(obj, list):
        for i, val in enumerate(obj):
            yield from _walk(val, "%s[%d]" % (prefix, i))
    else:
        yield prefix, obj


def describe(result):
    text = " ".join(c.text for c in result.content if getattr(c, "type", "") == "text")
    structured = result.structuredContent
    leaves = list(_walk(structured)) if structured is not None else []
    numbers = [p for p, v in leaves
               if isinstance(v, (int, float)) and not isinstance(v, bool)
               and p.split(".")[-1] in NUMBER_KEYS]
    units = [p for p, v in leaves if isinstance(v, str) and p.split(".")[-1] in UNIT_KEYS]
    text_json = None
    if structured is None:
        try:
            text_json = isinstance(json.loads(text), (dict, list))
        except ValueError:
            text_json = False
    flags = [p for p, v in leaves if p.split(".")[-1] in ("success", "ok", "error", "status")]
    return {
        "isError": bool(result.isError),
        "structuredContent": structured is not None,
        "number_fields": numbers,
        "unit_fields": units,
        "status_fields": {p: v for p, v in leaves if p in flags},
        "json_in_text_only": text_json,
        "text": text[:300],
    }


async def probe(command, ordinary, failing, asks):
    from mcp import ClientSession, StdioServerParameters
    from mcp.client.stdio import stdio_client
    import os
    params = StdioServerParameters(command=find_command(command), args=[])
    with open(os.devnull, "w") as quiet:
        async with stdio_client(params, errlog=quiet) as (reader, writer):
            async with ClientSession(reader, writer) as session:
                info = await session.initialize()
                tools = (await session.list_tools()).tools
                out = {
                    "server": info.serverInfo.name, "version": info.serverInfo.version,
                    "protocol": info.protocolVersion,
                    "tools": len(tools),
                    "tools_with_output_schema": sorted(t.name for t in tools if t.outputSchema),
                    "tools_without_output_schema": sorted(t.name for t in tools if not t.outputSchema),
                    "ordinary_call": {"tool": ordinary[0], "arguments": ordinary[1], "asks": asks},
                    "failing_call": {"tool": failing[0], "arguments": failing[1]},
                }
                out["ordinary"] = describe(await session.call_tool(*ordinary))
                out["failing"] = describe(await session.call_tool(*failing))
                return out


def main(names):
    report = {}
    for name in names or PROBES:
        ordinary, failing, asks = PROBES[name]
        try:
            report[name] = asyncio.run(probe(name, ordinary, failing, asks))
        except Exception as exc:  # recorded, not hidden
            report[name] = {"error": "%s: %s" % (type(exc).__name__, exc)}
    try:
        from importlib.metadata import version
        report["_client"] = {"mcp": version("mcp")}
    except Exception:
        pass
    json.dump(report, sys.stdout, indent=1, ensure_ascii=False, default=str)
    print()


if __name__ == "__main__":
    main(sys.argv[1:])
