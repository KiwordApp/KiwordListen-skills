# Kiword Skill catalog

Each directory under `skills/` contains `metadata.json`, `SKILL.md`, and any
supporting files. The folder and metadata `id` must match the Skill name in
`SKILL.md`. Skill command names and IDs must use lowercase kebab-case in the form `kw-<function>` (for example, `kw-recap`). The scene lives in metadata `category`, not in the ID. Release ZIPs are named `<id>-<version>.zip`; `catalog.json` is the catalog index. The build rejects names that violate these rules, and CI runs the build before publishing. Renaming an ID changes the command and archive name; consumers of older IDs must migrate. Change the individual version whenever its contents change.

Run `python skill-catalog/build.py --repository KiwordApp/KiwordListen-skills --tag skills-test --output <directory>` to validate and package the catalog. Pull requests targeting `main` are validated without publishing. Once a pull request changing the catalog or workflow is merged into `main`, the workflow validates it again and publishes the catalog and ZIPs as a GitHub Release with an immutable commit-based tag. Direct pushes and tag pushes do not publish releases.

Every skill with MCP tools runs `scripts/check-listen.mjs` before its own steps.
The single source is `shared/check-listen.mjs`; copy it into
`skills/<id>/scripts/check-listen.mjs` whenever it changes. `test_build.py`
fails when a copy is missing or differs from the shared file, and skills without
MCP tools must not ship the script.

The `catalog.json` schema has `schemaVersion`, `categories`, and `skills`.
Each Skill contains its metadata, a release download `url`, and a SHA-256
`sha256` of its ZIP. Consumers must verify the checksum before extraction.
The checksum detects corrupted downloads; it is not an independent signature.
