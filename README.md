# DrAstro Vedic Astrology Calculator (`v1.2.1`)

Deterministic Swiss Ephemeris Vedic astrology calculations and local day timings your AI assistant can call directly on the first turn, with the working shown. Free, read-only, no sign-in, and nothing is saved.

## Declared MCP server

This plugin bundles a single remote MCP server declared in `.mcp.json` / `mcp.json`:

| Server | URL | Auth | Tools |
| --- | --- | --- | --- |
| **drastro-calc** | `https://api.drastro.ai/mcp/calc` | None (read-only, nothing saved) | **6 tools** + 2 interactive `ui://` chart widgets |

## Install

**Claude Code**

```text
/plugin marketplace add gaufire/drastro-agent-skills
/plugin install drastro@drastro
```

See [INSTALL.md](INSTALL.md) for Cursor, Codex, VS Code, Factory, and Claude.ai setup for this plugin.

## Skills included

| Skill | Use it when someone asks |
| --- | --- |
| [`vedic-birth-chart-calculation`](skills/vedic-birth-chart-calculation/SKILL.md) | "What is my Lagna?", "Which nakshatra was I born in?", "Which Vimshottari dasha am I running?" |
| [`uncertain-birth-time-check`](skills/uncertain-birth-time-check/SKILL.md) | "I was born around 4 am, does the exact time matter?", "I do not know my birth time" |
| [`vedic-vs-western-sign`](skills/vedic-vs-western-sign/SKILL.md) | "Why is my Vedic sign different from my Western sign?" |
| [`day-timings-panchang-muhurta`](skills/day-timings-panchang-muhurta/SKILL.md) | "Does 12:30 to 12:50 overlap Rahu Kaal in Mumbai?", "What is today's Panchang and Choghadiya?" |
| [`drastro-birth-chart`](skills/drastro-birth-chart/SKILL.md) | End-to-end birth-chart workflow with method disclosure, limits, and `openUrl` link |

## Free calculator tools (`drastro-calc`)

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

## Privacy & Responsible Limits

- **No storage on `drastro-calc`:** no chart is saved and birth dates/times are not stored. Place names use OpenStreetMap with 30-day coordinate caching unlinked to any person (send `latitude`, `longitude`, and `timezone` to skip lookup).
- **Responsible limits:** calculated values only, kept separate from interpretation. Astrology is for reflection, not medical, legal, or financial advice, and not guaranteed predictions.

## Links

- Public docs: https://drastro.ai/developers/mcp
- Calculation methodology: https://drastro.ai/methodology
- Privacy policy: https://drastro.ai/privacy
- Terms of service: https://drastro.ai/terms
- Try the birth time check in a browser: https://drastro.ai/tools/birth-time-window

MIT licensed. The DrAstro name and logo belong to DrAstro.
