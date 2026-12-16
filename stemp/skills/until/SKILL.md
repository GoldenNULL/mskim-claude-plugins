---
name: until
description: Designs a loop for reaching a goal or condition ("keep going until the tests pass", "optimize until loading is fast", "migrate all 200 files", "watch CI until it is green"). Turns an abstract goal into a concrete loop spec — goal, deterministic judge, per-iteration action, state file, budget, stall rule, escalation, safety limits, cadence, and expected cost — and a paste-ready prompt to run it (for /loop or /stemp:do). Asks clarifying questions with context when the goal is vague. Designs only; starts nothing without the user's yes.
argument-hint: "[goal or condition to loop toward]"
disable-model-invocation: true
---

# Until: design the loop before running it

Input: $ARGUMENTS

## Why this skill exists

"Keep going until it's done" is the most expensive instruction a user can give an agent: without a judge, the loop decides for itself when it is done; without a budget or a stall rule, it keeps spending after progress has stopped; and without a state file, a long loop forgets what it already tried. The cost of a loop is set by **what judges each iteration**: a command's exit code costs almost nothing per round, a model reading the code costs a lot. So the job here is to turn the user's goal into a loop whose judge is as deterministic as possible, whose end is defined, and whose cost the user knows before starting.

Follow these principles throughout:
- **Evidence before "done"**: the loop ends on a check's result, not on the agent's opinion.
- **Procedure over guessing**: find facts in the repository before asking; state every assumption you make.
- **Existing patterns first**: use the project's own commands, scripts and benchmarks as judges before inventing new ones.
- **Explain with context**: questions and the final explanation say what you saw, why it matters, and what depends on it — not a list of keywords.

## 1. Look before asking

Read what the project already offers for judging the goal: test/lint/build commands (package scripts, Makefile, CI files), existing benchmarks or profiling scripts, `.claude/stemp.json` `checks`, the size of the job (how many files, items, tests fail now). Run cheap read-only commands to get today's numbers when that helps (e.g., the current failing-test count). These facts make the questions concrete and often answer them.

## 2. Classify the loop

| Kind | Example goals | Natural judge | Main risk |
|---|---|---|---|
| **converge** | tests/lint/build pass, type errors gone | exit code, failure count | gaming the check (editing tests or config) |
| **optimize** | load time under 2 s, memory down, a balance number on target | a measured number vs. a target | measurement noise; endless tiny gains |
| **batch** | migrate 200 files, fix every warning of a kind, process a list | remaining items = 0 | one bad item blocking the rest; huge diffs |
| **wait/watch** | CI green, deploy finished, PR reviewed | external status | polling too often; acting on stale state |
| **search** | find what reproduces a bug, find the commit that broke it | reproduction succeeds | repeating the same attempts |

A goal can combine kinds (e.g., batch with a converge check per item); design each part.

## 3. Fill in the spec

| Element | What to decide | Defaults when the user has no preference |
|---|---|---|
| **Goal** | the end state in one sentence | — |
| **Judge** | the command or measurement that says "reached", and its rung on the ladder below | the project's existing check |
| **Per iteration** | what one round does, and what it must not do | converge: fix one failure; batch: one item; optimize: one hypothesis |
| **State file** | what to record each round so a resumed or compacted session continues | `.stemp/loops/<topic>.md`: round, action, judge result, next idea |
| **Budget** | max rounds (and time, vendor calls) | converge 8, optimize 8, batch = item count + 10%, search 10 |
| **Stall rule** | when "no progress" stops the loop, as a number | the judged number has not improved for 2 rounds |
| **Escalation** | what to do when budget or stall hits | write down the premise and the evidence against it; optionally one other-vendor opinion; hand to the user |
| **Safety** | what the loop never does | no push, deploy, data deletion, or editing tests/check config (`protected`) to pass |
| **Cadence** | back-to-back or spaced | immediate for local work; for wait/watch, match how fast the external state changes (a CI that takes 8 minutes gets one check at ~8 minutes, not one every minute) |
| **Cost** | per round and worst case | say whether each round is "command only" or "model judgment", and multiply by the budget |

**Judge ladder** — take the highest rung available and say which you took:
1. exit code of an existing check,
2. a new check you write and see fail before the loop starts,
3. a scripted measurement compared with a threshold — for timing or other noisy numbers, measure several times and use the median, with a margin so noise does not count as progress,
4. model judgment — only when nothing above can judge the goal; label it, keep the budget small (2–3 rounds), and end with a human look,
5. a human.

If the goal is subjective ("until the code is clean", "until the game feels good"), first try to turn it into a check: a lint rule, a complexity threshold, a metric, a playtest checklist with yes/no items. Offer that conversion to the user; only if it is impossible, fall back to rung 4.

## 4. Clarify with context

Ask only what changes the loop's judge, budget, stall rule or safety, at most 3 questions, with `AskUserQuestion` if available. The question window may hide everything you wrote before it, so each question must stand on its own:

1. **What you observed** that raised the question (the user's words, a fact from the repository),
2. **Why it matters** — what goes wrong or what changes in the loop depending on the answer,
3. **Options** with what each leads to, and **your recommendation** first.

Not this: "목표 시간은? 측정 방법은? 최대 반복 횟수는?"

But this: "'빨라질 때까지'에는 멈출 기준이 없어서, 이대로 돌리면 개선 폭이 거의 없어져도 루프가 계속 사용량을 씁니다. 저장소에는 로딩 시간을 재는 코드가 아직 없습니다. 그래서 무엇을 잴지부터 정해야 합니다. 첫 씬이 뜰 때까지의 시간을 헤드리스 실행으로 5번 재서 중앙값을 쓰는 방법을 권합니다. 현재 값을 먼저 잰 뒤 '30% 단축 또는 8회 시도 중 먼저 오는 쪽'에서 멈추는 것을 기본값으로 제안합니다."

If you cannot ask, use the defaults, and list each assumption in the output with the reason it was chosen and how to change it.

## 5. Output

Answer in the user's language.

1. **루프 설명** — a short paragraph: what the loop does, how it knows it is done, and why that judge was chosen (with context, not keywords).
2. **루프 명세** — the §3 table filled in, with the judge's ladder rung.
3. **비용 예상** — per round and worst case, and what would make it cheaper.
4. **전제** — assumptions you made, each with why and how to change it.
5. **실행 prompt** — paste-ready, in a code block. It must contain the goal, the judge command, the per-iteration action and its limits, the state file and what to write in it, the budget, the stall rule, the escalation, and the safety limits, so that a fresh session can run it without this conversation. Shape it for where it will run:
   - in the current session or a new one: the prompt as is;
   - with Claude Code's `/loop`: `/loop <prompt>` for self-paced local work, or `/loop <interval> <prompt>` for wait/watch, with the interval from the cadence;
   - when each round is a code change that deserves stemp's unit discipline: have the prompt call `/stemp:do` for the change.
6. **검사 스크립트** — only if the judge needs one that does not exist yet (e.g., a timing script). Give it in full, and say where to save it. Do not save it yourself unless the user asks.

Finally, ask once whether to start the loop now. Start nothing — no loop, no file writes — without a yes. If you cannot ask, do not start.
