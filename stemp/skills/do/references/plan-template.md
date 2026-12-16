# <task title>

> Started: <YYYY-MM-DD> · Base: <branch>@<short sha> · commit: <on|off> · Status: <planning | unit N in progress | done | stopped: reason>

## 목표
One or two sentences on what the user wants and why, in their words.

## 참고 패턴
- <file:line> — what it is and what we copy from it (structure, naming, registration, error handling). Or "없음 (<why>)".

## 검사 (baseline)
| 이름 | 명령 | baseline exit code | 이미 실패하던 항목 |
|---|---|---|---|

protected: <patterns>

## 단위
| # | 단위 | 동작 변경 | 검사 | 되돌림 | 계약 | 상태 |
|---|---|---|---|---|---|---|
| 1 | | 없음 | | 가능 | 아니오 | 대기 |

## 선언한 차이
| # | 단위 | 종류 (강제/의도/버그 수정) | 무엇이 달라지나 | 무엇으로 확인하나 |
|---|---|---|---|---|

## 감시 목록
| 항목 | 축 (직접/숨은 의존/계약/시간) | 처리 (→ 검사 이름 / → 사람 확인) |
|---|---|---|

## 발견 목록
- <where> — <what> — <why it matters> — 이번 범위: 아니오

## 기록
- <time> 단위 N: <command> → exit <code>; <one-line note>
