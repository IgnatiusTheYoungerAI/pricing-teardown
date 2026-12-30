# Anthropic plugin directory submission

Portal: https://claude.ai/directory/manage → **Submit new** → **Plugin bundle**. Direct PRs to `anthropics/claude-plugins-official` are closed automatically; the portal is the only route.

## Before you open the portal

- [ ] GitHub account connected to claude.ai (the portal checks it can see the repo).
- [ ] Repo is public: https://github.com/IgnatiusTheYoungerAI/pricing-teardown (it is).
- [ ] `claude plugin validate .` passes from the repo root (run it after pulling the `listings/` commit; result is recorded below).
- [ ] `version` in `.claude-plugin/plugin.json` is `0.1.1` and `keywords` are set (done in the same commit).

## Portal steps and the answers

**1. Source**
- Repository: `IgnatiusTheYoungerAI/pricing-teardown`
- Plugin path: leave blank (`.claude-plugin/plugin.json` is at the root)
- Branch to track: `main`

**2. Validate**
- Fix anything blocking, push, validate again.

**3. Listing details** (pulled from `plugin.json` and `README.md`)
- Name: `pricing-teardown`
- Description: "Read an AI product's live pricing page, benchmark it against the Agent Pricing Index, and write a labelled pricing-teardown memo."

**4. Data handling** (answer exactly this)
- Collects personal data: **No.** The skill reads public pricing pages and a public dataset.
- Sends data to services: **Yes**, three, all declared in `.mcp.json` and the README:
  - `api.ignatiustheyoungerai.com` (the `agent-pricing-index` MCP server): receives the product or category name being looked up. One tool, `pricing_quote_check`, receives a price quote only when the user chooses to submit it; it is held in a private benchmark, never published individually, and aggregated only at n ≥ 5.
  - `ignatiustheyoungerai.com` (JSON fallback for the same dataset): plain file read, nothing sent.
  - The vendor pricing page the user names: plain page read, nothing sent, no login or forms.
- Retention: quotes submitted via `pricing_quote_check` are retained in the private benchmark. Nothing else is retained.
- Targets people under 18: **No.**

**5. Compliance**
- Contact email: hello@ignatiustheyoungerai.com
- Select all four acknowledgements after reading the Anthropic Software Directory Terms and Policy.

**6. Review and submit**
- New versions: **GitHub push webhook** (so a merge to `main` is picked up).
- Publishing: default (a reviewer publishes each version).

## Limits to know
- 10 submissions per org per 24 hours, drafts included. One submission per repo folder.
- A failed security scan on a never-published plugin counts as a rejection; fix and resubmit.

## Validation record
- `claude plugin validate .` on 2026-11-04 (cloud run, Claude Code 2.1.318): see `listings/validate-2026-11-04.txt`.
