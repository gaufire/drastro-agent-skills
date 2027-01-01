# Installing DrAstro MCP

Choose the **Free Calculator** (`https://api.drastro.ai/mcp/calc`, 6 read-only tools, no sign-in) by default. Add the **Account Connector** (`https://api.drastro.ai/mcp`, 9 OAuth tools) only when you need saved janampatris, personal chart stories, or AI astrologer chat.

## Claude Code

Install the full plugin (calculator MCP + 5 skills):

```text
/plugin marketplace add gaufire/drastro-agent-skills
/plugin install drastro@drastro
```

Or add either remote server directly:

```bash
# Free calculator (no sign-in)
claude mcp add --transport http drastro-calc https://api.drastro.ai/mcp/calc

# Account connector (OAuth 2.1 + PKCE with localhost callback)
claude mcp add --transport http drastro https://api.drastro.ai/mcp
```

## Cursor

Add to `.cursor/mcp.json` (project) or `~/.cursor/mcp.json` (global):

```json
{
  "mcpServers": {
    "drastro-calc": {
      "url": "https://api.drastro.ai/mcp/calc"
    }
  }
}
```

For the **Account Connector** in Cursor or Factory, append `?auth=required` so the editor triggers browser OAuth sign-in immediately on `initialize`:

```json
{
  "mcpServers": {
    "drastro": {
      "url": "https://api.drastro.ai/mcp?auth=required"
    }
  }
}
```

## Codex

```bash
codex mcp add drastro-calc --url https://api.drastro.ai/mcp/calc
# Optional account connector:
codex mcp add drastro --url https://api.drastro.ai/mcp
```

## VS Code / GitHub Copilot

Add to `.vscode/mcp.json`:

```json
{
  "servers": {
    "drastro-calc": {
      "type": "http",
      "url": "https://api.drastro.ai/mcp/calc"
    }
  }
}
```

## Claude.ai & ChatGPT

1. Open **Settings -> Connectors** (or Custom Connectors).
2. Add remote MCP server URL `https://api.drastro.ai/mcp/calc` (no sign-in required) or `https://api.drastro.ai/mcp` (browser OAuth sign-in; renews automatically while in use, expires after 30 idle days or 1 year).

## Config generator & live verification

```bash
python3 scripts/mcp_config.py --host cursor --server calc
python3 scripts/mcp_config.py --host cursor --server account
python3 scripts/validate.py --live
```

## First prompts to verify

- **Calculator (`/mcp/calc`):** `"I was born on 3 February 1990 at 4:00 am in New Delhi. What is my Vedic rising sign, Moon sign, nakshatra, and current Vimshottari dasha?"`
- **Uncertain birth time (`/mcp/calc`):** `"My mother says I was born around 4 am on 17 August 1994 in Mumbai, between 3 and 5 am. Does the exact time change my rising sign?"`
- **Local day timings (`/mcp/calc`):** `"Does 12:30 to 12:50 overlap Rahu Kaal in Mumbai on 16 December 2026?"`
- **Account (`/mcp`):** `"List my saved janampatris, then show the birth chart for the first one."`
