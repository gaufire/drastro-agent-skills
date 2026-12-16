# DrAstro skills for AI assistants

Vedic astrology calculations your assistant can run, with the working shown.

Each skill tells an assistant when to calculate, how to call the free DrAstro calculator, and how to explain the result without guessing. The calculator needs no account and no API key.

| Skill | Use it when someone asks |
| --- | --- |
| [`vedic-birth-chart-calculation`](skills/vedic-birth-chart-calculation/SKILL.md) | "What is my Lagna?", "Which nakshatra was I born in?", "Which dasha am I running?" |
| [`uncertain-birth-time-check`](skills/uncertain-birth-time-check/SKILL.md) | "I was born around 4 am, does the exact time matter?", "I do not know my birth time" |
| [`vedic-vs-western-sign`](skills/vedic-vs-western-sign/SKILL.md) | "Why is my Vedic sign different from my Western sign?" |
| [`day-timings-panchang-muhurta`](skills/day-timings-panchang-muhurta/SKILL.md) | "Does 12:30 to 12:50 overlap Rahu Kaal in Mumbai?", "What is today's Panchang and Choghadiya?" |
| [`drastro-birth-chart`](skills/drastro-birth-chart/SKILL.md) | Saved charts, chart stories and chat in a DrAstro account. Needs the [account connector](https://drastro.ai/developers/mcp). |

## What the calculator returns

Every answer has the same five parts:

- `result`: the calculated values, with a one-paragraph plain summary
- `method`: Swiss Ephemeris, sidereal zodiac, Lahiri ayanamsa, whole-sign houses, and the calculation version
- `inputs`: the date, time and place as understood, including the matched place, coordinates and timezone
- `limits`: what the answer does not cover and how precise it is
- `openUrl`: a link that opens the same result in DrAstro, where the person can save it if they choose

The birth time check never picks a birth time. It shows what stays the same across the possible times and the clock time at which each of the others changes.

## Install

**Claude Code**

```
/plugin marketplace add gaufire/drastro-agent-skills
/plugin install drastro@drastro
```

**Cursor**

Add this repository as a plugin, or add the server by hand in `.cursor/mcp.json`:

```json
{ "mcpServers": { "drastro-calc": { "url": "https://api.drastro.ai/mcp/calc" } } }
```

**Any MCP client**

Remote server, Streamable HTTP, no authentication:

```
https://api.drastro.ai/mcp/calc
```

Tools: `calculate_vedic_chart`, `check_birth_time_window`, `compare_sidereal_tropical`. All three are read-only. In assistants that show MCP Apps, the birth time check also opens a chart wheel with a time slider.

**No MCP client**

The same calculations over plain HTTP, described in [OpenAPI](https://api.drastro.ai/api/v1/public/astro/openapi.json):

```bash
curl -s https://api.drastro.ai/api/v1/public/astro/birth-time-window \
  -H 'Content-Type: application/json' \
  -d '{"date":"1994-08-17","earliestTime":"03:00","latestTime":"05:00","place":"Mumbai, Maharashtra, India"}'
```

**Skills only**

Copy any folder under `skills/` into your assistant's skills directory. The same files are served at `https://drastro.ai/skills/<name>/SKILL.md`, with an index and SHA-256 digests at `https://drastro.ai/.well-known/agent-skills/index.json`.

## What is stored

No chart is saved and the birth date and time are not stored. If a place name is sent, it is looked up through OpenStreetMap and the matching coordinates are kept for 30 days with no link to the person. Send `latitude`, `longitude` and `timezone` to skip the lookup. Details: [privacy policy](https://drastro.ai/privacy).

## Limits

- Calculated values only. Reading meaning into them is a separate step, and the skills ask the assistant to keep the two apart.
- Astrology is for reflection. It is not medical, legal or financial advice.
- Fair-use limits apply per address and per day. A `RATE_LIMITED` answer says how long to wait.
- Day timings (Panchang, Rahu Kaal, Muhurta) are not part of the calculator yet.

## Links

- Guide: https://drastro.ai/developers/mcp
- Reference for assistants: https://drastro.ai/mcp.md
- Method: https://drastro.ai/methodology
- Try the birth time check in a browser: https://drastro.ai/tools/birth-time-window

MIT licensed. The DrAstro name and logo belong to DrAstro.
