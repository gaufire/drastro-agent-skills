# OpenAI / ChatGPT & Codex Submission Notes

- **Important:** Do **not** create a duplicate listing. An account connector submission (`https://api.drastro.ai/mcp`) is already filed under the owner's OpenAI account.
- **Owner step:** Check the existing OpenAI portal decision first. Once approved or open for revision, add the no-sign-in calculator endpoint (`https://api.drastro.ai/mcp/calc`, 6 tools + 2 `ui://` MCP App widgets) or register it per OpenAI's connector guidelines.
- **Codex CLI install (works immediately today):**
  ```bash
  codex mcp add drastro-calc --url https://api.drastro.ai/mcp/calc
  codex mcp add drastro --url https://api.drastro.ai/mcp
  ```
  Loopback callbacks (`http://127.0.0.1:<port>/...` and `http://localhost:<port>/...`) are enabled in OAuth 2.1 `v1.2.0`.
