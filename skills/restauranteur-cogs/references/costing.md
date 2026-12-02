# COGS methods and evidence

Use this reference for exported data, manual checks, and explanations of server results.
Keep CafeTally's returned calculation authoritative for connected data; a separate worksheet is a scenario or reconciliation, not a replacement record.

## Define scope before arithmetic

Record location, inclusive business dates, count cutoffs, currency, ingredient categories, sales channels, and valuation method.
Keep opening and closing counts on the same scope and document receipts or service activity around the count time.
Separate ingredients, beverages, packaging and other categories when their classification or sales denominator differs.
The inventory identity is beginning inventory plus applicable additions less ending inventory; purchase payments and inventory/accounting recognition can occur in different periods.
Use the owner's established accounting policy for classification rather than imposing a universal tax treatment.
See [IRS Publication 334, accounting methods and COGS](https://www.irs.gov/publications/p334).

## Recipe and batch costs

Normalize a purchase pack into the recipe's base units using the actual quantity in the pack and a known unit conversion.
Include attributable acquisition charges and credits consistently; do not silently include recoverable purchase taxes in one source and exclude them from another.
Do not infer a mass-to-volume conversion without an ingredient-specific density or measured yield.
Distinguish as-purchased quantities from edible or usable quantities and apply the relevant preparation yield once.
Purchased ready-to-use product does not need the same trimming adjustment as its raw equivalent.
The [USDA Food Buying Guide](https://foodbuyingguide.fns.usda.gov/Appendix/ResourceAppendixB) illustrates these as-purchased and ready-to-serve conversions.

```text
acquisition cost per purchased base unit = net pack cost / purchased base units
usable cost per unit = attributable batch ingredient cost / measured usable batch output
portion ingredient cost = usable cost per unit * portion quantity in the same unit
recipe portion cost = sum(portion ingredient costs) + included portion packaging
```

For nested prep, cost the input recipes and divide by the measured finished yield at each actual transformation.
Do not apply a raw-to-prepared yield again to an ingredient already priced per prepared unit.
Keep spoilage, overportioning, remakes and unsold production separate from preparation yield assumptions.
Inspect the recipe before adding packaging or an allowance that may already be present.
Resolve variants and substitutions explicitly: replacing dairy with oat milk normally replaces one ingredient cost, while an extra shot adds cost.
Do not add both base and replacement ingredients without evidence that the recipe uses both.

## Sales-weighted theoretical cost

Match complete sales detail to the correct item, variation, modifier and recipe version where supported.
Record how refunds, voids, complimentary orders and remakes are represented; a financial refund does not necessarily reverse ingredient use.
For a supported recipe and price basis, theoretical ingredient usage is the sum of quantities required for the recorded preparations.
Value that usage using the stated cost basis and retain unknown or unmatched quantities separately.
Report both row and sales coverage, not only the number of recipes with a price.
An item that could not be costed must not disappear from the denominator or be assigned zero cost.

Current recipe prices applied to past sales produce a current-cost proxy.
Label any missing historical recipe, cost, modifier or sales evidence before comparing that result with period consumption.
The [Restaurant365 actual-versus-theoretical guide](https://docs.restaurant365.com/docs/actual-vs-theoretical-analysis) illustrates why count boundaries, cost basis and operational variance reports need to be distinguished from financial statements.

## Inventory consumption and variance

```text
inventory consumption = opening inventory + net purchases received
                      + transfers in - transfers out - closing inventory
usage variance = actual consumption quantity - comparable theoretical usage quantity
```

Deduplicate purchase records and account for returns, credits, transfer pairs and receipts received but unpaid according to the chosen recognition basis.
Use consistent valuation for the monetary inventory equation.
If non-sale consumption is reclassified outside COGS, show that adjustment explicitly rather than silently changing the identity.
The [Oracle unit variance report](https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/section_159101491703.html) distinguishes purchases, transfers, actual usage and theoretical usage.

Count-to-count consumption already includes waste, staff meals, donations and other stock depletion.
Use those records to explain variance; do not add them to consumption again.
For example, fictional opening inventory of 1,000 plus net receipts of 4,000 less closing inventory of 1,200 gives consumption of 3,800 in the same currency.
If 200 of that consumption is recorded waste, the total remains 3,800.
Compare quantity variance on the same scope before attributing dollar variance, which may also reflect purchase-price or valuation changes.
If bases differ, report the separate figures and the missing reconciliation evidence without asserting an exact overuse amount.

## Ratios and the operator's decision

```text
food-cost percentage = scoped food cost / matching net food sales * 100
recipe margin percentage = (net unit selling price - recipe unit cost) / net unit selling price * 100
markup percentage = (net unit selling price - recipe unit cost) / recipe unit cost * 100
```

Use net sales after relevant discounts and refunds, excluding collected sales tax and tips; state the treatment of service charges.
For a zero or negative denominator, report the ratio as unavailable rather than inventing a useful percentage.
Recipe margin covers only the costs actually included in the recipe basis.
It does not demonstrate operating profitability after labor, fees and occupancy.
The [Business Queensland financial-statement guide](https://www.business.qld.gov.au/running-business/finance/essentials/statements) explains gross profit and gross-margin denominators.

Prioritize verified corrections with an observable follow-up: weigh a portion, verify pack quantity, trace a receipt, review a substitution, or count a high-variance ingredient.
For a proposed supplier or portion change, show per-unit cost difference and actual volume assumptions separately from realized savings.
Unexplained variance is a question to investigate, not evidence of theft.
