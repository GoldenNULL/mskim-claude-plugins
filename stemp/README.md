# stemp

적은 token으로 돌아가는, 증거 우선 코딩 워크플로 플러그인입니다.

## 설치

```shell
/plugin install stemp --marketplace HomebodyDevil/mskim-claude-plugins
```

터미널에서는 `claude plugin marketplace add HomebodyDevil/mskim-claude-plugins` 후 `claude plugin install stemp@mskim-claude-plugins --scope user`로 설치합니다.

## 영감과 출처

이 플러그인은 다음 세 프로젝트의 개념을 참고했습니다. 세 프로젝트는 subagent를 많이 띄우고, 병렬로 시도하고, 여러 모델로 리뷰하는 방식이라 token을 많이 씁니다. stemp는 같은 원칙을 일반 구독 환경에서도 쓸 수 있게 다시 짠 것입니다.

- [pstack](https://github.com/cursor/plugins/tree/main/pstack) — Lauren Tan (poteto). 검증 가능한 작은 단위, 독립 리뷰 gate, 교훈을 구조로 옮기기
- [gstack](https://github.com/garrytan/gstack) — Garry Tan. 역할별 단계, 파일로 넘기는 산출물, 같은 모델과 비교해 지는 것은 삭제
- [superpowers](https://github.com/obra/superpowers) — Jesse Vincent (obra). 추측보다 절차, 완료 전에 증거, 실패하는 테스트 먼저

코드나 문서를 복사하지 않았고, 개념만 가져왔습니다.

## 원칙

1. 완료라고 말하기 전에 증거로 확인한다.
2. 추측 대신 절차를 따른다.
3. 처음부터 만드는 게 아니라면 기존 코드의 패턴을 따른다. 작업하려는 것과 비슷한 기존 예(DB 포함)를 먼저 찾는다.
4. 설명할 때는 키워드를 늘어놓지 않고, 상황이 어떻게 나왔는지 맥락과 함께 설명한다.
5. 판정은 결정적 검사가 하고, 모델은 조언만 한다.

## skill

| skill | 사용법 | 설명 |
|---|---|---|
| `do` | `/stemp:do [작업 내용/문서 경로] [commit] [type=...] [vendors=...]` | 버그 수정·리팩터링·기능 추가·migration을 작은 단위로 쪼개 수행한다. 단위마다 결정적 검사(L0 format·lint·타입, L1 테스트·스모크)로 판정하고, 의도한 동작 차이를 미리 선언하며, 검사 파일을 고쳐서 통과시키지 않는다. `commit`을 주면 검증된 단위마다 commit한다(push는 하지 않음). 끝에 다른 벤더 모델(Codex 등)의 리뷰를 한 번 받을 수 있다 |
| `until` | `/stemp:until [목표/조건]` | "~할 때까지" 반복할 루프를 설계한다. 판정 수단, 한 바퀴의 행동, 상태 기록, 예산, 정체 감지, 안전 한계, 주기, 비용을 정하고 바로 붙여 넣을 실행 prompt를 준다. 목표가 모호하면 맥락을 담은 질문으로 명확히 한다. 설계만 하고, 허락 없이 실행하지 않는다 |

두 skill 모두 직접 호출할 때만 실행됩니다.

## 검증 단계

| 단계 | 무엇이 | 언제 | token 비용 |
|---|---|---|---|
| L0 | format, lint, 타입 검사 | 파일을 고칠 때마다 | 실패할 때만 |
| L1 | 영향받는 테스트, 스모크 테스트 | 단위가 끝날 때. 통과할 때까지 최대 3회 | 낮음 |
| L2 | 다른 벤더 모델 리뷰 1회 | 작업 끝에. 검사가 못 보는 것만 | 별도 구독 |
| L3 | 사람 | 동작과 사용감 | 0 |

L0은 hook이 아니라 skill이 직접 실행합니다. hook은 모든 세션에서 항상 돌기 때문입니다.

## 설정 (`.claude/stemp.json`)

프로젝트 루트의 `.claude/stemp.json`에 검사 명령과 보호 파일을 적어 두면, 매번 찾지 않습니다. `do`가 처음 실행될 때 찾아서 저장할지 물어봅니다.

```json
{
  "checks": { "lint": "npm run lint", "types": "npx tsc --noEmit", "test": "npm test", "smoke": "npm run smoke" },
  "protected": ["test/**", "**/*.snap", ".eslintrc*", ".github/workflows/**"],
  "vendors": { "codex": { "model": "", "effort": "high" } }
}
```

벤더 설정은 `~/.claude/stemp.json`(전역)에도 둘 수 있고, 기본값은 `skills/do/references/default-config.json`에 있습니다. 코드를 외부로 보내면 안 되는 프로젝트는 `"vendors": {}` 또는 `vendors=none`으로 끕니다.
