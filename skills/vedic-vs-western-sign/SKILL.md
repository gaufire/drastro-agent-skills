---
name: vedic-vs-western-sign
description: Compare someone's Vedic (sidereal, Lahiri) and Western (tropical) signs for one birth moment with exact degrees and the ayanamsa gap. Use when someone asks "why am I Leo in Western astrology but Cancer in Vedic", "is my sign wrong", "sidereal vs tropical", or wants Sun, Moon and rising signs in both zodiacs. Free, no account or API key.
compatibility: Needs either a remote Streamable HTTP MCP client or the ability to send an HTTPS POST request.
license: MIT
---

# Vedic sign versus Western sign

For a full Vedic chart with houses, Navamsha, and Vimshottari dasha, use `vedic-birth-chart-calculation`.

Both systems place the planets at the same points in the sky. They differ in where the zodiac starts. Western astrology uses the tropical zodiac, tied to the March equinox. Vedic astrology uses the sidereal zodiac, tied to the stars. The gap between the two starting points is the ayanamsa, about 24 degrees for births in recent decades. A planet in the first 24 degrees or so of a tropical sign is therefore in the previous sign in the sidereal zodiac, and a planet in the last few degrees keeps the same sign.

Whether a given person's sign moves depends on the exact degree, so calculate it directly on the first turn once birth date and place are provided.

Tools (calc): `compare_sidereal_tropical`

## Call

Ask for the birth date and place, and the birth time if known. The Sun sign usually needs only the date. The Moon can change sign during the day, and the rising sign needs the time.

With MCP, connect to `https://api.drastro.ai/mcp/calc` (Streamable HTTP, no sign-in) and call `compare_sidereal_tropical`.

Without MCP:

```bash
curl -s https://api.drastro.ai/api/v1/public/astro/sidereal-tropical \
  -H 'Content-Type: application/json' \
  -d '{"date":"1994-08-17","time":"03:40","place":"Mumbai, Maharashtra, India"}'
```

Fields: `date` (YYYY-MM-DD), `time` (24-hour HH:MM, optional), `place`, or `latitude`, `longitude` and `timezone` instead. Over HTTP the answer is wrapped as `{"success": true, "data": {...}}`.

## Read the result

- `result.ayanamsaDegrees`: the gap between the zodiacs on the birth date (Lahiri).
- `result.planets`: each planet with its sidereal sign and degree, its tropical sign and degree, and `sameSign`.
- `result.ascendant`: the same for the rising sign, or `null` when no birth time was given.
- `limits.notes`: includes a warning when a planet changes sign during the day and no time was given.

## Tell the person

1. Give both signs with their degrees: "Your rising sign is at 23.4 degrees of Gemini in the sidereal zodiac and 17.2 degrees of Cancer in the tropical zodiac."
2. Explain the difference with their own numbers: the gap on their birth date, and whether their planet falls in the part of the sign that moves.
3. Say plainly that neither sign is a mistake. They are two reference frames for one position. Which to use depends on the tradition being followed.
4. If they did not give a time, say what cannot be settled without it.
5. Offer the `openUrl` link to see the full Vedic chart. It holds the birth details and works for 7 days. Show it as a link with short text such as "Open this in DrAstro", not as a bare address, and keep the address exactly as returned, including everything after the `#`.

## Limits

- The sidereal positions use the Lahiri ayanamsa. Other ayanamsas differ by up to a few degrees and can change a sign near a boundary.
- These are calculated positions, not a reading, and not medical, legal or financial advice.

Reference: [Vedic and Western astrology compared](https://drastro.ai/guide/vedic-vs-western-astrology), [OpenAPI description](https://api.drastro.ai/api/v1/public/astro/openapi.json), [privacy](https://drastro.ai/privacy).
