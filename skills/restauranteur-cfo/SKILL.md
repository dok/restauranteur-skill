---
name: restauranteur-cfo
description: Model menu and guest-check economics, labor, break-even, opening costs and first-year scenarios for restaurants, cafes, bars and other food and beverage businesses. Use for food cost, margins, cash planning, menu mix or financial feasibility.
---

# Food and beverage CFO

Build a financial scenario the operator can trace to recipes, invoices, schedules and a realistic service plan.
Read `restauranteur/idea.md`, pricing, offer and operations outputs when available.
Ask for missing location, currency, service format, sales unit and costs that materially change the answer.
Separate confirmed inputs, estimates and unresolved inputs in `restauranteur/cfo-sources.md`.
Read the [COGS skill](../restauranteur-cogs/SKILL.md) when recipe costs, purchase evidence, or inventory consumption need investigation before forecasting.
Use `restauranteur/cogs.md` and `restauranteur/cogs-sources.md` when available, retaining their cost basis, period, currency, source dates, and completeness limits.
With CafeTally connected, use its canonical product-cost calculations and evidence instead of maintaining a second recipe-cost engine.
Only carry a complete, applicable per-item or per-check cost into the forecast; missing or partial COGS remains unresolved rather than becoming zero.
Treat current recipe cost as a forecast input, not proof of historical inventory consumption or actual profitability.

For a narrow operating decision, compare the proposed service with its actual baseline before building an annual forecast.
Record changes in paid checks, menu mix, contribution, displaced full-price purchases, incremental labor, waste and cash exposure by daypart.
Use a service-level worksheet for a bounded trial; the twelve-month calculator is needed only when an annual projection serves the decision.

## Cost one consistent unit

Use a menu item, cover, transaction or average guest check throughout the model.
Do not mix cups sold, items ordered, covers seated and payment transactions.
For a mixed menu, build `restauranteur/menu-costing.csv` with item or check type, channel, volume share, before-tax realized sales, ingredient cost, packaging, variable labor and fees.
Shares must sum to one, and price and every per-unit cost must use the same shares.
A check containing several items needs their combined quantities; item mix is not check mix.
Keep dine-in, takeaway, delivery and catering economics distinct in the worksheet before weighting them.
If their mix varies materially by season or daypart, run separate scenarios rather than assuming a stable average.

- Recipe cost: purchased quantity cost divided by usable quantity after measured prep yield, multiplied by recipe quantity.
- Batch cost: total usable batch cost divided by actual saleable portions or pours.
- Waste: separate prep yield loss from spoilage, overpour, remakes and unsold production; do not count the same loss twice.
- Realized sales: account for discounts, comps and refunds; exclude collected sales tax and tips.
- Fees: distinguish per-transaction amounts from percentage fees and delivery commissions; use the weighted channel mix.
- Labor: include setup, prep, service, closing, cleaning, training, payroll burden and working-owner replacement pay.

Place scheduled staffing in monthly fixed costs for the modeled staffing band.
Include genuinely incremental labor per unit only when it is additional to that schedule.
Rebuild the schedule when volume crosses a staffing threshold; the calculator does not infer step costs.
Rent, utilities, insurance, software, repairs, linen, pest control and recurring permits need explicit costs or a documented zero.
Inventory used in recipes belongs in operating costs; opening inventory and deposits also affect startup cash, so explain the working-capital treatment and avoid treating deposits as expenses.

## Run the model

Use `unit_economics.py` in this skill's directory.
Resolve the installed directory from the loaded skill before running; paths below are relative to this repository.

```bash
python3 skills/restauranteur-cfo/unit_economics.py restauranteur/numbers.json --out restauranteur/cfo.md
python3 skills/restauranteur-cfo/unit_economics.py restauranteur/numbers.json --price 14.50
python3 skills/restauranteur-cfo/unit_economics.py restauranteur/numbers.json --volume 0.8 --json
```

Use [example.json](example.json) as the schema, not as market evidence.
Required fields are `business`, `unit`, `currency`, `price`, `variable`, `fixed_monthly`, `startup`, `days_per_month`, `plan_per_day` and twelve `ramp_per_day` values.
Costs are arrays of `{ "label": "...", "cost": 0 }`; an empty array means explicitly verified zero, never unknown.
A variable cost may add `rate`, a fraction of sales such as `0.029`; its total is `cost + rate * price` so price scenarios recalculate percentage fees.
Across channels with different check prices, aggregate percentage fees using revenue weights: `rate = sum(order_share * channel_price * channel_fee_rate) / average_price`.
For equal numbers of USD 10 dine-in and USD 20 delivery orders with a 30% delivery fee, the average check is USD 15 and its fee is USD 3, so the aggregate rate is 20%.
Do not multiply a simple order-weighted fee rate by the average check.
Recompute the rate when channel mix or relative channel prices change; an aggregate `--price` scenario otherwise assumes their proportions remain constant.
Use one currency throughout and record exchange-rate assumptions separately if needed.
`days_per_month` is the same modeled open-day count for every month; use a documented average and identify unusual closures or seasonality outside this simplified model.
`capacity_per_day` is optional input but required for a favorable plan verdict.

Build the ramp from observed transactions, paid tests, local footfall and conversion assumptions with explicit evidence.
Never convert a simulated panel buy rate or invented purchase frequency into a sales forecast.
Check capacity against the bottleneck station, prep hours, equipment, seating turns, pickup flow and peak demand, not just daily totals.
Document the calculation and check every ramp month, including seasonal peaks.

The report calculates contribution, modeled operating margin, break-even, twelve monthly projections, a peak cumulative funding gap and price/volume/cost sensitivities.
Zero sales has no defined margin; zero or negative contribution has no operating break-even.
A positive projection is conditional on the supplied costs and mix.
The funding gap is a month-end proxy, not sufficient cash to open: separately model payment timing, tax remittances, debt principal and interest, deposits, inventory replenishment, equipment replacement and contingency.
Do not call operating surplus net profit or claim that startup cash outlay is an accounting expense.

## Deliver the operator's decision

Write `restauranteur/cfo-note.md` separately from the generated `restauranteur/cfo.md` so re-running the calculator preserves commentary.
Lead with contribution, break-even, the forecast's most sensitive assumption and the cost of the downside scenario.
Explain whether owner pay, labor burden and major occupancy costs are covered.
List the unresolved quotes and the capacity or staffing change needed to make the scenario credible.
Keep pricing experiments grounded in the same unit; update the worksheet and rerun when price or menu mix changes.

Outputs: `restauranteur/numbers.json`, `restauranteur/menu-costing.csv`, `restauranteur/cfo-sources.md`, `restauranteur/cfo-note.md`, and generated `restauranteur/cfo.md`.
Use `$restauranteur-plan` to compile the financial scenario with the other business evidence.
