---
name: restauranteur-ops
description: Plan or improve food and beverage operations, including recipes, purchasing, staffing, service flow, routines, and opening readiness. Use for restaurants, cafes, bars, bakeries, food trucks, pop-ups, and catering when the question is how to deliver the service reliably.
---

# Restauranteur Operations

Turn the menu and service promise into a workable shift with traceable costs and clear responsibilities.
For an existing operation, diagnose the current bottleneck from observed service and data before proposing changes.
Apply only the sections relevant to the request.

## Establish the operating baseline

Read `restauranteur/idea.md`, `offer.md`, `numbers.json`, and any existing recipes, schedules, supplier records, service logs, or approved procedures.
Confirm the format, jurisdiction, service channels, opening hours, menu, staffing, equipment, and production or seating constraints that matter.
Separate confirmed facts, operator estimates, and unknowns.
Use connected operational systems for authorized reads when available, and preserve their role as the source of truth.
Do not silently write planning assumptions back to inventory, recipes, schedules, or other live records.

## Standardize production

For the relevant menu items or production families, define:

- Recipe version, batch size, ingredient quantities and units, usable yield, portion size, and expected portions per batch.
- Purchase units converted to usable recipe units, including trim, preparation loss, and measured waste without counting the same loss twice.
- Preparation sequence, station and equipment, active labor, elapsed time, and quality checks.
- Storage, labeling, holding, cooling, reheating, and discard procedures drawn from approved local requirements where applicable.
- Ingredient and allergen information, cross-contact controls, permitted substitutions, and who authorizes recipe changes.

Make unknown shelf life or holding limits a verification task, not an invented number.
Link recipe versions to the costing model so a portion or supplier change triggers a cost review.
Use the [COGS skill](../restauranteur-cogs/SKILL.md) to verify CafeTally recipe costs, receipt mappings, and ingredient coverage before carrying the change into pricing or finance.
Keep proposed corrections separate from live inventory or recipe writes, and verify authorized changes against the resulting CafeTally records.

## Plan purchasing and stock

For critical inputs, record supplier, pack size, usable unit cost, delivery window, lead time, minimum order, payment terms, and a backup where practical.
Use current supplier quotes or public sources with dates; mark quote-only prices as unresolved.
Set par and reorder proposals from demand by daypart, usable on-hand stock, scheduled receipts, lead time, buffer, storage capacity, and perishability.
Explain the assumptions behind any buffer and revise them using actual stockouts and waste.
Separate spoilage, overproduction, portion variance, and unrecorded consumption in the waste log.
Define who checks deliveries, rejects unsuitable goods, records counts, and places orders.
Use consistent units, valuation, locations, and count cutoffs for opening and closing inventory so `$restauranteur-cogs` can distinguish purchases from period consumption.

## Check service capacity and staffing

Map the flow from receiving and prep through ordering, production, handoff, dining or delivery, dishwashing, closing, and replenishment.
Show station ownership and the handoffs guests notice.
Estimate or measure throughput by peak interval, including queueing, recovery time, equipment contention, and competing channels.
A daily average is not enough to prove that a lunch rush or event can be served.
Use timed rehearsals or service observations to validate the limiting station.

Build staffing coverage for prep, service, breaks, cleaning, administration, and absence cover.
Distinguish wage rate from loaded employer cost and count owner labor explicitly.
Use local labor requirements and actual pay assumptions rather than a generic labor percentage.
For restaurants, check covers and table turns; for cafes and bars, production and handoff; for bakeries, batch schedules; for catering, event and transport windows.
Carry the resulting capacity and labor assumptions into `$restauranteur-cfo` when planning-file updates are in scope.

## Write routines staff can use

Write concise routines for the requested opening, service, allergen inquiry, complaint recovery, closing, ordering, and stock-count workflows.
Each routine names the role, trigger or frequency, ordered steps, required record, exception path, and completion check.
Include relevant cash and POS reconciliation, equipment checks, cleaning responsibilities, waste recording, and shift handoff.
Use checklists at the station where the work happens and remove duplicate recording when the existing system already captures it.
Recommend tools only when they solve an identified operating gap; verify current capabilities and prices before comparing products.

## Verify local readiness

Build a jurisdiction-specific register of applicable approvals and requirements using current official sources.
Depending on format, check food business registration, premises approval, health inspection, food-handler requirements, fire or occupancy approval, accessibility, mobile vending or commissary rules, alcohol licensing, waste handling, and insurance.
For each applicable item, record the authority, source URL, date checked, responsible role, required evidence, and status: confirmed, pending, or applicability unresolved.
Never infer approval from an application or from a permit held by another premises or operator.
If jurisdiction or an authoritative requirement is unknown, leave the affected procedure or opening condition unresolved and identify who can confirm it.

## Prepare for disruptions

Prioritize the few failures that most affect this operation: staff absence, refrigeration or power failure, supplier shortage, allergy communication, POS outage, demand spikes, or low sales.
Give each a trigger, immediate response, responsible role, and recovery condition based on verified procedures.
Do not replace a food safety escalation procedure with a customer-service refund.

## Outputs

Write `restauranteur/ops.md` as the operating plan, with linked recipe, purchasing, staffing, or SOP detail only where useful.
Summarize proposed changes to `restauranteur/numbers.json` and rerun `$restauranteur-cfo` after authorized updates.
Name the unresolved constraints that block `$restauranteur-launch` and the observations needed to validate throughput and workload.
