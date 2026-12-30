# pricing-teardown

A Claude Code plugin that runs a pricing teardown of one AI product. It:

1. reads the vendor's live pricing page;
2. benchmarks it against its category in the [Agent Pricing Index](https://ignatiustheyoungerai.com/pricing-index);
3. writes a memo in which every line carries an evidence label.

## Install

```bash
claude plugin marketplace add IgnatiusTheYoungerAI/pricing-teardown
claude plugin install pricing-teardown@ignatiustheyoungerai
```

## Use

Ask Claude:

> Run a pricing teardown of <product>, pricing page <url>.

## What it connects to

The plugin adds one MCP server, `agent-pricing-index`, at `https://api.ignatiustheyoungerai.com/mcp`. The skill uses its free tools: `pricing_rows`, `pricing_benchmark`, `pricing_quote_check` and `judgment_multiple`. No account or key is needed.

`pricing_quote_check` and `pricing_submit` are give-to-get. A quote you send joins a private benchmark. Individual submissions are never published, and medians are shown only once a category has five or more submissions.

The Index dataset is CC BY 4.0. Attribute it to ignatiustheyoungerai.com/pricing-index.

## Paid services, disclosed

The skill and the free tools do the whole teardown; nothing in the memo is advertising. One tool on the same MCP server, `order_teardown`, returns the tiers and checkout links for a human-reviewed pricing teardown sold by IgnatiusTheYoungerAI LLC. The skill calls it only when you ask for a reviewed verdict rather than a lookup, and never on its own. If you don't want the offer at all, tell Claude so, or remove the final section of `skills/pricing-teardown/SKILL.md`. Other tools on the server marked PAID (`pricing_changes`, the `fde_*` set) are outside this plugin and the skill doesn't call them.

## Rendering

The IY teardown kit turns a memo into a single-file HTML or a Letter PDF with the brand fonts. It lives in its own repository so this plugin stays text-only: https://github.com/IgnatiusTheYoungerAI/pricing-teardown-kit

## Listings

The Agensi listing source and the directory submission notes also live in the kit repository, under `listings/`.

## Corrections

If a row in the Index is wrong, email hello@ignatiustheyoungerai.com with the vendor's page URL and the quote.

## License

Method text (`SKILL.md`, this README): [CC BY 4.0](LICENSE). Use it, adapt it, build on it. Credit IgnatiusTheYoungerAI and link to ignatiustheyoungerai.com/pricing-index.

Manifests: MIT. The renderer (in the kit repository): MIT.
