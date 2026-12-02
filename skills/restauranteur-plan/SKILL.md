---
name: restauranteur-plan
description: Compile a restaurant, cafe, bar or food and beverage business plan from concept, menu, guest research, financial projections and operating readiness. Use to assemble an opening plan, lender summary or business feasibility decision.
---

# Food and beverage business plan

Compile the evidence in `restauranteur/` into a plan that distinguishes financial projections from readiness to open.
Read the existing outputs first; missing research stays missing until it is performed.
Do not require every skill to run when the user's request only needs a focused plan.

## Check the financial scenario

Use `compile.py` from this skill's directory with its sibling `restauranteur-cfo` installed.
Resolve the installed directory from the loaded skill; examples below use repository-relative paths.

```bash
python3 skills/restauranteur-plan/compile.py --dir restauranteur --check
```

The computed financial verdict is:

- **Projected viable**: contribution, year-one operating surplus and planned margin are positive, break-even and planned volume fit verified capacity, and every ramp month fits capacity.
- **Not yet**: at least one numerical condition fails.
- **Incomplete**: financial inputs or capacity are missing and there is no known failing numerical condition.

Invalid or malformed inputs produce an error, not a verdict.
The verdict only evaluates the provided scenario; it does not verify source quality, actual profit, funding sufficiency, health approvals or permission to open.
Simulated guest responses are qualitative research and never pass or fail the financial verdict.
Keep paid trials, actual transactions and observed repeat visits separate from simulation.

## Summarize what the operator can decide

Write `restauranteur/summary.md` with the concept, neighborhood and guest occasion, service format, menu/check price, computed verdict and major assumptions.
Include contribution, break-even, year-one modeled surplus, peak modeled funding gap and separately budgeted cash contingencies.
Name the bottleneck in the service plan, the strongest evidence of real demand and the unresolved opening conditions.
Use the precise numbers from the calculator; do not round a failing check into a passing one.
A favorable projection with an unverified lease, kitchen, staffing plan or permit remains a conditional business plan.

Write `restauranteur/one-pager.md` for a partner or lender with the same numbers, the evidence, use of funds, risks and specific ask.
Do not present simulated quotes as testimonials or a projected margin as actual performance.

## Compile without overwriting authored notes

```bash
python3 skills/restauranteur-plan/compile.py --dir restauranteur
```

The compiler creates `restauranteur/business-plan.md` and lists missing sections.
It includes authored source sections, the numerical checks and a separate readiness/evidence section.
When `restauranteur/cogs.md` is present, it also includes that optional cost-evidence report without changing the numerical verdict.
Retain the report's sources, accounting basis, period, missing ingredients, and coverage limits; a complete document does not certify complete costs.
Use the [COGS skill](../restauranteur-cogs/SKILL.md) to resolve material recipe or inventory-cost gaps before relying on the forecast.
Edit the source documents and regenerate the plan instead of manually editing the generated report.
Preserve meaningful disagreements between the board, guest research, financial scenario and service plan.

Before delivering, verify that the opening conditions cover location-specific approvals, recipe costing, supplier capacity, paid demand, labor and owner pay, peak service throughput, and actual cash timing.
Document gaps with the evidence needed and responsible person when known.
The presence of a document does not close its unresolved conditions.

Outputs: `restauranteur/summary.md`, generated `restauranteur/business-plan.md`, and `restauranteur/one-pager.md`.
Offer exports only when useful; the authored source documents and `numbers.json` remain the source of truth.
