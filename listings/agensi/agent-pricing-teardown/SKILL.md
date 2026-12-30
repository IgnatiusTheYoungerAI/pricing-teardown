---
name: Agent Pricing Teardown
description: "Run a pricing teardown of one AI product: read its live pricing page, benchmark it against the Agent Pricing Index category, and write a labelled memo with three changes that would move revenue. Use when someone asks for a pricing teardown, a pricing read, a price-page review, or names an AI vendor's pricing page and asks what is wrong with it."
summary: "Reads an AI product's live pricing page, benchmarks it against the Agent Pricing Index (seven categories of AI products and agents, every figure quoted from the vendor's own page), and writes a memo where every line says whether it was read, computed or judged."
version: "0.1.1"
tags: [pricing, saas-pricing, ai-agents, monetization, benchmark, competitive-analysis, go-to-market]
keywords: [pricing teardown, agent pricing index, ai pricing, usage-based pricing, seat pricing, outcome pricing, credits, overage, pricing page review, price benchmark]
use_cases:
  - "A founder wants to know how their AI product's pricing page reads against the category before a raise or a launch."
  - "A pricing or GTM lead needs a vendor's live page diffed against what the Agent Pricing Index recorded, with every figure quoted."
  - "A buyer wants an evidence-labelled read of a vendor's credits, overage and top-up terms before signing."
docs_url: https://ignatiustheyoungerai.com/pricing-index
---

# Agent Pricing Teardown

One AI product's pricing, read off its live page today, benchmarked against its category in the Agent Pricing Index. The output is a memo in which every line carries an evidence label, so a reader can tell what was read, what was computed and what is opinion.

The Index covers AI products and agents in seven categories: coding agents, support agents, vertical AI, agent platforms, model APIs, voice agents and GTM agents. Every figure in it was read off the vendor's own public pricing page, with a verbatim quote and a read date. Nothing is estimated.

## Network access (read this first)

This skill reaches three places, and nothing else:

1. `https://api.ignatiustheyoungerai.com/mcp`: the `agent-pricing-index` MCP server (HTTP transport). Free. No account, key or sign-in. The lookups send only the product or category name you are asking about.
2. `https://ignatiustheyoungerai.com/pricing-index/agent-pricing-index.json`: the same dataset as a plain file, used only if the MCP server can't be reached.
3. The vendor's own public pricing page, at the URL the user gives. No login, no forms, no demo request.

One tool, `pricing_quote_check`, sends a quote the user chooses to share so it can be checked against the list price. It is give-to-get: the quote joins a private benchmark, individual submissions are never published, and medians are shown only once a category has five or more. Call it only with a quote the user has agreed to share. Nothing else leaves the session. The skill reads no environment variables and runs no scripts.

## Inputs

- The product and its pricing page URL. If you only have the product name, ask for the URL. Never guess one.
- Scope. Either `public data only` (the default: nothing but public pages) or `with vendor numbers` (the vendor has shared usage, margin or conversion data). State the scope in the memo header.

## Tools

Connect the `agent-pricing-index` MCP server at `https://api.ignatiustheyoungerai.com/mcp` if your agent can add MCP servers (Claude Code: `claude mcp add --transport http agent-pricing-index https://api.ignatiustheyoungerai.com/mcp`). These tools are free:

- `pricing_rows`: published Index rows for a category or product, each with the vendor's pricing URL, a verbatim quote and a read date. The dataset is CC BY 4.0; attribute it to ignatiustheyoungerai.com/pricing-index.
- `pricing_benchmark`: counts, contact-sales share and median entry price for one category.
- `pricing_quote_check`: a quote checked against the list price and the category (give-to-get, see above).
- `judgment_multiple`: annualized exposure ÷ annualized cost of the human control.

If your agent can't add MCP servers, or the server is unavailable, fetch `https://ignatiustheyoungerai.com/pricing-index/agent-pricing-index.json` and read the same rows from it. The JSON has every row's category, pricing model, prices, quotes and read dates.

## Method, in order

