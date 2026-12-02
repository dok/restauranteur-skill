# Restauranteur

13 agent skills to help restaurant and café owners cost menus, set prices, calculate break-even, plan staffing, and prepare an opening.
Use the pack for restaurants, cafés, bars, bakeries, food trucks, pop-ups, and catering businesses, whether you are testing a concept or improving an operating venue.
Adapted from [Jake Schincariol's founder-skill](https://github.com/Jakeschincariol/founder-skill), with food and beverage workflows, explicit financial assumptions, and optional CafeTally integration.

## Install

Install the complete pack with the [Skills CLI](https://skills.sh/docs):

```bash
npx skills add dok/restauranteur-skill --skill '*'
```

Select your agent when prompted.
Keep all 13 skills together so the coordinating skill and companion links resolve.
The current Skills CLI requires Node.js 22.20 or newer and npm; the bundled calculators use Python 3 and its standard library.
The Skills CLI sends install telemetry by default; see its [telemetry documentation](https://skills.sh/docs/cli).

For Claude Code's plugin installer:

```text
/plugin marketplace add dok/restauranteur-skill
/plugin install restauranteur@dok-restauranteur
```

This repository marketplace is separate from an approved listing in Anthropic's directory.

## Try it

In Codex, ask:

```text
Use $restauranteur to pressure-test a neighborhood café before I sign a lease.
Use $restauranteur-cfo to explain why our lunch service is busy but unprofitable.
Use $restauranteur-cogs with CafeTally to audit recipe costs and missing purchase evidence.
Use $restauranteur-ops to prepare a repeatable opening and closing routine.
```

For a Claude Code plugin installation, invoke `/restauranteur:restauranteur` or a companion such as `/restauranteur:restauranteur-cfo`.
In other compatible agents, ask for the skill by name using that host's invocation syntax.

## A reproducible café example

From a clone of this repository, run:

```bash
python3 skills/restauranteur-cfo/unit_economics.py skills/restauranteur-cfo/example.json
```

The included fixture uses fictional USD assumptions, not observed business results or supplier quotes.
It models a $12.50 guest check, $4.1875 in variable costs per check, $25,000 in monthly fixed costs including owner replacement pay, and 26 open days.
The calculated contribution is $8.3125 per check, and daily break-even rounds up to 116 checks against an assumed capacity of 220.
The report also shows the opening ramp, startup funding gap, and price, volume, and cost sensitivities.
Replace the inputs with your own evidence before making a business decision.

## Local development install

Open a clone of this repository as a workspace to use the skills without a separate installation.
`skills/` contains the canonical skill sources.
`.agents/skills` points to that directory for workspace discovery.
To use the full pack from other projects, install it with:

```bash
python3 scripts/install.py --install
```

The installer links all 13 skills into `~/.codex/skills` (or `$CODEX_HOME/skills`), refuses conflicting files, and succeeds without changes when already installed.
Keep this checkout in place while using those links.
Use `--dest /absolute/path/to/skills` to choose a different installation directory.
The destination must be writable in your environment.
Run the command without `--install` to inspect installation status first.

## Skills

| Skill | Purpose |
| --- | --- |
| `restauranteur` | Shared brief and routing across the pack |
| `restauranteur-board` | Independent review of demand, economics, and hospitality |
| `restauranteur-competitors` | Local catchment, comparable menus, and guest alternatives |
| `restauranteur-consumer` | Simulated guest objections and questions for real tests |
| `restauranteur-cogs` | Recipe costs, purchase evidence, and period COGS with CafeTally |
| `restauranteur-pricing` | Menu price hypotheses checked against costs and alternatives |
| `restauranteur-offer` | Deliverable menu bundles and guest promises |
| `restauranteur-cfo` | Contribution, labor, break-even, capacity, and projected results |
| `restauranteur-marketing` | Local acquisition and retention experiments |
| `restauranteur-brand` | Naming, voice, signage, packaging, and menu identity |
| `restauranteur-ops` | Suppliers, prep, staffing, service, safety, and routines |
| `restauranteur-launch` | Paid pilot, opening dependencies, and service rollout |
| `restauranteur-plan` | Evidence-based plan with calculated financial checks |

Each skill can run on its own.
Business artifacts belong in `restauranteur/` inside the owner's project, separate from the reusable skill source.
Scripts need Python 3 and its standard library; live research and simulations use the host agent's available tools.
Simulated guests produce hypotheses, not measured conversion or proof of demand.
Financial outputs are projections from explicit inputs, and opening readiness is assessed separately.

## CafeTally integration

The [COGS skill](skills/restauranteur-cogs/SKILL.md) uses connected CafeTally tools for product recipes, ingredient costs, receipt linkage, and authorized period audits.
It preserves CafeTally's calculations, source dates, accounting basis, and incomplete-data warnings instead of treating missing costs as zero.
Connect CafeTally in the host application to use live store data; finance reports also require the access and verification reported by CafeTally.
Without the connector, the skill can work from user-provided recipes, invoices, inventory counts, and sales exports with their limitations stated.
Keep store data and generated reports in the owner's business workspace, outside this public skill-source repository.

## Development

```bash
python3 scripts/package.py --sync
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
python3 scripts/package.py --out /tmp/restauranteur-release
```

`plugin.json` is the canonical distribution metadata for the skills-only plugin.
The package helper generates Claude metadata and per-skill license notices, then creates a reproducible ZIP containing the skills, assets, and attribution.
It excludes workspace settings, Git history, tests, caches, and ignored dotfiles.
After changing metadata or attribution, regenerate with `--sync` before validation.
Do not manually edit generated manifests or per-skill notices.

Submit the ZIP through the [OpenAI plugin portal](https://platform.openai.com/plugins), following the [submission guide](https://developers.openai.com/plugins/deploy/submission).
Submit the GitHub plugin through [Anthropic's developer portal](https://claude.ai/directory/manage), following its [publishing guide](https://code.claude.com/docs/en/plugins/publish).
Packaging and local checks do not establish directory approval.

## License and attribution

Distributed under the [MIT license](LICENSE).
See [NOTICE.md](NOTICE.md) and [source-manifest.json](source-manifest.json) for the verified upstream snapshot and adaptation provenance.
