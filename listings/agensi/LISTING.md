# Agensi listing: paste-ready copy

Submit at https://www.agensi.io/dashboard/submit after enabling Creator Mode (Dashboard → Settings). Upload `agent-pricing-teardown.zip` (built by `build-zip.sh`). Most fields fill from the SKILL.md frontmatter; use the text below wherever the form asks for it.

## Price

Free. No payout method needed.

## Name

Agent Pricing Teardown

## One-line description

Reads an AI product's live pricing page, benchmarks it against the Agent Pricing Index, and writes a memo where every line says whether it was read, computed or judged.

## Long description

Most pricing advice for AI products is opinion. This skill runs on evidence.

It reads one vendor's live pricing page today, every billing toggle in every state, and quotes each figure with the URL and the read date. It then benchmarks that page against its category in the Agent Pricing Index: seven categories of AI products and agents (coding agents, support agents, vertical AI, agent platforms, model APIs, voice agents, GTM agents), each row read off the vendor's own public page with a verbatim quote. Nothing in the Index is estimated, averaged or carried forward.

The output is a memo. Every line carries a label: OBSERVED, ANALYSIS, MODELED, RECOMMENDATION or REPORTED. The memo computes the meter (in-plan unit price, overage, spread), lists what the page commits the buyer to, and ends with three changes that would move revenue, each with a mechanism, the evidence, the size and the risk.

What it connects to: the free `agent-pricing-index` MCP server at api.ignatiustheyoungerai.com (no key, no account), with a plain JSON fallback if your agent can't add MCP servers. Full disclosure of every network call is at the top of the skill.

Built by a pricing strategist with twelve years in enterprise pricing. Method text CC BY 4.0. Dataset CC BY 4.0. Source on GitHub.

## Tags

pricing, saas-pricing, ai-agents, monetization, benchmark, competitive-analysis, go-to-market

## Category

Grow → Research & Analysis (alternative: Operate → Business & Operations)

## Supported agents

Claude Code, Cursor, Codex CLI, Gemini CLI, GitHub Copilot, and any agent that can fetch a URL. The MCP server is optional; the JSON fallback works everywhere.

## Docs URL

https://ignatiustheyoungerai.com/pricing-index

## Do not include (Agensi Terms §6.3a)

No link, mention or upsell of the paid human-reviewed teardown, no Stripe payment links, no price for off-platform services. Links to ignatiustheyoungerai.com and the GitHub repo are allowed ("documentation, website, or source repository").

## After approval

1. Copy the listing URL.
2. Reply to Joeri Brons with the link and the placement ask (featured slot or a link from their Learn pages to the Index).
3. Join the affiliate program at https://www.agensi.io/affiliates and use the affiliate link, not the bare listing URL, in the README and on the site.
