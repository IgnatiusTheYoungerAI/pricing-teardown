# Privacy: the Agent Pricing Index API and the pricing-teardown plugin

*Draft for ignatiustheyoungerai.com/privacy. Not live yet. The Anthropic plugin directory expects a privacy policy URL from any plugin that connects to a remote MCP server; set `privacyPolicyUrl` in `.claude-plugin/plugin.json` once this page is published.*

Effective: <date published>

IgnatiusTheYoungerAI LLC runs the Agent Pricing Index at ignatiustheyoungerai.com/pricing-index and the `agent-pricing-index` MCP server at api.ignatiustheyoungerai.com. This page says what those services receive, keep and publish.

## What the Index is

A public dataset of what AI products and agents charge, read off each vendor's own public pricing page. It is published under CC BY 4.0. It contains no personal data.

## What the API receives

**Lookups.** `pricing_rows`, `pricing_benchmark` and `judgment_multiple` receive the product or category name you ask about, plus the standard request data any web server sees (IP address, user agent, time). We keep request logs for up to 30 days for abuse prevention and capacity planning, then delete them. We do not build profiles from them.

**Submissions.** `pricing_quote_check` and `pricing_submit` receive a price quote or a pricing figure only when you choose to send one. We keep what you send: the figure, the vendor and category it concerns, and the date. We do not ask for, and ask you not to include, your name, your company's name, or any contract text. If you include them anyway, we remove them when we see them.

## What we publish from submissions

Only aggregates. A category's median appears only once it holds five or more submissions. No individual submission is ever published, shared or sold, and nothing we publish can be traced back to one submitter.

## What we never do

We do not sell data. We do not share submissions with the vendors they concern. We do not use submissions to contact you. We do not set cookies through the API.

## The plugin

The pricing-teardown plugin runs inside your own agent. It reads the vendor's pricing page you name, calls the API above, and writes a memo on your machine. Nothing from your session leaves it except the API calls described here. The plugin's source is public at github.com/IgnatiusTheYoungerAI/pricing-teardown, and every endpoint it reaches is listed in its README.

## Third parties

The API and the site run on Cloudflare. Cloudflare's own privacy policy governs what its network sees in transit.

## Your choices

Don't send a quote and nothing about you is stored beyond the 30-day request log. To have a submission deleted, email hello@ignatiustheyoungerai.com with the vendor and the date you sent it; we can delete it as long as it is still identifiable, which is before it is folded into an aggregate.

## Changes

Changes to this page are dated here, never silent.

## Contact

hello@ignatiustheyoungerai.com
