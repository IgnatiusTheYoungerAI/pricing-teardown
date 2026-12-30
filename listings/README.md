# Listings

Where the plugin is distributed beyond `claude plugin marketplace add`. Nothing in this folder is loaded by Claude Code; the plugin itself is `skills/`, `.claude-plugin/` and `.mcp.json`.

| Channel | What goes there | File |
|---|---|---|
| Agensi.io | A free skill listing, served through Agensi's MCP connection. Separate SKILL.md because Agensi's terms (§6.3a) ban off-platform upsells and its scripts can't read sibling files. | `agensi/` |
| Anthropic plugin directory | This repo, submitted through the developer portal. | `anthropic-directory.md` |
| claudepluginhub.com | This repo URL, submitted and claimed. | `claudepluginhub.md` |

## Keeping the Agensi copy in sync

`agensi/agent-pricing-teardown/SKILL.md` is the canonical `skills/pricing-teardown/SKILL.md` with four changes:

1. A **Network access** section at the top naming every endpoint the skill reaches and what is sent.
2. MCP connection instructions for agents that don't auto-load `.mcp.json`, plus the JSON fallback.
3. Step 7 (render) replaced by a link to the renderer in this repo. Agensi scripts can't read other package files, so `render_teardown.py` can't run there.
4. The "When the user wants a reviewed teardown" section removed. It offers an off-platform paid product, which Agensi's terms prohibit in a listing.

When the method changes in `skills/pricing-teardown/SKILL.md`, apply the same change to the Agensi copy, bump `version` in its frontmatter, rebuild the ZIP with `bash listings/agensi/build-zip.sh`, and upload the new version from the Creator Dashboard. The current version stays live during review.
