# Playbook: feature

- **Invariant**: existing behavior stays as it was; only the new behavior is added.
- **Stop signal**: new acceptance checks pass and the baseline shows no new failures.
- **Human checkpoint**: the spec — what exactly the feature must do — when the task leaves it open.

## First

1. **Pin the spec.** Write the behavior as a few concrete examples (input → expected result, including one edge case and one error case). Where the task is silent and the examples would differ, ask (SKILL.md §4); otherwise take the reading most consistent with the existing code and state it.
2. **Decide data shape and interface** before code: types, function signatures, file or table layout. Take them from the reference pattern — the existing sibling feature — unless there is a reason not to.

## How

- Write the acceptance checks from the examples and see them fail first.
- Prefer adding beside existing code over rewriting it: a new module or function that follows the sibling's structure and is registered the same way (route table, exporter map, DI container, menu, migration list).
- If the feature needs existing code reshaped first, do that as a separate refactoring unit before the feature unit.

## Don't

- Add behavior the spec does not ask for (extra formats, options, settings). Note ideas in the discovery list.

## Closing

- Check the feature's effect on defaults and config, saved data and its old versions, UI or output that lists the siblings (menus, help text, docs), and permissions.
- Say what a human should try by hand.
