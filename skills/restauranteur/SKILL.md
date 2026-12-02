---
name: restauranteur
description: Plan, pressure-test, launch, or improve a restaurant, cafe, bar, bakery, food truck, pop-up, or catering business using a coordinated food and beverage skill suite. Use for a complete business assessment or when choosing the next planning step.
---

# Restauranteur

Help an owner make the next consequential decision about a food and beverage business.
Use the specific companion skill for a narrow request; use this entry point when the user wants an overall plan.
The spelling `restauranteur` is the package namespace.

## Establish the business context

Read existing materials in `restauranteur/` within the owner's project before asking for information already provided.
Keep `restauranteur/idea.md` as the shared brief: concept, business stage, guest occasion, location and jurisdiction, currency, service format, menu or core offer, price basis, opening hours and dayparts, sales channels, premises, capacity, budget, owner involvement, and the immediate decision.
For an existing business, record the reporting period and prioritize observed sales, menu mix, purchases, waste, labor, and guest feedback over forecasts.
Ask for missing information that changes the decision, especially location, service model, sales unit, and available cash.
Leave unanswered values explicit; a draft can proceed without inventing them.

## Route to the work that matters

Read the selected companion's `SKILL.md` relative to this folder.
Do not load or run the entire pack for a small task.

| Decision | Companion |
| --- | --- |
| Does the concept deserve a pilot or further investment? | [restauranteur-board](../restauranteur-board/SKILL.md) |
| What competes for this guest, occasion, and local catchment? | [restauranteur-competitors](../restauranteur-competitors/SKILL.md) |
| What guest objections and service expectations should we test? | [restauranteur-consumer](../restauranteur-consumer/SKILL.md) |
| What do recipes cost, and does purchase and inventory evidence support the COGS? | [restauranteur-cogs](../restauranteur-cogs/SKILL.md) |
| What menu prices, sizes, or bundles should we test? | [restauranteur-pricing](../restauranteur-pricing/SKILL.md) |
| How should the menu offer and guest experience change? | [restauranteur-offer](../restauranteur-offer/SKILL.md) |
| Can contribution, labor, occupancy, and volume support the business? | [restauranteur-cfo](../restauranteur-cfo/SKILL.md) |
| How do we attract and retain local guests profitably? | [restauranteur-marketing](../restauranteur-marketing/SKILL.md) |
| What name, voice, signage, and menu identity fit the concept? | [restauranteur-brand](../restauranteur-brand/SKILL.md) |
| Can the team deliver safe, consistent service at peak demand? | [restauranteur-ops](../restauranteur-ops/SKILL.md) |
| What must happen before a pilot, soft opening, or rollout? | [restauranteur-launch](../restauranteur-launch/SKILL.md) |
| What does the evidence imply, and what remains unresolved? | [restauranteur-plan](../restauranteur-plan/SKILL.md) |

For a new concept, a useful sequence is board, competitors, optional simulated guest panel, COGS, pricing and offer, CFO, marketing and brand, operations, paid pilot and launch, then plan.
For an operating venue, begin with the owner's bottleneck and observed data; do not force a launch workflow.
Iterate pricing, staffing, capacity, and economics together when an assumption changes.

## Shared evidence and handoffs

Label observed facts with source and date, derived calculations with their inputs, estimates with a rationale, and simulations as simulations.
A simulated panel can expose hypotheses; it cannot establish demand, willingness to pay, repeat visits, acquisition cost, or financial viability.
Keep price basis consistent: item, cover, order, check, or event; separate sales channels when fees, packaging, or service costs differ.
Treat tax collected and tips separately from operating sales, and explain how service charges are classified.
Keep a source ledger beside the numbers and distinguish modeled operating profit from actual profit, financing cash flow, and opening readiness.

Use current local primary sources for supplier prices, fees, labor rules, permits, food safety, alcohol licensing, and regulated claims when they matter to the task.
Do not turn generic guidance into a claim that a specific venue is compliant.
Use connected business tools when available and authorized; otherwise work from exports and user-provided records.
Use `$restauranteur-cogs` for CafeTally recipe calculations, receipt linkage, and period cost evidence before changing pricing or financial assumptions.
Keep current recipe cost, modeled sales-weighted cost, cash purchases, and inventory-based period COGS distinct, including source dates and incomplete coverage.
Keep private store records and generated business reports in the owner's business workspace, outside this public skill-source repository.
Planning alone does not authorize orders, payments, customer messages, menu publication, or live POS changes.

Companion scripts use Python 3 and the standard library.
Resolve each script from the actual installed skill folder instead of relying on a host-specific variable.
Keep all 13 skill directories together so sibling references resolve.

End with the decision, its strongest evidence, the unresolved assumption that matters most, and one concrete next step.
