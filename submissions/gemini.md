# Google Connected Apps / Gemini Submission Notes

- **Status:** Preview waitlist application filed 30 Oct 2026 (`gaufire/drastro-backend#121`).
- **Recommendation when Google replies:** Lead with `https://api.drastro.ai/mcp/calc` as the first integration (no account linking step, 6 read-only Swiss Ephemeris tools, 2 `ui://` widgets) and keep `https://api.drastro.ai/mcp` (OAuth 2.1 + PKCE `S256` + CIMD) as the optional linked-account connector.
- **Domain verification:** Publish `/.well-known/google-connected-apps` only after Google issues the real verification token; never publish a placeholder.
