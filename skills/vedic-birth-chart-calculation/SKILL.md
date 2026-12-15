---
name: vedic-birth-chart-calculation
description: Calculate a Vedic (sidereal) birth chart from a birth date, time and place. Use when someone asks for their kundali, janam kundali, janampatri, Lagna or rising sign, Moon sign (rashi), nakshatra, planet positions by sign and house, Navamsha signs or current Vimshottari dasha. Returns calculated values from Swiss Ephemeris through DrAstro's free endpoint. No account or API key.
compatibility: Needs either a remote Streamable HTTP MCP client or the ability to send an HTTPS POST request.
license: MIT
---

# Vedic birth chart calculation

Chart positions must be calculated, not recalled. A language model that estimates a Lagna or a nakshatra from memory is often wrong, because the Lagna changes sign about every two hours and depends on the exact place. Use the calculation below and report what it returns.

## Before you call

Ask for anything missing. Do not guess.

- Birth date, as the person knows it.
- Birth time on the local clock. If they do not know it, leave it out. If they are unsure by more than a few minutes, use the `uncertain-birth-time-check` skill instead.
- Birth place: town or city with region and country.

## Call

With MCP, connect to `https://api.drastro.ai/mcp/calc` (Streamable HTTP, no sign-in) and call `calculate_vedic_chart`.

Without MCP, send a POST request:

```bash
curl -s https://api.drastro.ai/api/v1/public/astro/chart \
  -H 'Content-Type: application/json' \
  -d '{"date":"1994-08-17","time":"03:40","place":"Mumbai, Maharashtra, India"}'
```

Fields: `date` (YYYY-MM-DD), `time` (24-hour HH:MM, optional), `place`, or `latitude`, `longitude` and `timezone` (IANA name) instead of `place`. Optional: `timeConfidence` (`exact` or `approximate`), `ayanamsa` (`LAHIRI` by default, `RAMAN`, `KP`).

Over HTTP the answer is `{"success": true, "data": {...}}`. Over MCP the same object is the structured result. It has five parts:

- `result`: Lagna, Moon sign, Sun sign, each planet with sign, degree, house, nakshatra and retrograde flag, the twelve whole-sign houses, Navamsha signs, and the current Vimshottari mahadasha, antardasha and pratyantardasha with dates.
- `method`: ephemeris, zodiac, ayanamsa, node type and house system used.
- `inputs`: what was calculated, including the place that was matched and its timezone.
- `limits`: what the result does not cover.
- `openUrl`: a link that opens the same chart in DrAstro.

## Tell the person

1. Check `inputs.place` first. If the matched place is not where they were born, say so and ask again.
2. Give the values they asked for, using the numbers returned. State the method in one line (sidereal zodiac, Lahiri ayanamsa, whole-sign houses) so the result can be compared with other software.
3. Pass on anything in `limits.notes` that applies, especially when no birth time was given: the Lagna, houses and Navamsha are then left out on purpose.
4. Offer the `openUrl` link as a way to see the full chart. The link holds the birth details and works for 7 days, so the person should share it only with people they would share those details with. Nothing is saved unless they choose to save it there. Show it as a link with short text such as "Open this in DrAstro", not as a bare address, and keep the address exactly as returned, including everything after the `#`.

## Limits

- These are calculated positions, not a reading. Interpretation is yours to offer or not, and it is not medical, legal or financial advice.
- If a call fails with `PLACE_NOT_FOUND`, ask for the region and country. With `RATE_LIMITED`, wait for the number of seconds in `Retry-After`.
- Do not send a name. The calculation does not use one.

Reference: [OpenAPI description](https://api.drastro.ai/api/v1/public/astro/openapi.json), [calculation methodology](https://drastro.ai/methodology), [privacy](https://drastro.ai/privacy).
