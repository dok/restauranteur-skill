---
name: restauranteur-board
description: Pressure-test a restaurant, cafe, bar, bakery, food truck, pop-up, or catering concept through guest demand, unit economics, and hospitality execution. Use before opening, expanding, changing format, or committing significant operating spend.
---

# Restauranteur Board

Give the operator a clear decision and the evidence needed to make the next commitment.
Evaluate the specific decision, such as a first location, a second service period, a new menu, or a catering channel.
An existing business should be assessed against its observed baseline rather than treated as a new opening.

## Establish the brief

Read `restauranteur/idea.md` and relevant existing research, operating results, and cost models in the user's project.
If the idea file is missing, write it from the conversation and label unknowns rather than filling them with guesses.
Capture:

- Format, stage, location or catchment, and the decision under consideration.
- Guest, visit occasion, daypart, and nearest substitute.
- Menu promise, representative basket or cover, planned prices, and sales channels.
- Service model, opening hours, seating or production limits, and alcohol service if relevant.
- Available cash, operator time, staffing, existing commitments, and constraints supplied by the user.

Ask only for missing information that would change the decision.
Write `restauranteur/board/brief.md` as a neutral, self-contained brief with sources and dates for observed results.
Separate facts, estimates, and unresolved questions.

## Convene three independent reviews

Read [lenses.md](lenses.md).
Assign the Guest demand, Unit economics, and Hospitality and execution lenses to separate subagents when available.
Give each the same brief, the relevant lens, and one output path: `restauranteur/board/guest.md`, `economics.md`, or `execution.md`.
Use the host's available delegation tools and concurrency limits; queue reviews when necessary.
If delegation is unavailable, perform three distinct passes and disclose that they were not independent agents.
These are analytical roles, not real advisers or endorsements by named people.

Each memo should contain:

1. A recommendation: PROCEED, PROCEED IF, HOLD FOR EVIDENCE, or DO NOT PROCEED.
2. The strongest evidence supporting the concept or change.
3. The few risks most likely to prevent repeat visits, sufficient contribution, or reliable service.
4. Missing evidence, with a practical way to obtain it.
5. Conditions that can be checked before the next commitment.

Do not convert missing data into a favorable vote or use a simulated guest panel as proof of demand.
Optional scores are subjective assessments; a numeric average must not override a critical constraint.

## Chair the decision

Write `restauranteur/board.md` with the vote, shared risks, meaningful disagreements, and a combined conditions checklist.
For each condition, identify the evidence needed, the responsible role when known, and the decision it blocks.
Distinguish an attractive concept from a feasible site, an affordable operation, and permission to open.
Conclude with the smallest next test or research task that could change the recommendation.
Do not imply that the review authorizes a lease, purchase, public launch, or operational change.

Route missing market evidence to `$restauranteur-competitors`, costing to `$restauranteur-cfo`, service feasibility to `$restauranteur-ops`, and real trials to `$restauranteur-launch`.
Use `$restauranteur-consumer` only when simulated objections would help design a test.

## Outputs

`restauranteur/idea.md`, `restauranteur/board/brief.md`, three lens memos, and `restauranteur/board.md`.
Report the recommendation and the next decision in plain language.
