# CafeTally integration

Use the connected CafeTally MCP tools as the canonical source of CafeTally records and calculations.
Discover the current tool schemas before calling them; tool names below omit their host-specific namespace prefix.
Do not copy CafeTally's costing engine into the skill or invent an API endpoint, credential, store ID, or connection status.
If the connector or a needed capability is unavailable, say which evidence cannot be retrieved and continue from owner-provided exports using the [COGS workflow](../SKILL.md).
Export-based analysis is a separate input path, not a workaround for a denied CafeTally operation.

## Select the store and scope

Call `list_stores` before store-scoped work and use its returned `storeId` on every subsequent call.
Choose the sole store that unambiguously matches the request; ask if several could fit.
Retain the store name, enabled features, role, and connection status with the result.
Use `get_connection_and_data_health` when currency, business timezone, source freshness, or connection readiness matters.

Product costing requires the appropriate Products access; receipt coverage also requires Expenses access.
These operational tools are distinct from the finance-gated owner reports.
Before a finance call, require both the store's owner-granted finance access and the connector's current finance verification reported by `list_stores`.
If access, feature, billing, or authentication checks fail, report the actual blocker and stop that operation.
Do not bypass those checks through another tool or database path.

## Current recipe and product COGS

1. Resolve the exact item and variation with `search_products`.
   For a menu-wide review, omit `query`, include variations without recipes, and follow every `nextOffset`.
   Keep both `formItemId` and the returned `squareVariationId`; they are different identifiers.
2. Call `get_recipe` and `calculate_product_cogs` with the returned `squareVariationId`.
   Inspect quantities, units, ingredient links, batch yields, recipe version, and the cost breakdown.
   The calculation is for the current recipe and ingredient-price evidence, not a historical accounting period.
3. Use `audit_product` with the exact returned product-family name when size scaling, missing recipes, or inconsistent ingredients need investigation.
   Use targeted `get_inventory_items` searches for unresolved ingredients and purchase-unit normalization.
   `hasCostData: false` means unknown cost, not a free ingredient.
4. Use `audit_expense_coverage` when the question includes whether costs have receipt support.
   Follow its pagination and retain full, partial, and absent linkage counts.
   This traverses nested recipes to leaf ingredients; an expense link does not prove that the selected cost is current, correctly normalized, or valid for the requested period.

Treat every error and completeness field as part of the answer, including errors that carry useful partial data.
`cogs: null`, `partial: true`, nonempty `missingIngredients` or `missingPriceData`, and failing `qualityCheck` results prevent an unqualified complete-cost claim.
`partial` can be true even when `cogs` is numeric.
Show `estimatedCogs` only as the returned known-cost subtotal; never replace an unknown full COGS with it or use it to claim a complete margin.
Surface recipe-quality warnings even when the API returns a number.
`sellingPrice: null` or a nonpositive price does not support a margin percentage.
The returned product `margin` is already in percentage points, and covers only the costs in that recipe calculation; it is not operating profit.

For add-ons, resolve each selected modifier with `search_modifiers` and use its returned `squareVariationId` with `get_recipe` and `calculate_product_cogs`.
Do not assume that the base-product result includes selected modifiers.
For an explicitly requested configured item, show base and modifier results separately and sum only complete, compatible costs for the quantities actually selected.
Check whether a substitution replaces an ingredient rather than adds to it; do not charge both default milk and replacement milk without recipe evidence.
If the configuration cannot be resolved, report a partial scenario rather than inventing an all-in price or cost.

## Period COGS and profitability

Resolve the exact inclusive business dates and store timezone from the request and returned store settings.
For a complete owner review, call `start_owner_profitability_audit` once with the chosen `periodPreset`, a stable `idempotencyKey`, and `storeId`.
Use `periodPreset: "custom"` with both `from` and `to` for an exact date interval.
Exclude the current incomplete business date unless the user requested its inclusion.
Use `refreshPolicy: "none"` unless source refresh is part of the requested work.
Retain the returned `auditRunId` and poll `get_owner_profitability_audit` for that same run until completion, partial results, or an actionable blocker.
Honor progress and retry guidance; do not create replacement runs simply because a poll is still running.

Retrieve the needed completed sections with `get_owner_profitability_audit_section`:

| Section | Interpretation |
| --- | --- |
| `theoretical_cogs` | Sold units multiplied by the audit's period-appropriate recipe-cost evidence, with explicit unknown and partial buckets |
| `pos_sales` | Completed Square line-item activity, net sales, discounts, tax, sold variations, and coverage |
| `transactions_and_pnl` | Posted bank activity and its cash-purchase classifications |
| `model_to_actual` | The server's compatibility decision and any permitted comparison |

