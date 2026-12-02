---
name: restauranteur-offer
description: Design or improve a food and beverage menu offer, bundle, catering package, loyalty benefit, or service promise. Use when an operator wants a clearer reason to visit, better value for guests, or an offer that works within margin and service capacity.
---

# Restauranteur Offer

Build an offer guests understand and the team can deliver repeatedly at an acceptable contribution.
Start with the visit occasion rather than adding discounts or extras by default.

## Read the evidence

Read relevant material in `restauranteur/idea.md`, `pitch.md`, `competitors.md`, `pricing.md`, `numbers.json`, `ops.md`, and `board.md` when available.
Prefer real guest feedback, order data, refunds, abandoned orders, and staff observations.
Panel findings may suggest objections to investigate, but they are not observed customer behavior.
If the request concerns an existing business, keep its current offer and operational baseline visible.

## Diagnose the friction

Identify the important obstacles before, during, and after the visit or order.
Typical examples include an unclear menu, an unaffordable total bill, uncertain portions, a long wait, awkward pickup, inconsistent quality, or missing dietary information.
Tie each proposed change to evidence or a labeled hypothesis.
Use the Guest demand and Hospitality and execution sections of [the board lenses](../restauranteur-board/lenses.md) when a broader review helps.

## Build a deliverable offer

Specify the guest, occasion, channel, menu contents, portions, price, allowed modifiers, availability, and service expectations.
For a bundle, show the price and contribution of the full basket and what it might replace in the existing mix.
For catering, include headcount, delivery or collection, setup, service duration, lead time, and the treatment of changes or cancellations.
For loyalty or subscriptions, model redemption, frequency, peak demand, and unused benefits explicitly.

Compare a small set of options using:

| Decision | What to assess |
| --- | --- |
| Guest value | The actual benefit, convenience, or quality improvement for the occasion |
| Contribution | Net selling price less incremental ingredients, yield loss, packaging, fees, and other variable costs |
| Labor and capacity | Added preparation, station time, service steps, and peak workload |
| Waste and complexity | Perishable inventory, uncommon ingredients, substitutions, and forecasting difficulty |
| Cannibalization | Full-price orders or higher-contribution items the offer could replace |
| Reliability | Whether staff can explain and execute the same promise every time |

Use `$restauranteur-cfo` for modeled costs and `$restauranteur-ops` for service constraints.
Do not hide a loss-making promotion inside a favorable food-cost percentage.
If intentionally subsidized, state the budget, duration, capacity limit, and measurement needed to justify it.

## Define honest terms

Use urgency only when stock, season, event capacity, or a stated promotion period makes it real.
Avoid fictitious former prices, simulated testimonials, and unsupported quality or health claims.
Dietary and allergen statements must reflect verified ingredients and preparation controls; a substitution alone does not establish that a dish is allergen-free.
Verify applicable local requirements before recommending alcohol promotions, health claims, or binding refund terms.
Cost any remake or refund promise using a stated assumption, and give staff a clear recovery procedure.

## Test the change

Write `restauranteur/offer.md` with the chosen option, alternatives, cost and capacity implications, evidence gaps, and a test design.
When updating the working pitch is in scope, archive the previous version under a unique version identifier before changing `restauranteur/pitch.md`.
Keep the same identifier in the test record so results can be traced to the exact offer.
Use a limited paid service trial or authorized menu experiment to measure orders, contribution, waste, ticket times, complaints, and repeat visits where observable.
Record the intended comparison and decision threshold before the trial; account for different dayparts, weather, discounts, and channel mix.
An optional simulated panel can compare clarity and objections, but its buy rate cannot establish sales lift.

Planning an offer does not itself publish a menu, message guests, or change a live POS.
After an authorized change to planning inputs, rerun the dependent pricing and finance outputs.

## Outputs

`restauranteur/offer.md`, a versioned pitch when applicable, and a concrete test brief for `$restauranteur-launch`.
Report what guests receive, what the business earns under the stated assumptions, and what remains to be tested.
