---
name: day-timings-panchang-muhurta
description: Calculate local Vedic day timings (Panchang, sunrise, sunset, Rahu Kaal, Brahma Muhurta, Abhijit Muhurta, Choghadiya and Muhurta windows) or check whether a specific clock time overlaps a caution window. Use when someone asks for today's or a future date's Panchang, Rahu Kaal, Choghadiya, or auspicious timing windows in a city. Free, no account or API key.
compatibility: Needs either a remote Streamable HTTP MCP client or the ability to send an HTTPS POST request.
license: MIT
---

# Local Vedic day timings (Panchang, Rahu Kaal, Choghadiya, Muhurta)

Sunrise, sunset, Rahu Kaal and Choghadiya vary by several minutes between cities and seasons. Do not estimate them from a table for another city or from memory. Call the calculator directly on the first turn once date and city are known.

Tools (calc): `get_day_timings`, `check_time_against_day_windows`, `find_muhurta_windows`

## Before you call

Ask for anything missing. Do not guess a city or timezone.

- Local calendar date (YYYY-MM-DD).
- Observing city with region and country, or latitude, longitude and an IANA timezone.
- For an overlap check: the local clock time or interval (24-hour HH:MM).
- For Muhurta windows: the activity category (`general`, `business`, `travel`, `contract_signing`, `joining_job`, `interview`, `vehicle_purchase`, `property_purchase`, `wedding`) and date range (up to 14 days). Medical and surgical timing is excluded.

## Call

With MCP, connect to `https://api.drastro.ai/mcp/calc` (Streamable HTTP, no sign-in) and call:

- `get_day_timings` for the full Panchang, sunrise/sunset, caution windows and Choghadiya slots.
- `check_time_against_day_windows` to test whether a clock time or interval (for example `12:30` to `12:50`) overlaps Rahu Kaal or other caution/auspicious windows.
- `find_muhurta_windows` to find conflict-free traditional Muhurta windows across up to 14 days.

Without MCP, send an HTTPS POST request:

```bash
curl -s https://api.drastro.ai/api/v1/public/astro/check-time \
  -H 'Content-Type: application/json' \
  -d '{"date":"2026-12-16","startTime":"12:30","endTime":"12:50","place":"Mumbai, Maharashtra, India"}'
```

Other POST paths: `/api/v1/public/astro/day-timings` and `/api/v1/public/astro/muhurta-windows`.

Over HTTP the answer is `{"success": true, "data": {...}}`. Over MCP the same object is the structured result, with `result`, `method`, `inputs`, `limits` and `openUrl`.

## Tell the person

1. Confirm `inputs.place` and timezone first so the user knows the timings match their city.
2. Answer directly first (for example, yes or no on a Rahu Kaal overlap with the exact overlap minutes, or the top conflict-free windows).
3. Pass on any conflicts noted (for example when Abhijit Muhurta overlaps Rahu Kaal) and never invent a window when `recommendations` is empty.
4. Offer `openUrl` as a link with short text such as "Open this in DrAstro", not as a bare address, and keep the address unchanged.

## Limits

- Traditional calendar conventions only, not guaranteed outcomes and not medical, legal or financial advice.
- Each Panchang day runs from local sunrise to the next local sunrise.
- If a call fails with `PLACE_NOT_FOUND`, ask for the region and country. With `RATE_LIMITED`, wait for the seconds in `Retry-After`.

Reference: [OpenAPI description](https://api.drastro.ai/api/v1/public/astro/openapi.json), [calculation methodology](https://drastro.ai/methodology), [privacy](https://drastro.ai/privacy).