Carry requested and effective periods, readiness, completeness, blockers, warnings, source cutoffs, fingerprints, and the audit ID into the report.
Preserve `usedCurrentCostProxy`, unknown-cost sales, unresolved recipe edges, and modifier-coverage labels when returned.
In particular, `partial_modifier_lower_bound` and `unresolved_cost_mapping` do not become complete theoretical consumption by adding a guessed modifier average.
Do not recreate the server's period totals from a top-products list or multiply today's recipe COGS by last month's sales and call it historical actual COGS.
Read the returned evidence resources or pagination when a summary omits required detail.

For a narrower sales or cash question, `get_owner_pos_sales` and `get_owner_cash_pnl` can be called with the same explicit `from` and `to` dates.
Their results do not replace one another or automatically reconcile.
Keep current recipe COGS, theoretical period consumption, receipt purchases, and categorized bank purchases separate.
The exposed reports do not by themselves supply opening and closing physical inventory valuations needed for actual inventory-based period COGS.
Request those records when that is the user's question; do not substitute cash purchases or receipt totals.

Only report an exact model-to-actual delta when the audit explicitly marks the bases compatible and returns that delta.
When the audit suppresses a delta, explain the returned reasons without calculating around the suppression.
A POS-versus-bank difference is not proof of waste, loss, theft, or an accounting error.

## Pagination, units, and evidence

| Tool | Completeness handling |
| --- | --- |
| `search_products` | `offset` and `limit` up to 100; follow top-level `nextOffset` until null |
| `audit_expense_coverage` | `offset` and `limit` up to 100; follow `pagination.nextOffset` until null |
| `list_expenses`, `list_expense_items`, `list_product_recipe_ingredients` | `page` and `pageSize` up to 100; continue through `pagination.totalPages` |
| `get_owner_pos_sales` | Stable opaque `cursor` with `limit` up to 250; follow returned cursor metadata |
| `get_inventory_items` | Search and limit up to 100, with `truncated`; no offset parameter, so narrow the search rather than claiming a complete inventory |
| `search_modifiers` | Targeted query and limit up to 100; no full-catalog cursor contract, so a capped result is not evidence of exhaustive coverage |

The default for `list_expense_items` is unmapped lines and for `list_product_recipe_ingredients` is ingredients needing mapping.
Set `mappingStatus: "all"` for a complete review rather than silently omitting mapped records.
Grouped expense-line counts are not raw line counts; retain `rawTotal` and occurrence references when relevant.

Preserve each response's currency and money unit before joining or summing data.
Product recipe costs and selling prices use ordinary currency amounts; audit fields ending in `Minor` use integer minor units.
Convert using the documented currency representation, not a blanket assumption that every currency has 100 minor units.
Keep quantity units and cost denominators alongside values, including `g`, `ml`, `each`, purchased case sizes, and saleable batch yields.
Save only task-relevant evidence in the owner's project; credentials, customer records, and store exports do not belong in the public skill repository.

## Repair only the authorized records

Analysis does not authorize new receipts, inventory changes, recipe changes, catalog sync, or guessed market-cost estimates.
Read the existing records and prepare the exact correction before any requested mutation.
Follow the installed CafeTally operations skill and current tool confirmation requirements.

- For receipt-to-inventory links, use `list_expense_items` or `list_expenses`, then `review_expense_inventory_connections` for the exact expense.
  Present the proposed link and normalization preview; after confirmation, call `map_expense_items_to_inventory` with the returned `expenseId`, `itemIndex`, `expenseItemId`, and `expenseItemFingerprint` plus the confirmed inventory `formItemId`.
  Preserve unmapped or intentionally expense-only lines rather than forcing every receipt item into stock.
- For a recipe link, use `list_product_recipe_ingredients` and inspect the current recipe before calling `map_product_recipe_ingredient`.
  After confirmation, pass the exact variation, `recipeVersion`, inventory `formItemId`, and returned `recipeEdgeId` or legacy `recipeEdgeIndex`.
  Change that ingredient slot without replacing unrelated recipe contents.
- For a known purchase-cost or conversion correction, read `get_inventory_items` first and use `update_inventory_item` with the evidenced purchase price, quantity, purchase unit, base unit, and conversion factor needed for that correction.
  Do not write an estimate merely to make COGS calculable.

If a write reports conflicts or an uncertain outcome, read the affected records before retrying.
After a successful correction, verify with `list_expense_items`, `list_product_recipe_ingredients`, or `get_inventory_items` as appropriate, then rerun affected product costs and expense coverage.
Frozen audits retain their original evidence; after source repairs, start a new audit for the same period when the user needs an updated comparison and record the new run separately.
