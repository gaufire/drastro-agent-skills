---
name: drastro-birth-chart
description: Access a connected user's DrAstro account over OAuth to list saved janampatris, save a new chart, read personalized chart stories, or chat with DrAstro AI astrologer personas. Not for anonymous one-off calculations (use vedic-birth-chart-calculation, uncertain-birth-time-check, or day-timings-panchang-muhurta instead).
compatibility: Requires a remote Streamable HTTP MCP client connected to https://api.drastro.ai/mcp with DrAstro OAuth 2.1 consent.
license: MIT
---

# DrAstro account workflows

For anonymous, no-sign-in birth chart or Panchang calculations, use `vedic-birth-chart-calculation`, `uncertain-birth-time-check`, `vedic-vs-western-sign`, or `day-timings-panchang-muhurta` on `/mcp/calc` instead.

See the [connection guide](https://drastro.ai/developers/mcp) and [current tool scopes and examples](https://drastro.ai/mcp.md). On an authorized account, call read-only lookup tools (`list_janampatris`, `get_chart`, `list_astrologers`, `list_conversations`, `get_conversation`) directly on the first turn without asking for extra confirmation. Require explicit user confirmation before saving a new chart or sending chat messages.

Tools (account): `list_janampatris`, `add_janampatri`, `get_chart`, `get_chart_story`, `list_astrologers`, `start_astrologer_chat`, `list_conversations`, `get_conversation`, `chat_with_astrologer`

- **Look up a saved chart.** Use `list_janampatris`, then `get_chart` with the chosen `chartId`. Ask the user to choose when several results fit. If the list is empty, explain how to create a chart and wait for a request to save one.
- **Create a chart.** Get explicit consent to save birth details. Resolve ambiguous birthplaces and verify date, local time, coordinates and IANA timezone. If the user confirms the time is unknown, disclose the noon placeholder and its limitations before using `timeConfidence: "unknown"`. Avoid changing the primary chart unless explicitly requested.
- **Read a story.** Use `get_chart_story` for the chosen chart. A missing reading may be generated and cached. Use returned placements and interpretations as source data.
- **Chat.** Resolve the chart and persona before starting a conversation. Resume an existing conversation when the user asks to continue it. Starting a conversation saves it, and sending messages uses the account's existing allowance (5 free chats per chart) or flat Chart Pass (₹499 for 90 days). Identify the response as AI-generated.
- **Recover.** If authorization fails, direct the user to `https://drastro.ai/developers/mcp`. Connections renew automatically while in use (30 idle days, up to 1 year). For an uncertain write, check saved charts or messages before trying again and reuse the same request UUID only for the exact operation within 24 hours.

For public horoscope or Panchang information, start with the [public content index](https://drastro.ai/llms.txt). Keep birth details, account tokens and conversation text out of project files. Astrology is for reflection, not medical, legal or financial advice.
