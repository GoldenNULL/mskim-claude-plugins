# Playbook: bug fix

- **Invariant**: every behavior other than the bug stays the same.
- **Stop signal**: a reproduction check that failed before the fix passes after it, and the baseline shows no new failures.
- **Human checkpoint**: whether the root cause is the right one, when it is not proven by the reproduction.

## First

1. **Reproduce.** Turn the report into a check that fails for the reported reason: a unit test at the lowest level that shows the bug, or a script when a test is impractical. Run it and keep the failing output. A reproduction that passes before the fix proves nothing; rewrite it until it fails for the reported reason.
2. **Find the root cause, not the line where it shows.** Trace from the symptom back to the wrong decision, value or assumption. Find every path that reaches it: callers, other entry points, duplicated copies of the same logic elsewhere (search for the same expression or idea, not only the function name).

## How

- Fix the cause **once, in the shared code** every path goes through. Patching each caller leaves the next caller broken.
- If other code relies on the buggy behavior, that is a declared difference (kind: bug fix) for each such place.
- If duplicated copies exist, either fix them as separate units (each with its own reproduction) or list them in the discovery list — say which.

## Don't

- Hide the symptom (catch-and-ignore, clamping the output, special-casing the reported input).
- Change an existing test's expected value to make it pass. If an existing test encoded the bug, that is a declared difference and the user must hear about it.

## Closing

- Search for the same pattern elsewhere and report what you found.
- Rerun the reproduction and the full baseline.
- Commit (if allowed) the reproduction and the fix together, noting that the test failed before the fix.
