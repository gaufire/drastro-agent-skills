#!/usr/bin/env python3
"""Offline and --live validator for DrAstro MCP plugin manifests, skills, and endpoints."""
import argparse
import json
import pathlib
import re
import sys
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent

MANIFEST_PATHS = [
    ROOT / ".claude-plugin" / "plugin.json",
    ROOT / ".claude-plugin" / "marketplace.json",
    ROOT / ".cursor-plugin" / "plugin.json",
    ROOT / ".cursor-plugin" / "marketplace.json",
    ROOT / ".codex-plugin" / "plugin.json",
    ROOT / ".factory-plugin" / "plugin.json",
    ROOT / ".factory-plugin" / "marketplace.json",
]

EXPECTED_TOOLS = {
    "calc": {
        "calculate_vedic_chart",
        "check_birth_time_window",
        "compare_sidereal_tropical",
        "get_day_timings",
        "check_time_against_day_windows",
        "find_muhurta_windows",
    },
    "account": {
        "list_janampatris",
        "add_janampatri",
        "get_chart",
        "get_chart_story",
        "list_astrologers",
        "start_astrologer_chat",
        "list_conversations",
        "get_conversation",
        "chat_with_astrologer",
    },
}


def fail(errors, msg):
    errors.append(msg)
    print(f"[FAIL] {msg}")


def ok(msg):
    print(f"[PASS] {msg}")


def rpc(url, method, params=None):
    data = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params or {}}).encode()
    req = urllib.request.Request(
        url,
        data=data,
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            "User-Agent": "drastro-plugin-validator/1.2",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            return resp.status, dict(resp.headers.items()), json.loads(resp.read())
    except urllib.error.HTTPError as err:
        return err.code, dict(err.headers.items()), None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="Also probe live api.drastro.ai MCP endpoints")
    args = parser.parse_args()
    errors = []

    versions = set()
    for path in MANIFEST_PATHS:
        if not path.exists():
            fail(errors, f"Missing manifest: {path.relative_to(ROOT)}")
            continue
        raw = path.read_text(encoding="utf-8")
        if "\u2014" in raw:
            fail(errors, f"Em dash found in {path.relative_to(ROOT)}")
        doc = json.loads(raw)
        if "version" in doc:
            versions.add(doc["version"])
        for plugin in doc.get("plugins", []):
            if "version" in plugin:
                versions.add(plugin["version"])
    if len(versions) != 1:
        fail(errors, f"Manifest version mismatch: {sorted(versions)}")
    else:
        ok(f"All {len(MANIFEST_PATHS)} plugin manifests locked at version {next(iter(versions))}")

    for mcp_file in [ROOT / ".mcp.json", ROOT / "mcp.json", ROOT / ".vscode" / "mcp.json"]:
        if not mcp_file.exists():
            fail(errors, f"Missing MCP config: {mcp_file.relative_to(ROOT)}")
        else:
            json.loads(mcp_file.read_text(encoding="utf-8"))
    ok("MCP host config files (.mcp.json, mcp.json, .vscode/mcp.json) valid JSON")

    skill_files = sorted((ROOT / "skills").glob("*/SKILL.md"))
    if len(skill_files) < 5:
        fail(errors, f"Expected at least 5 skills, found {len(skill_files)}")

    for skill in skill_files:
        text = skill.read_text(encoding="utf-8")
        rel = skill.relative_to(ROOT)
        if "\u2014" in text:
            fail(errors, f"Em dash found in {rel}")
        declared = re.findall(r"^Tools \((calc|account)\):\s*(.+)$", text, re.M)
        if not declared:
            fail(errors, f"{rel} is missing a 'Tools (calc|account): ...' parity line")
            continue
        for domain, line in declared:
            names = re.findall(r"`([a-z0-9_]+)`", line)
            unknown = [n for n in names if n not in EXPECTED_TOOLS[domain]]
            if not names or unknown:
                fail(errors, f"{rel} declares invalid {domain} tools: {unknown or 'none'}")
    ok(f"All {len(skill_files)} skills pass em-dash and Tools (<domain>) catalog parity checks")

    if args.live:
        st_c, _, res_c = rpc("https://api.drastro.ai/mcp/calc", "tools/list")
        if st_c != 200 or not res_c:
            fail(errors, f"Live /mcp/calc tools/list failed: HTTP {st_c}")
        else:
            live_calc = {t["name"] for t in res_c["result"]["tools"]}
            if live_calc != EXPECTED_TOOLS["calc"]:
                fail(errors, f"Live /mcp/calc tools drift: {sorted(live_calc)}")
            else:
                ok(f"Live /mcp/calc tools/list matches all {len(live_calc)} expected tools")

        st_r, _, res_r = rpc("https://api.drastro.ai/mcp/calc", "resources/list")
        if st_r == 200 and res_r:
            for item in res_r["result"].get("resources", []):
                st_w, _, res_w = rpc("https://api.drastro.ai/mcp/calc", "resources/read", {"uri": item["uri"]})
                html = (res_w or {}).get("result", {}).get("contents", [{}])[0].get("text", "")
                if st_w != 200 or "innerHTML" in html:
                    fail(errors, f"Widget {item['uri']} failed hygiene check (HTTP {st_w})")
            ok(f"Live /mcp/calc widgets verified (0 innerHTML)")

        st_req, hdr_req, _ = rpc(
            "https://api.drastro.ai/mcp?auth=required",
            "initialize",
            {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "validator", "version": "1.2"}},
        )
        www_auth = next((v for k, v in hdr_req.items() if k.lower() == "www-authenticate"), "")
        if st_req != 401 or "resource_metadata=" not in www_auth:
            fail(errors, f"Live /mcp?auth=required failed: HTTP {st_req}")
        else:
            ok("Live /mcp?auth=required returns HTTP 401 with WWW-Authenticate resource_metadata")

        st_a, _, res_a = rpc("https://api.drastro.ai/mcp", "tools/list")
        if st_a != 200 or not res_a:
            fail(errors, f"Live /mcp anonymous tools/list failed: HTTP {st_a}")
        else:
            live_acct = {t["name"] for t in res_a["result"]["tools"]}
            if live_acct != EXPECTED_TOOLS["account"]:
                fail(errors, f"Live /mcp tools drift: {sorted(live_acct)}")
            else:
                ok(f"Live /mcp anonymous tools/list matches all {len(live_acct)} expected tools")

    if errors:
        print(f"\nFailed with {len(errors)} error(s).")
        sys.exit(1)
    print("\nAll validation checks passed.")


if __name__ == "__main__":
    main()
