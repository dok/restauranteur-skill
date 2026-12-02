# Source and adaptation

This package was adapted from the 11 `founder-*` skills installed in the owner's Codex skill directory.
The initial snapshot includes the board lenses, guest-panel utility, pricing utility, unit-economics utility, plan compiler, and their examples.
`source-manifest.json` records the relative source filenames and SHA-256 hashes before adaptation.

The adaptation changes the namespace to `restauranteur`, specializes the workflow for food and beverage businesses, updates host-specific instructions, and revises the financial and simulation assumptions.
It also adds a coordinating skill and repository validation and installation helpers.

The upstream source is [Jake Schincariol's founder-skill](https://github.com/Jakeschincariol/founder-skill), distributed under the MIT license.
All 19 source hashes in `source-manifest.json` match the files under `skills/` at upstream commit `fd9385b0cfe1b96bebce3898fbd506d73eff5a9d`.
The upstream copyright and permission notice is preserved in [LICENSE](LICENSE).
The Restauranteur adaptation is maintained by [dok](https://github.com/dok).

`scripts/package.py --sync` copies the license and this attribution into each skill so installations that copy only skill folders retain the notices.
Those per-skill copies and the Claude plugin manifests are generated files; edit their root sources and regenerate them.
