# Installing the DrAstro Vedic Astrology Calculator Plugin

This plugin declares one read-only remote MCP server: **`drastro-calc`** (`https://api.drastro.ai/mcp/calc`, 6 tools + 2 interactive `ui://` chart widgets, no sign-in required).

## Claude Code

```text
/plugin marketplace add gaufire/drastro-agent-skills
/plugin install drastro@drastro
```

## Cursor / Factory / Codex / VS Code

Install `gaufire/drastro-agent-skills` from the plugin repository. Its declared MCP configuration lives in `.mcp.json`, `mcp.json`, and `.vscode/mcp.json`, pointing exclusively to `https://api.drastro.ai/mcp/calc`.

## First prompts to verify

- **Birth chart:** `"I was born on 3 February 1990 at 4:00 am in New Delhi. What is my Vedic rising sign, Moon sign, nakshatra, and current Vimshottari dasha?"`
- **Uncertain birth time:** `"My mother says I was born around 4 am on 17 August 1994 in Mumbai, between 3 and 5 am. Does the exact time change my rising sign?"`
- **Vedic vs Western:** `"Western astrology says I am a Leo. Born 17 August 1994, 4 am, Mumbai. What am I in Vedic astrology and why?"`
- **Local day timings:** `"Does 12:30 to 12:50 overlap Rahu Kaal in Mumbai on 16 December 2026?"`
