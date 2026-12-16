# Playbook: migration

Covers moving data or code to a new form: schema or data migrations, engine/framework/runtime upgrades, library replacements, file-format changes.

- **Invariant**: data and behavior are preserved, except for declared differences.
- **Stop signal**: a before/after comparison (data diff, row counts, checksums, output snapshots) shows exactly the declared differences and nothing else.
- **Human checkpoint**: immediately before every irreversible step, every time.

## First

1. **Inventory** what moves: tables and columns, files, call sites of the old API, saved-data versions in the wild. Count them; the counts are part of the comparison.
2. **Pin the "before"**: snapshots of outputs with fixed seeds and inputs, data dumps or counts, old saved files kept as fixtures.
3. **Plan the way back** for each step: a backup, a down-migration, a branch, or an explicit "cannot be undone". Test the way back on a copy when it exists.

## How

- One step at a time, each compared with the "before". Mechanical moves first, declared behavior changes after them.
- Run on a copy (test database, copied save files, a branch) before the real target.
- Keep the declared differences as an allow-list the comparison reads, not just prose — e.g., a file listing the expected changed fields or snapshot entries.
- Prefer expand → migrate → contract for schemas: add the new form, move data, remove the old form in a later step.
- Old data must still load: keep a fixture of the old format and a test that loads it.

## Don't

- Run an irreversible step (data conversion on the real target, dropping columns, deleting files) without the user's yes for that step.
- Fold improvements into the mechanical move — declare them and give them their own units.

## Closing

- Exercise the way back for real where it exists, and record the result.
- State the deploy order (code first or data first, and whether old and new versions can run side by side).
