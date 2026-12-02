# Restauranteur skill development

Maintain the canonical skill sources in `skills/`.
`.agents/skills` is a discovery link, not a second implementation.
Business research, customer records, invoices, credentials, and generated business plans do not belong in this repository.

Keep instructions specific to food and beverage owner decisions, with each Markdown sentence on its own line.
Use plain dashes rather than em dashes.
Preserve standalone skill use and sibling references across the full pack.
Use host-neutral tool instructions and the concurrency actually available.

Label simulations, estimates, calculations, and observed results separately.
Do not use simulated guest responses as evidence of demand or to certify profitability.
Keep financial units consistent, account for capacity and owner labor, and reject invalid inputs instead of silently assuming zero cost.
Resolve jurisdiction-specific operating requirements from current official sources when using the skills.

Run `python3 scripts/validate.py` and `python3 -m unittest discover -s tests -v` after changes.
Exercise changed command-line flows with fictional fixtures in temporary directories.
Do not manually edit generated reports or metadata; regenerate metadata with the skill creator helper when available.
