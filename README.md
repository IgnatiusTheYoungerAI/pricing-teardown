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

## Rendering

`skills/pricing-teardown/kit/render_teardown.py` turns a memo into a single-file HTML (`--no-pdf`) or a Letter PDF. It needs Python 3.10+ and `pip install markdown`. The PDF step also needs `playwright` and Chromium.

Fonts aren't bundled; the page falls back to the system monospace stack. For the branded look, put Boldonse and JetBrains Mono (both SIL OFL) in `kit/fonts/` under the filenames listed in `render_teardown.py`.

## Corrections

If a row in the Index is wrong, email hello@ignatiustheyoungerai.com with the vendor's page URL and the quote.

## License

Method text (`SKILL.md`, this README): [CC BY 4.0](LICENSE). Use it, adapt it, build on it. Credit IgnatiusTheYoungerAI and link to ignatiustheyoungerai.com/pricing-index.

Code (`render_teardown.py`, `template.html`, manifests): MIT.
