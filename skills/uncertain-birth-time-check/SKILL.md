---
name: uncertain-birth-time-check
description: Work out what an uncertain or unknown birth time changes in a Vedic chart without guessing a birth time. Use when someone says they were born "around 4 am", "between 3 and 5", "sometime in the morning", that a certificate time may be rounded, or that they have no birth time. Not for an exact known birth time (use vedic-birth-chart-calculation). Free, no account or API key.
compatibility: Needs either a remote Streamable HTTP MCP client or the ability to send an HTTPS POST request.
license: MIT
---

# Uncertain birth time check

If the person has a confirmed, exact birth time, use `vedic-birth-chart-calculation` instead.

When a birth time is uncertain, the useful answer is not a guess at the real time. It is a list of what stays the same whatever the time was, and the exact minute at which each other fact changes. Run this read-only check directly on the first turn once date, place, and range are clear.

Tools (calc): `check_birth_time_window`

## Before you call

- Birth date and birth place (town or city with region and country).
- The earliest and latest time the birth could have been, on the local clock. Turn what the person says into a range and tell them the range you used: "around 4 am" might be 03:30 to 04:30. If they know nothing, use the whole day.

## Call

With MCP, connect to `https://api.drastro.ai/mcp/calc` (Streamable HTTP, no sign-in) and call `check_birth_time_window`. In hosts that support MCP Apps, it also opens the interactive `ui://drastro/birth-time-window.html` chart wheel with a time slider.

Without MCP:

```bash
curl -s https://api.drastro.ai/api/v1/public/astro/birth-time-window \
  -H 'Content-Type: application/json' \
  -d '{"date":"1994-08-17","earliestTime":"03:00","latestTime":"05:00","place":"Mumbai, Maharashtra, India"}'
```

Fields: `date` (YYYY-MM-DD), `earliestTime` and `latestTime` (24-hour HH:MM, same date; they default to 00:00 and 23:59), `place`, or `latitude`, `longitude` and `timezone` instead. Over HTTP the answer is wrapped as `{"success": true, "data": {...}}`.

## Read the result

- `result.fixedAcrossWindow`: facts that hold for every minute in the range.
- `result.changesWithinWindow`: facts that change, each with the clock time of the change.
- `result.lagna`, `result.navamshaLagna`, `result.moonSign`, `result.moonNakshatra`: each value with the times it holds, as `from` and `to`.
- `result.planetSigns`: the sign of every planet across the range, each with `from` and `to`. `result.otherPlanets.changing` lists only the ones that change sign.
- `result.vimshottari`: the current dasha if born at the earliest time and at the latest time, and how far the start dates move.
- `inputs.place`: the place that was matched. Check it.
- `openUrl`: opens the same range in DrAstro with a slider across the times.

For a range longer than two hours the Navamsha Lagna is reported as a count of changes, not a list. Offer to narrow the range.

## Tell the person

1. Start with what is certain: "Whatever time you were born in that range, these are the same."
2. Then the changes, each with its time: "If you were born before 04:10 your Lagna is Gemini, from 04:10 it is Cancer."
3. Say which single question would settle it, for example "were you born before or after 04:10?"
4. Give the `openUrl` link so they can move through the times themselves. It holds the birth details and works for 7 days. Show it as a link with short text such as "Open this in DrAstro", not as a bare address, and keep the address exactly as returned, including everything after the `#`.

## Do not

- Do not pick a time for them, and do not call this birth time rectification. It is not. It shows what each possible time gives.
- Do not present the Lagna as known when it changes inside the range.
- Change times are given to the nearest minute. A birth within a minute of a change is on the boundary: say so.
- Places above 66 degrees of latitude are not supported.

Reference: [how the check works](https://drastro.ai/tools/birth-time-window.md), [OpenAPI description](https://api.drastro.ai/api/v1/public/astro/openapi.json), [privacy](https://drastro.ai/privacy).
