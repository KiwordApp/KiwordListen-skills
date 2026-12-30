# Kiword Listen Skills

Official skill catalog for Kiword Listen. Skills use the existing Kiword Listen
MCP tools to help AI agents work with meeting and lecture recordings.

- [Kiword Listen product page](https://www.kiword.app/listen): features, comparison, and FAQ.
- [Setup and MCP guide](https://www.kiword.app/support/kiword-listen): connect Claude Desktop, Claude Code, Codex, or WorkBuddy.
- [Kiword Listen application repository](https://github.com/KiwordApp/KiwordListen): source code and Windows builds.

## Install

Every skill needs [Kiword Listen](https://www.kiword.app/listen) (Windows 10/11) and its local MCP server. When the app or its MCP connection is missing, each skill tells the agent how to install Kiword Listen and connect the server instead of guessing meeting content.

Skills that read meetings start with a read-only preflight check, `node scripts/check-listen.mjs`, before their own steps. It prints one JSON object whose `status` is `ready`, `app_missing`, `db_missing`, `schema_old`, or `unsupported_platform`, and the skill tells the agent what to do for each; the same states come from the MCP `get_app_status` tool when Node.js is not available.

Claude Code plugin marketplace:

```text
/plugin marketplace add KiwordApp/KiwordListen-skills
/plugin install kiword-listen@kiword-listen-skills
```

`npx skills` CLI:

```bash
npx skills add KiwordApp/KiwordListen-skills
```

GitHub CLI:

```bash
gh skill install KiwordApp/KiwordListen-skills --all
```

In the app: open Kiword Listen, then **Skill → Browse** to install a skill in one click.

See [the catalog guide](skill-catalog/README.md) for the folder format,
validation, versioning, and release process. Skill catalog releases are
published independently from the Kiword Listen application.

## Contributing

Contributions that improve existing skills or add useful workflows are welcome. Please open a pull request against `main` and follow these requirements:

1. Put each skill in its own directory under `skill-catalog/skills/`. Include `metadata.json`, `SKILL.md`, and any supporting files. The directory name, metadata `id`, and `SKILL.md` frontmatter `name` must match and use lowercase letters, numbers, and hyphens.
2. Provide a description in both metadata and `SKILL.md` frontmatter. Set a valid semantic version, category, group, supported agents, and MCP tool list in the metadata. Use an existing skill as a reference.
3. Increment the skill's version whenever its contents change. Write skills, scripts, and code comments in English.
4. Validate and package the catalog locally before submitting:

   ```bash
   python skill-catalog/build.py --repository KiwordApp/KiwordListen-skills --tag skills-test --output <directory>
   ```

5. Describe the workflow and the changes in your pull request. Keep instructions grounded in the available MCP tools and avoid inventing facts from recordings.

Pull requests targeting `main` are validated without publishing. Changes to the catalog or workflow merged into `main` trigger validation and a GitHub Release; direct pushes and tag pushes do not publish releases. See the [catalog guide](skill-catalog/README.md) for details.

## License

This project is licensed under the [MIT License](LICENSE).
