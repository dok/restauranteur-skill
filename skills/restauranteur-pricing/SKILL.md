---
name: restauranteur-pricing
description: Set menu, beverage, bundle or catering prices using portion costs, channel fees, guest research and comparable local menus. Use for price changes, menu ladders or contribution analysis in food and beverage businesses.
---

# Restauranteur pricing

Read `restauranteur/idea.md`, `restauranteur/competitors.md`, `restauranteur/numbers.json` and any actual sales or guest research.
Define the unit, portion, currency and tax treatment before comparing prices.
A drink price, an average order and an average guest cover are different units.
Use the [COGS skill](../restauranteur-cogs/SKILL.md) when portion costs or purchase evidence are missing, stale, or disputed.
Read `restauranteur/cogs.md` and its source ledger before reusing CafeTally costs; preserve the variation, recipe version, cost date, and completeness status.
Do not use a partial cost estimate to claim a complete margin or a safe minimum price.

## Compare guest value and contribution

Compare current menus from official venue or ordering pages, recording source date, portion, inclusions, modifiers, dine-in versus delivery pricing, mandatory fees and taxes.
Do not compare a delivery markup with an in-store price without showing the difference.
Mark inaccessible or undated prices as unverified.

Build the portion cost from purchase quantities, usable recipe yields, batch size, spoilage and packaging.
Count delivery commissions, payment charges, discount funding and likely refunds by channel.
Use the CFO model for the weighted average unit or order, and retain an item-level costing worksheet with units and sources.
A beverage add-on or bundle must account for attachment rate, cannibalization, station capacity and extra service time.
Do not improve margin on paper by excluding owner labor or shifting fixed labor into a percentage that falls unrealistically during quiet periods.

Run the CFO script at candidate prices using its documented schema and `--price` option.
Show contribution per item or check, contribution percentage and break-even at a realistic mix; label the weighted-average assumption.
Do not infer a recommended price from food cost percentage alone.

## Optional price sensitivity

Use [van_westendorp.py](van_westendorp.py) when four ordered price answers exist for the same offer and unit.
Resolve the script to its actual absolute path.
Survey CSV columns are `too_cheap,cheap,expensive,too_expensive`.
Panel directories contain the answer JSON files from `$restauranteur-consumer`.

```bash
python3 /absolute/path/to/restauranteur-pricing/van_westendorp.py restauranteur/panel/runs/v1/answers --source-kind simulated --currency USD --price 6.50 --out restauranteur/pricing-curve.md
python3 /absolute/path/to/restauranteur-pricing/van_westendorp.py guest-survey.csv --source-kind survey --currency USD --out restauranteur/pricing-curve.md
```

The script reports the four conventional intersections and drops invalid responses explicitly.
The descriptive range is neither a sales forecast nor proof of willingness to pay, even for surveys.
Synthetic answers only suggest hypotheses to test.
Do not manufacture a range if there are too few complete answers or no identifiable intersection.

## Recommend a bounded test

Write `restauranteur/pricing.md` with the recommended menu price, evidence, cost coverage, channel-specific economics and alternatives.
Use a clear size or bundle ladder only where the kitchen can deliver it consistently.
Cost any introductory offer, expiry and redemption limits; avoid fake reference prices or discounts.
Plan a limited real test that observes paid orders, mix, contribution, preparation time and repeat visits rather than comparing revenue alone.
Control for daypart, weather and promotions where practical, and state confounders.
Confirm current local rules before proposing tax, service-charge, alcohol or price-display practices.
If the price changes, update the agreed CFO inputs and rerun `$restauranteur-cfo`.
