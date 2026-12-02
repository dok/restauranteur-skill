---
name: restauranteur-cogs
description: Calculate, audit, and improve food and beverage cost of goods sold using recipes, yields, supplier receipts, inventory counts, and sales mix. Use for recipe costs, food-cost percentages, missing ingredient costs, supplier price changes, or actual versus theoretical COGS; integrates with CafeTally when connected.
---

# Food and beverage COGS

Give the operator a defensible cost result, the evidence missing from it, and the next useful correction.
Use CafeTally as the canonical source for connected recipes, ingredient prices, expense links, and server-calculated audits.
Read [the CafeTally workflow](references/cafetally.md) before using that connector and [costing and variance methods](references/costing.md) when computing from exports or explaining a result.

## Choose the question and cost basis

Read the existing business brief and cost evidence before asking for information already provided.
Identify the store, product variation or category, currency, selling unit, channel, and whether the request is about today's recipe or an exact business-date period.
For an existing operation, prefer observed recipes, invoices, stock counts, sales, and waste logs.
For a new menu, label quotes and assumed yields as projections.

| Question | Basis and required evidence |
| --- | --- |
| What does this item cost to make now? | Current recipe quantities, batch yields, mapped ingredients and their current cost evidence |
| What should the sold menu have consumed? | Exact-period sales and modifier mix matched to recipes and the stated price basis |
| What did the operation actually consume or recognize as COGS? | Consistent opening and closing inventory valuations, period purchases, transfers and documented classification adjustments |
| What did we pay suppliers this month? | Posted cash purchases; a separate view that does not establish inventory-adjusted COGS |

Do not substitute one basis for another because a number is available.
Current recipe cost multiplied by historical sales is a current-cost proxy unless historical recipes and prices are supported.
Actual inventory depletion includes waste and other non-sale usage; distinguish total consumption from any accounting reclassification of those amounts.

## Use CafeTally when connected

1. Discover the available CafeTally tools, call `list_stores`, and select the exact returned store that fits the request.
   Ask which store only when the intended store is ambiguous.
2. For an item, resolve its variation using `search_products` or `search_modifiers`, inspect `get_recipe`, and use `calculate_product_cogs`.
   For menu-wide work, page through the complete requested population and keep coverage totals.
3. Check relevant receipt linkage with `audit_expense_coverage` and investigate gaps with inventory, expense-line and recipe-edge read tools.
   A receipt link establishes evidence linkage, not historical valuation or verification of the latest price.
4. For a complete period owner review, follow the connector's finance access and verification requirements, start one frozen profitability audit, and retrieve its completed COGS and comparison sections.
   Preserve its effective period, calculation basis, cutoffs, warnings, coverage, and comparability decision.
5. Report what is known before proposing repairs.
   Correct live costs, recipes, mappings, receipts or catalog data only within the user's authorized scope and the tools' confirmation requirements, then reread and recalculate.

Ordinary recipe costing is not the same permission scope as owner finance reporting.
Do not require a finance audit for a single drink cost or bypass a finance restriction through another tool.
If CafeTally is unavailable, say so and use user-provided exports with the same method; do not invent a connection, store, response, or replacement API.
Adding or invoking this skill does not authorize bulk recipe edits, receipt saves, supplier purchases, catalog syncs, or menu-price publication.

## Check completeness before a conclusion

Preserve `partial`, null costs, missing ingredient and price lists, quality warnings, estimated subtotals, and excluded items from the tool response.
A non-null cost can still be partial.
A known-cost subtotal is not a complete item cost or a safe basis for a confident margin recommendation.
A complete calculation can still use estimated prices; describe evidence quality separately from numerical completeness.
Do not fill missing ingredients with zero or assumed market prices to make the report look complete.
If an estimate is requested, separate its source, range and assumptions from verified costs and from persisted CafeTally data.

Check purchased units against recipe units, pack quantity, usable yield, batch output, portion size, modifiers, substitutions, packaging and channel mix.
Do not add recipe waste or prep yield loss a second time when the canonical cost already includes it.
Show ingredient/packaging cost separately from payment fees, delivery commissions, scheduled labor, rent and other operating costs.
Use a declared classification policy consistently and identify any direct production labor included in a supplied accounting COGS figure.
CafeTally's recipe margin is not the business's operating or net margin.

## Explain the action

Rank material issues by supported impact: broken or absent costs, unit/yield mistakes, stale supplier prices, unrecorded modifiers, portion or waste variance, and menu mix.
Distinguish a measured issue from a hypothesis that needs a weigh-out, count or invoice.
For a proposed change, show the affected item, evidence, expected cost difference, volume assumption, service or quality tradeoff, and how the operator can verify the result.
Do not describe unexplained variance as theft or a proven loss.
Use actual paid sales when estimating business impact; simulated guest panels cannot supply volume.

For substantial reviews, write `restauranteur/cogs.md` and `restauranteur/cogs-sources.md` in the owner's business workspace.
The report should contain scope and basis, cost/coverage results, largest drivers, unresolved evidence, and proposed or verified actions.
The source ledger should retain exact returned identifiers, dates, original money units, conversion assumptions, recipe versions and audit references needed to reproduce the findings.
Add a menu-costing or inventory-variance worksheet only when the requested analysis needs it.
Keep private store records and generated reports out of the public skill repository.

Pass verified per-unit costs and their basis to [the CFO](../restauranteur-cfo/SKILL.md) and [pricing](../restauranteur-pricing/SKILL.md), and portion, prep or waste fixes to [operations](../restauranteur-ops/SKILL.md).
Do not copy a period purchase total into a per-unit model or overwrite projected inputs with an incompatible actual figure.
[The business plan](../restauranteur-plan/SKILL.md) can include the COGS report without treating its presence as proof of viability.
