---
name: drastro-birth-chart
description: Run a complete DrAstro Vedic birth-chart workflow using the plugin's free, no-sign-in calculator (drastro-calc). Guides the assistant to collect missing birth details without guessing, pick between calculate_vedic_chart, check_birth_time_window, and compare_sidereal_tropical, disclose method and limits, and share the 7-day openUrl link.
compatibility: Uses the declared drastro-calc remote Streamable HTTP MCP server (no sign-in required).
license: MIT
---

# DrAstro birth-chart workflow

Tools (calc): `calculate_vedic_chart`, `check_birth_time_window`, `compare_sidereal_tropical`

Use this workflow whenever a user wants a structured Vedic birth-chart reading grounded in Swiss Ephemeris calculations rather than memory.

- **Collect missing details first.** Ask for birth date and birthplace (with region and country). Never invent a birth time, place, or timezone. Do not ask for or send a person's name.
- **Pick the right tool directly on the first turn once inputs are present:**
  - Known birth time: call `calculate_vedic_chart` (opens `ui://drastro/vedic-chart.html` in MCP Apps hosts).
  - Unknown or approximate birth time: call `check_birth_time_window` (opens `ui://drastro/birth-time-window.html` with a time slider). Never guess or rectify a birth time.
  - Comparing Vedic and Western signs: call `compare_sidereal_tropical`.
- **Report cleanly.** Confirm `inputs.place` and timezone first, state the method in one line (sidereal zodiac, Lahiri ayanamsa, whole-sign houses), pass on relevant `limits.notes`, and keep calculated facts strictly separate from interpretation.
- **Link back cleanly.** Offer the returned `openUrl` with short text such as "Open this in DrAstro" and keep the URL unchanged including everything after `#`. Nothing is saved unless the user chooses to open and save it on drastro.ai.
- **Responsible limits.** Astrology is for reflection, not medical, legal, or financial advice, and not guaranteed predictions.

Reference: [calculation methodology](https://drastro.ai/methodology), [privacy policy](https://drastro.ai/privacy).
