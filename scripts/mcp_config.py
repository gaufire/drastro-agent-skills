#!/usr/bin/env python3
"""Print copy-paste DrAstro MCP config snippets for any supported AI host."""
import argparse
import json

ENDPOINTS = {
    "calc": {
        "name": "drastro-calc",
        "url": "https://api.drastro.ai/mcp/calc",
        "cursor_url": "https://api.drastro.ai/mcp/calc",
    },
    "account": {
        "name": "drastro",
        "url": "https://api.drastro.ai/mcp",
        "cursor_url": "https://api.drastro.ai/mcp?auth=required",
    },
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--host",
        choices=["cursor", "claude-code", "codex", "vscode", "factory", "claude-ai"],
        default="cursor",
    )
    parser.add_argument("--server", choices=["calc", "account"], default="calc")
    args = parser.parse_args()
    cfg = ENDPOINTS[args.server]

    if args.host == "claude-code":
        print(f"claude mcp add --transport http {cfg['name']} {cfg['url']}")
    elif args.host == "codex":
        print(f"codex mcp add {cfg['name']} --url {cfg['url']}")
    elif args.host == "vscode":
        print(json.dumps({"servers": {cfg["name"]: {"type": "http", "url": cfg["url"]}}}, indent=2))
    elif args.host in ("cursor", "factory"):
        print(json.dumps({"mcpServers": {cfg["name"]: {"url": cfg["cursor_url"]}}}, indent=2))
    elif args.host == "claude-ai":
        print(f"Settings -> Connectors -> Add custom connector -> {cfg['url']}")


if __name__ == "__main__":
    main()
