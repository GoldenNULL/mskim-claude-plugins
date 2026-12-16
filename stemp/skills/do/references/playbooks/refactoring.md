# Playbook: refactoring

- **Invariant**: no externally visible behavior changes — outputs, errors, side effects, saved data, public API, performance in the same order.
- **Stop signal**: the existing checks pass after every step, against the same baseline.
- **Human checkpoint**: rarely needed; only when the refactoring turns out to touch a contract (then it is no longer just a refactoring — split that part out).

## First

1. Check that the code you will move is covered. If tests do not reach it, write **characterization tests** that pin what it does today (including odd behavior) and see them pass before any change. They are the check for every later step.
2. Find everything that reaches the code by name, including what a call graph misses: reflection, string lookups, dependency-injection registration, serialized references (scene, prefab and asset files, signal connections stored by name), config keys, templates, DB queries built from names.

## How

- Small steps. One mechanical change per step (move, rename, extract, inline), checks after each.
- Subtraction before reshaping: delete dead code first, then restructure what is left.
- A rename that must update test code is allowed only as a declared, mechanical rename.

## Don't

- Mix in behavior changes, even small improvements.
- Fix bugs you find on the way — put them in the discovery list; a fix would change behavior and blur what the checks prove.
- Edit test expectations.

## Closing

- Confirm performance did not regress where it matters (run the existing benchmark if there is one; otherwise note that it was not measured).
- Search for leftover references to old names in non-code files.
