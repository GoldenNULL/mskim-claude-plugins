# Impact prediction

Goal: before changing anything, list what the change could affect beyond the lines you edit, so that each item becomes a check or an explicit human check — and so that, at the end, anything you did not predict stands out.

Use tools to find, the model to judge: run searches and read only the hits; do not read whole modules to "get a feel".

## The four axes

1. **Direct dependents** — callers, importers, subclasses, overrides, tests of the code you change. Use a code-graph tool if the project has one (e.g., `codegraph impact <symbol>` / `callers`); otherwise grep for the symbol and its string forms.
2. **Hidden dependents** — links a call graph does not show:
   - reflection, `getattr`/`send`/dynamic import, string-based lookup, DI registration by name;
   - serialized references: Unity scenes/prefabs/ScriptableObjects/UnityEvents (`.unity`, `.prefab`, `.asset`, `.meta` GUIDs), Godot `.tscn`/`.tres` files and signal connections stored by method name, other editor-saved assets;
   - config keys, environment variables, feature flags, templates, localization keys;
   - database: queries built from column or table names in strings, views, triggers, stored procedures, ORM mappings, seed and fixture data.
   Grep non-code files too.
3. **External contracts** — anything outside this codebase that reads or writes what you change: saved data and old save files, files on disk, public API and response shapes, DB schema used by other services or reports, CLI flags, plugin/mod interfaces, network messages.
4. **Effects that appear later** — things no immediate test shows:
   - data written now and read by a later version (or an older one during rollback);
   - caches, accumulated state, counters, in-game economies that drift over time;
   - behavior at larger sizes (more rows, more entities, longer sessions);
   - the window during a deploy when old and new versions run together.

Scale it: a small reversible unit needs axis 1 only; anything touching a contract or irreversible needs all four.

## Output: the watch list

For each item write one row in the plan's 감시 목록: what it is, which axis, and how it will be handled:
- **→ check**: turn it into a deterministic check and add it to the unit (e.g., "loads a v1 save file fixture", "row count of `orders` unchanged", "scene X still loads headless with no errors");
- **→ 사람 확인**: only when no check can judge it; say exactly what to try.

At the end (SKILL.md §7), compare the changed files and touched contracts with this list. Report anything unpredicted.
