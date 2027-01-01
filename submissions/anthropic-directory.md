# Claude Directory Submission Packet (`claude.ai/directory/manage`)

- **Owner action:** Sign in under the long-term owning paid Claude plan (`Pro` / `Max` / `Team` / `Enterprise`) and submit. Never let an agent tick final attestations or click submit on your behalf.
- **Type:** Plugin bundle (`gaufire/drastro-agent-skills`, MIT) + Remote MCP Server (`https://api.drastro.ai/mcp/calc`)
- **Name:** `DrAstro Vedic Astrology Calculator`
- **Category:** `Lifestyle`
- **Authentication:** `None` (free, read-only, nothing saved; reviewer account not required)
- **Website:** `https://drastro.ai/developers/mcp`
- **Privacy Policy:** `https://drastro.ai/privacy`
- **Terms of Service:** `https://drastro.ai/terms`
- **Logo URL (hosted square PNG):** `https://drastro.ai/brand/logo-mark-180.png` (or `https://drastro.ai/pwa-512x512.png`)

## Short description
Calculate a Vedic birth chart, check what an uncertain birth time changes, compare Vedic and Western signs, and read local Panchang, Rahu Kaal and Muhurta windows. Free, no sign-in, Swiss Ephemeris.

## Full description
DrAstro gives Claude deterministic Swiss Ephemeris calculations for Vedic astrology (sidereal zodiac, Lahiri ayanamsa, whole-sign houses) and local Indian day timings. Six read-only tools work immediately on the first turn with no account and no API key: `calculate_vedic_chart` (opens an interactive whole-sign chart and Vimshottari Dasha card), `check_birth_time_window` (opens a chart wheel with a minute-by-minute slider for uncertain birth times), `compare_sidereal_tropical`, `get_day_timings`, `check_time_against_day_windows`, and `find_muhurta_windows`. Every response shows the calculation method, matched coordinates/timezone, limits, and a 7-day link to inspect or save in DrAstro. Nothing is saved unless the user chooses to open the link.

## Verification prompts (5)
1. `I was born on 3 February 1990 at 4:00 am in New Delhi. What is my Vedic rising sign, Moon sign, nakshatra, and current Vimshottari dasha?` (calls `calculate_vedic_chart`, opens `ui://drastro/vedic-chart.html`)
2. `My mother says I was born around 4 am on 17 August 1994 in Mumbai, between 3 and 5 am. Does the exact time change my rising sign?` (calls `check_birth_time_window`, opens `ui://drastro/birth-time-window.html`)
3. `Western astrology says I am a Leo. Born 17 August 1994, 4 am, Mumbai. What am I in Vedic astrology and why?` (calls `compare_sidereal_tropical`)
4. `Does 12:30 to 12:50 overlap Rahu Kaal in Mumbai on 16 December 2026?` (calls `check_time_against_day_windows`)
5. `Find conflict-free travel Muhurta windows in New Delhi on 17 December 2026.` (calls `find_muhurta_windows`)

## Screenshots to attach
1. Interactive `ui://drastro/vedic-chart.html` card inside Claude after Prompt 1.
2. Interactive `ui://drastro/birth-time-window.html` chart wheel with slider inside Claude after Prompt 2.
