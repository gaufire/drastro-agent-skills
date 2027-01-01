# DrAstro MCP & Agent Skills (`v1.2.0`)

Deterministic Swiss Ephemeris Vedic astrology calculations and local day timings your AI assistant can call directly on the first turn, with the working shown.

## Choose an endpoint

Start with the **free, no-sign-in calculator** (`/mcp/calc`). Connect the **account server** (`/mcp`) only when you want saved birth profiles, personal chart stories, or DrAstro AI astrologer chat.

| Server | URL | Auth | Tools | Best for |
| --- | --- | --- | --- | --- |
| **Free Calculator** *(default)* | `https://api.drastro.ai/mcp/calc` | None (read-only, nothing saved) | **6 tools** + 2 interactive `ui://` chart widgets | Instant Vedic birth charts, uncertain birth time windows, sidereal vs tropical comparisons, local Panchang, Rahu Kaal, Choghadiya, and Muhurta |
| **Account Connector** | `https://api.drastro.ai/mcp` (`?auth=required` for Cursor/Factory) | OAuth 2.1 + PKCE `S256` (DCR, CIMD, loopback, editor callbacks) | **9 tools** | Saved janampatris, personalized chart stories, AI astrologer chat (5 free chats per chart, flat Chart Pass ₹499 for 90 days) |

## Quick install

See [INSTALL.md](INSTALL.md) for concise copy-paste setup across Cursor, Claude Code, Codex, Grok Build, VS Code, Factory, Claude.ai, ChatGPT, and REST, or run:

```bash
python3 scripts/mcp_config.py --host cursor --server calc
```

**Claude Code**

```text
/plugin marketplace add gaufire/drastro-agent-skills
/plugin install drastro@drastro
```

**Cursor / VS Code / Any MCP client**

```json
{ "mcpServers": { "drastro-calc": { "url": "https://api.drastro.ai/mcp/calc" } } }
```

## Skills included

| Skill | Endpoint | Use it when someone asks |
| --- | --- | --- |
| [`vedic-birth-chart-calculation`](skills/vedic-birth-chart-calculation/SKILL.md) | `/mcp/calc` | "What is my Lagna?", "Which nakshatra was I born in?", "Which Vimshottari dasha am I running?" |
| [`uncertain-birth-time-check`](skills/uncertain-birth-time-check/SKILL.md) | `/mcp/calc` | "I was born around 4 am, does the exact time matter?", "I do not know my birth time" |
| [`vedic-vs-western-sign`](skills/vedic-vs-western-sign/SKILL.md) | `/mcp/calc` | "Why is my Vedic sign different from my Western sign?" |
| [`day-timings-panchang-muhurta`](skills/day-timings-panchang-muhurta/SKILL.md) | `/mcp/calc` | "Does 12:30 to 12:50 overlap Rahu Kaal in Mumbai?", "What is today's Panchang and Choghadiya?" |
| [`drastro-birth-chart`](skills/drastro-birth-chart/SKILL.md) | `/mcp` | Saved charts, chart stories, and AI astrologer chat in a connected DrAstro account |

## Free calculator tools (`/mcp/calc`)

All six tools are read-only, require no sign-in, and return the same 5-part envelope (`result`, `method`, `inputs`, `limits`, `openUrl`):

- `calculate_vedic_chart`: Lagna, Moon sign and nakshatra, all 9 planets by sign and whole-sign house, Navamsha signs, and current Vimshottari dasha. Opens the interactive `ui://drastro/vedic-chart.html` card in MCP Apps hosts.
- `check_birth_time_window`: what stays fixed across an uncertain birth-time range and the exact clock minute each boundary flips. Opens the interactive `ui://drastro/birth-time-window.html` wheel with a time slider.
- `compare_sidereal_tropical`: each planet and the Ascendant in both sidereal (Lahiri) and tropical zodiacs with the exact ayanamsa offset.
- `get_day_timings`: local apparent sunrise, sunset, Tithi, Nakshatra, Yoga, Karana, Rahu Kaal, Brahma Muhurta, Abhijit Muhurta, and day/night Choghadiya slots.
- `check_time_against_day_windows`: tests whether a local clock minute or time interval overlaps Rahu Kaal, other cautions, Abhijit Muhurta, Brahma Muhurta, or Choghadiya slots.
- `find_muhurta_windows`: conflict-free traditional Muhurta windows across up to 14 days for non-medical activities.

## Plain HTTP / OpenAPI (no MCP client needed)

The same six calculations are mirrored over HTTPS POST and documented in [OpenAPI 3.1](https://api.drastro.ai/api/v1/public/astro/openapi.json):

```bash
curl -s https://api.drastro.ai/api/v1/public/astro/birth-time-window \
  -H 'Content-Type: application/json' \
  -d '{"date":"1994-08-17","earliestTime":"03:00","latestTime":"05:00","place":"Mumbai, Maharashtra, India"}'
```

## Validation & Privacy

Run the built-in offline or live check:

```bash
python3 scripts/validate.py
python3 scripts/validate.py --live
```

- **No storage on `/mcp/calc`:** no chart is saved and birth dates/times are not stored. Place names use OpenStreetMap with 30-day coordinate caching unlinked to any person (send `latitude`, `longitude`, and `timezone` to skip lookup).
- **Responsible limits:** calculated values only, kept separate from interpretation. Astrology is for reflection, not medical, legal, or financial advice, and not guaranteed predictions.

## Links

- Public guide: https://drastro.ai/developers/mcp
- Markdown reference: https://drastro.ai/mcp.md
- Agent auth guide: https://drastro.ai/auth.md
- Skills index: https://drastro.ai/.well-known/agent-skills/index.json
- Calculation methodology: https://drastro.ai/methodology
- Try the birth time check in a browser: https://drastro.ai/tools/birth-time-window

MIT licensed. The DrAstro name and logo belong to DrAstro.
