---
name: drastro-birth-chart
description: Use the connected DrAstro MCP server to find or create a Vedic birth chart (janam kundali or janampatri), retrieve its story, or continue a user-requested text chat with a DrAstro AI astrologer. Use for an authorized DrAstro account workflow.
compatibility: Requires a remote Streamable HTTP MCP client, DrAstro OAuth consent and a callback enabled by DrAstro.
---

# DrAstro birth chart workflows

See the [connection guide](https://drastro.ai/developers/mcp) and [current tool scopes and examples](https://drastro.ai/mcp.md). Inspect the connected server's tool schemas before calling tools. Confirm with the user which account or chart to use if the result is ambiguous.

- **Look up a saved chart.** Use `list_janampatris`, then `get_chart` with the chosen `chartId`. Ask the user to choose when several results fit. If the list is empty, explain how to create a chart and wait for a request to save one.
- **Create a chart.** Get explicit consent to save birth details. Resolve ambiguous birthplaces and verify date, local time, coordinates and IANA timezone. If the user confirms the time is unknown, disclose the noon placeholder and its limitations before using `timeConfidence: "unknown"`. Avoid changing the primary chart unless explicitly requested.
- **Read a story.** Use `get_chart_story` for the chosen chart. A missing reading may be generated and cached. Use returned placements and interpretations as source data.
- **Chat.** Resolve the chart and persona before starting a conversation. Resume an existing conversation when the user asks to continue it. Starting a conversation saves it, and sending messages uses the account's existing allowance or Chart Pass. Identify the response as AI-generated.
- **Recover.** If authorization fails, direct the user to the supported OAuth connection flow. For an uncertain write, check saved charts or messages before trying again. Reuse the same request UUID only for the exact operation within the documented retry window.

For public horoscope or Panchang information, start with the [public content index](https://drastro.ai/llms.txt). Keep birth details, account tokens and conversation text out of project files. User intent and the host's authorization rules govern tool use.
