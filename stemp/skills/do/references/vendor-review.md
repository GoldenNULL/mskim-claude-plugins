# Cross-vendor review

A model from another vendor shares fewer of your assumptions than another Claude would, and it runs on the user's separate subscription instead of this session's budget. Use it as an **advisor at fixed gates**, never as the judge: its findings count only after a check reproduces them.

## Gates (call only here)

| Gate | When | Ask |
|---|---|---|
| `final` | after the last unit, change larger than one small reversible unit | Does the diff match the plan's declared differences and watch list? What can the checks not see: wrong reading of the spec, missing cases, broken contracts, data or state that is left inconsistent? |
| `irreversible` | right before the first irreversible unit | Is anything missing from the impact list or the way back? |
| `stuck` | a unit hit its fix-round cap | Here is the premise I relied on and the evidence against it. Is the premise wrong? |
| `design` | only when the user asks to compare designs | Which option fits this codebase better, and why? |

Never call it for L0/L1 checks, for a single small reversible unit, or for a question a check can answer. Respect `max_vendor_calls_per_task` (default 3).

## Configuration

Merge per key, later wins: `${CLAUDE_SKILL_DIR}/references/default-config.json` → `~/.claude/stemp.json` (user) → `.claude/stemp.json` (project; the same file that holds `checks`). Then apply `vendors=` from the arguments.

- The project file comes from the repository. If it sets `command`, `model_flag`, `effort_flag` or `project_config_dir`, or enables a vendor the earlier files disable, show those values and ask before using them; if you cannot ask, ignore those keys and say so.
- Substitute `model`/`effort` only if they match `^[A-Za-z0-9._:/-]+$`, and `timeout_sec` only if it is a positive integer.
- Check that the vendor's CLI resolves (`command -v codex`). Not installed or not logged in → the gate is recorded as failed, the work continues.
- If the project has the vendor's `project_config_dir` (`.codex/`, `.gemini/`), it can start MCP servers or hooks from the repository: ask before running that vendor; if you cannot ask, skip it and say why.
- The code is read by the vendor's service. If the user or project config says code must not leave the machine (`"vendors": {}` or `vendors=none`), do not call any vendor.

## Running a gate

1. Make a work directory outside the project (the session scratchpad if there is one). Write the prompt to `<workdir>/<gate>.prompt.md`:
   ```markdown
   You are reviewing a change in the repository at {repo}. Read files there as needed; do not modify anything.
   Task the user asked for: <one paragraph>
   Plan: <units with their declared differences and watch list, or the plan file path>
   Diff: <path to a diff file you wrote with `git diff <base>` into the work directory>
   Checks already run: <command → exit code, one per line>
   Question: <the gate's question, made specific to this change>
   Report only what the checks above cannot already decide. For each finding give the location (file:line), a concrete scenario, the evidence in the code, and how to reproduce it. If you find nothing, say so with what you checked.
   ```
   Send pointers, not summaries: the vendor reads the repository itself, which costs this session nothing and keeps your assumptions out of its view.
2. Fill the command placeholders: `{prompt}`, `{out}` (`<workdir>/<gate>.out`), `{schema}` (`${CLAUDE_SKILL_DIR}/references/finding.schema.json`), `{repo}` (project root), `{isolated}` (an empty `<workdir>/<gate>.cwd`), `{model_flag}`/`{effort_flag}` (empty when `model`/`effort` is empty). Use absolute paths, single-quoted; on Windows Git Bash convert them with `cygpath -w`, since the CLIs are native programs.
3. Run it under `timeout <timeout_sec>` (or `gtimeout`). On a transient failure retry once; if the CLI rejects `--output-schema`, retry once without it and parse the free text.

## Using the answer

- For each finding: write a check that would fail if it is real (usually a test), run it. Fails → it is real: fix it as a new unit (or report it if out of scope). Passes → record it as `미확인 (재현 안 됨)` with what you tried. Never change code on a finding you could not reproduce.
- `premise_wrong` at the `stuck` gate → re-plan the unit with the user; do not just loop again.
- Disagreement you cannot settle with a check → report both positions to the user.
- In the report, state the vendor, the gate, and the outcome of every finding. If no vendor ran for the `final` gate, put **"독립 리뷰 없음"** at the top with the reason.
