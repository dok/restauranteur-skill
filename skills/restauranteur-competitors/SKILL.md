---
name: restauranteur-competitors
description: Research local food and beverage competitors by catchment, guest occasion, menu, price and service experience. Use to assess a restaurant site, café concept, bar, catering offer or menu positioning gap.
---

# Restauranteur competitors

Read `restauranteur/idea.md` for the location, guest, occasion, service format and core offer.
If the location or trading area is unknown, ask before claiming local competition or foot traffic.
Define a useful catchment by walking time, parking, transit or delivery radius, not an arbitrary citywide list.
For catering, wholesale or packaged food, define the buying channel and delivery territory instead.

## Build a current comparison

Find direct alternatives, nearby venues serving the same occasion and substitutes such as home cooking, office coffee or grocery prepared meals.
Include chains, independents, food halls and delivery kitchens when they compete for the same guest decision.
Use current public sources, preferably official menus and ordering pages, with dates and direct links.
Do not invent ratings, footfall, queue times, revenue or venue capacity from photographs.
Separate an observed fact, a review allegation and your interpretation.

Write `restauranteur/competitors.csv` with:

`name,type,url,location_or_channel,occasion,daypart,service_format,comparable_item,portion,price,currency,tax_and_fees,price_channel,menu_source,opening_hours,source_date`

Leave unknown values explicitly unknown rather than zero.
Capture the guest's complete choice: portion and add-ons, dietary choices, opening hours, seating, order-ahead, pickup and delivery friction.
Verify accessibility or dietary claims through the venue's current information; do not infer them.

## Assess experience and the gap

Read a balanced sample of recent reviews for the most relevant venues.
Record the date range, sample size and recurring themes around consistency, speed, hospitality, value, cleanliness, availability and seating.
Use brief linked quotes where useful, never as testimonials for the user's venue.
Review counts and complaints are biased samples, not measured defect rates.

Write `restauranteur/competitors.md` with a comparable-price table, a map of two guest-relevant attributes, and the most plausible unmet occasion.
A gap must be commercially meaningful, within the operator's capabilities and consistent with prep, service and cost constraints.
Describe how a nearby competitor could respond, and what evidence would disprove the gap.
If no supported gap emerges, say so.
Route menu economics to `$restauranteur-pricing`, guest hypotheses to `$restauranteur-consumer`, and site/service feasibility to `$restauranteur-ops`.
