# Restauranteur Skill

A private food and beverage adaptation of the founder skill pack for restaurants, cafés, bars, bakeries, food trucks, pop-ups, and catering businesses.
It supports new concepts and existing operators, from guest demand and menu pricing through staffing, operations, opening, and a compiled business plan.

## Use

Open this repository as a workspace and ask:

```text
Use $restauranteur to pressure-test a neighborhood café before I sign a lease.
Use $restauranteur-cfo to explain why our lunch service is busy but unprofitable.
Use $restauranteur-ops to prepare a repeatable opening and closing routine.
```

`skills/` contains the canonical skill sources.
`.agents/skills` points to that directory for workspace discovery.
To use the full pack from other projects, install it with:

```bash
python3 scripts/install.py --install
```

The installer links all 12 skills into `~/.codex/skills` (or `$CODEX_HOME/skills`), refuses conflicting files, and succeeds without changes when already installed.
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

## Development

```bash
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
```

See [NOTICE.md](NOTICE.md) and [source-manifest.json](source-manifest.json) for the copied founder snapshot and adaptation provenance.