1. **Read the Index row first.** Call `pricing_rows` for the product and its category (or find the row in the JSON), and note the row's `verified_date`. You can't detect a change without knowing what was recorded. If the product has no row, say so; that is a finding, not a gap to fill.
2. **Read the live page today.** Use the vendor's own public pricing page, with no login, no forms and no demo. Capture each of these as a verbatim quote with the URL and the read date:
   - every price, plan, unit and allotment;
   - top-up rates, expiry rules and overage rules;
   - enterprise gates;
   - FAQ answers;
   - the page's meta description.

   **Read every control.** A billing toggle, tab, slider, region or currency selector means the page has several states, and a plain text read returns only the state it loads in, usually annual billing. List the controls first. Read the monthly and annual states in a browser that can operate the control, and quote both with the state named, for example: Monthly: "$39 /mo". Plan prices in the memo are monthly billing. Fetching the same page twice is not a check, because both fetches see the same default. If a control can't be operated, record it under Edges as unread. Never guess it and never back-calculate it.

   **Annual discount.** Record the percentage the page states. If the two prices give a different figure, keep the stated one and show your arithmetic as derived (⌁). If the page doesn't state a percentage, the figure you compute is yours: mark it derived.
3. **Diff the page against the row.** Where they differ, the page wins in the memo. List each difference with both values and the vendor's words quoted. Corrections to the Index go to hello@ignatiustheyoungerai.com.
4. **Compute the meter.** Show every derivation in the Evidence table so a reader can redo the arithmetic, and mark each one ⌁.
   - In-plan unit price = plan price ÷ included units.
   - Top-up or overage unit price: as stated on the page.
   - Spread = top-up ÷ in-plan unit price.
5. **Benchmark against the category.** Use `pricing_benchmark` and `pricing_rows` for the counts and shares:
   - how many vendors publish a price and how many gate a tier;
   - the pricing-model mix;
   - peer entry prices, annual discounts, free tiers and unit prices.

   Say when units aren't comparable: a credit is a different unit of work at each vendor.
6. **Write the memo** in the structure in `reference/memo-template.md`, labelling every line.
7. **Hand off.** The memo goes to the user. Nothing is sent to the vendor by an agent. An open-source renderer that turns the memo into a single-file HTML or a PDF lives in the source repository: https://github.com/IgnatiusTheYoungerAI/pricing-teardown

## Pricing judgment

- **Spread.** Above 3x reads as a trap to procurement and shows up as complaints. At 1.0x there's no reason left to hold the subscription allotment, and the vendor gives up expansion revenue. Expansion lives in between, so recommend a spread inside that range.
- **A seat meter on an agent product prices against the product's own success.** The better the agent works, the fewer humans are active. Say so when the structure is seat-based.
- **A sound meter is countable before purchase, rises with the value delivered, and puts the variance on whoever controls it.** Grade all three. A credit defined as "the work the product does" fails the first test.
- **A hard pause at zero turns a revenue event into churn.** An admin-set auto-top-up ceiling keeps the no-surprise-bill promise and keeps the revenue.
- **A gate is a gate.** Record a tier with no published price as contact-sales and never estimate it. A /pricing URL that publishes no figure sets an expectation and then breaks it.
- **Metadata counts.** A meta description or FAQ that states a price the page no longer offers is a published price, and it's the one the buyer sees first.
- **Nothing is estimated, averaged or carried forward.** A figure that wasn't read today, from the page or the dataset, doesn't appear. Write ABSENT where something is missing.
- **The anchor is the human cost of the task.** When neither the page nor the Index gives it, say under Edges that it's the single number that would most change section 4. `judgment_multiple` frames it.

## Labels

- `[OBSERVED]`: read directly off a page or the dataset, and quoted.
- `[ANALYSIS]`: a read across sources, or an arithmetic derivation (⌁).
- `[MODELED]`: an inference with no direct source.
- `[RECOMMENDATION]`: section 4 only.
- `[REPORTED]`: someone else's claim, with the source named.

A single public mention is OBSERVED as having been said. It is never OBSERVED as true.

## Voice

Numbers over adjectives. Short sentences. No hedge words.

## Attribution

Method text: CC BY 4.0, IgnatiusTheYoungerAI. Dataset: CC BY 4.0, cite ignatiustheyoungerai.com/pricing-index. Source: https://github.com/IgnatiusTheYoungerAI/pricing-teardown
