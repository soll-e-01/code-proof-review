# code-proof 스킬

이 문서는 code-proof 스킬의 구조와 세 갈래를 고르는 기준을 다룬다. 내용은 스킬의 `SKILL.md` 와 `code-proof` 저장소의 README 에서 가져왔다. 각 갈래의 절차는 [07-breeze.md](07-breeze.md) 와 [08-flight-and-cert.md](08-flight-and-cert.md) 에 있다.

## 스킬의 형식

code-proof 는 에이전트 스킬(Agent Skills) 형식을 따른다. 에이전트 스킬은 `SKILL.md` 가 들어 있는 폴더이고, Anthropic 이 2025-10-16 에 소개한 뒤 2025-12-18 에 공개 표준으로 냈다. `SKILL.md` 의 머리에는 `name` 과 `description` 이 있다. code-proof 의 `description` 은 이 스킬을 쓰는 요청의 예, 세 갈래가 하는 일을 한 단락으로 적는다. 본문의 첫 문장은 갈래를 빌드의 진행 정도가 아니라 증명하려는 주장의 종류에 따라 고르라고 한다. 모든 보고에는 갈래의 이름과 근거의 범위가 있어야 한다.

이 저장소는 `vendor/code-proof/skills/code-proof` 를 `.claude/skills/code-proof/` 로 복사해 설치했다. 스킬 버전은 0.3.0 이다.

## 세 갈래

표 6-1. 세 갈래의 쓰임과 정리가 말하는 대상

| 갈래 | 쓰임 | 정리가 말하는 대상 | 언어 | 걸리는 시간 |
|---|---|---|---|---|
| Breeze | 함수 몇 개를 빠르게 검사 | 에이전트가 작성한 인코딩과, 그 근사를 기록한 `LEDGER.md` | 아무 언어 | 몇 분 |
| Flight | 여러 함수·공유 상태·프로토콜에 걸친 성질 | 버전을 고정한 공유 의미구조로 기계적으로 번역한 코드 | 예시 의미구조와 번역기만 제공(완전하지 않음, 코드가 쓰는 부분만큼 확장) | 며칠~몇 주 |
| Cert | C 의 안전성과 후조건, 라이브러리 계약 | 추출한 C 파일에 적용한 CompCert `Csem` | Linux x86_64 의 C(`proofcert/` 가 있을 때) | 며칠~몇 주 |

## 정리가 보장하는 것

`SKILL.md` 는 커널이 검사한 정리의 대상을 갈래마다 적는다.

- Breeze: 정리는 인코딩과 그 명세에 대한 것이다. 기록 파일(`LEDGER.md`)의 항목과 원본 실행과의 대조는 인코딩과 원본의 연결을 뒷받침하지만 그 연결의 증명은 아니다.
- Flight: 정리는 번역과 고정한 의미구조에 대한 것이다. 고정한 언어 구현에 대한 테스트는 번역을 뒷받침하지만 증명하지 않는다. 둘 가운데 하나가 달라지면 관련된 근거를 다시 검사해야 한다.
- Cert: 안전성 정리는 `Csem` 에서 정의되지 않은 동작이 없음을 말하고, 명세 정리는 전조건이 성립할 때의 후조건을 말한다. 신뢰하는 것은 Lean 으로 옮긴 `Csem`, libc 명세, C 코드를 읽는 부분, 사람이 승인한 명제, SafeC 수정이다. 종료, 스택 한도, gcc 나 clang 이 만든 바이너리의 정확성, 그리고 부호 있는 정수 오버플로처럼 `Csem` 이 ISO C 와 다른 동작은 주장에 들지 않는다.

반례에도 조건이 있다. 원본 실행에서의 재현은 수정하지 않은 소스에서, 허용되는 입력으로, 적절한 관찰 방법으로 주장한 동작을 보일 때에만 버그의 확인이 된다. 증명이 없다는 것과 증명에 실패했다는 것은 모두 소스의 버그를 확인한 것이 아니다. README 는 재현된 반례가 실제 버그를 증명하지만, 증명은 인코딩(Breeze)이나 테스트한 의미구조(Flight)가 실제 코드와 일치하는 만큼만 성립한다고 적는다. README 는 또 모든 보고에 사용한 갈래, 정리의 범위, 검사하지 않은 것을 적게 하고, 그 한계 없이는 코드에 verified 나 guaranteed 라는 말을 쓰지 않게 한다.

![그림 6-1](images/lhl-structure.png)
*그림 6-1. LHL 에서 신뢰하는 것과 커널이 검사하는 것(위), 실제 코드로 가는 세 갈래(아래)*

그림 6-1 은 리뷰 논문의 그림 1 이다. 그림의 아래쪽은 세 갈래의 차이를 보인다. 코드를 Lean 으로 옮기는 일은 세 갈래 모두 Lean 밖(커널이 보지 않음)에 있다. 신뢰하는 의미구조는 Breeze 에서 LHL 의미구조, Flight 에서 LLM 이 필요한 부분만 만들고 컴파일러 적합성 시험으로 검사한 의미구조, Cert 에서 Lean 으로 옮긴 CompCert 의 C 의미구조(`Csem`)다. 명세를 정하는 쪽은 Breeze 에서 에이전트이고(사람의 승인 없음), Flight 와 Cert 에서는 사람이 승인한다.

## 갈래 고르기

표 6-2. 갈래마다 맞는 경우와 이어서 읽는 파일

| 갈래 | 맞는 경우 | 이어서 읽는 파일 |
|---|---|---|
| Breeze | 주석·docstring·테스트가 있는 순차(`wp`)나 동시성(`sc`) 함수 몇 개, 빠른 확인, 기계적 번역이 아직 없는 언어 | `breeze/BREEZE.md` |
| Flight | 함수가 많은 코드나 호출 그래프, 공유 상태·동시성·호출에 걸친 성질, 사람이 승인하고 고정할 명제 | `flight/FLIGHT.md` |
| Cert | 에이전트가 작성하거나 검사한 의미구조에 대한 근거가 아니라 `Csem` 에 대한 C 의 안전성·명세 증명이 필요한 경우 | `cert/CERT.md` |

요청에 갈래가 없으면 스킬은 갈래를 제안하고 사용자의 선택을 기다린다. 자동 모드에서도 같다. `SKILL.md` 는 갈래의 선택을 자율 실행이 시작되기 전에 하는 하나의 결정이라고 적는다. 제안할 때는 설치한 갈래 가운데 요청한 주장을 뒷받침할 수 있고 비용이 가장 작은 것을 권장한다. C 코드에 정의되지 않은 동작이 없음을 보이라는 요청은 Cert 에 해당한다. 플랫폼이나 설치 문제로 Cert 를 쓸 수 없으면 그 한계를 설명하고, Flight 와 Breeze 는 더 좁은 주장에 대해서만 제안한다.

스킬은 시작할 때 한 번, 대화형(interactive)과 자동(autonomous) 가운데 하나를 사용자가 선택하게 한다. Breeze 는 대부분 자율로 실행된다. Flight 는 성질의 승인과 의미구조 확장을 결정할 때, Cert 는 가정과 증명되지 않은 부분에서 사람의 확인을 위해 멈춘다. 갈래를 고르기 전에는 `scripts/preflight.sh` 가 필요한 도구를 검사한다.

## 모든 갈래의 규칙

`SKILL.md` 의 공통 규칙 8개 가운데 5개를 옮긴다.

- 검증은 소스 수정이나 외부 연락을 허용하지 않는다. 사용자가 요청하지 않으면 검사 대상 코드를 그대로 둔다. 수정 제안은 복사본에서만 실행해 보고, 적용하지 않았고 증명의 범위에 들지 않는다고 표시한다.
- 원본 실행에는 확인된 격리가 필요하다. 원본과의 대조와 반례의 재현은 승인된 로컬 환경에서 실행하고, 운영 중인 상태나 공유 상태에는 쓰지 않는다.
- 빌드는 코드를 실행할 수 있다. Lean 의 `#eval`, `run_cmd`, 매크로, 빌드 스크립트는 사용자 권한으로 실행된다.
- 주장은 증명의 통과 여부에 따라 바꾸지 않는다. Breeze 는 자연어 명세에 대한 에이전트의 해석을 기록하고, Flight 와 Cert 는 사람의 승인과 고정이 필요하다.
- 근거는 범위와 함께 보고한다. 모듈, 증명 대상, 빌드의 비율은 서비스 전체의 범위와 같지 않다.

## `promote` 명령

`promote <name>` 은 설치된 다음 갈래에서 다시 시작하는 명령이다. 이때 이전 갈래의 명세는 확정된 것이 아니라 초안으로 사용한다. Breeze 에서 Flight 로 갈 때는 Flight 의 1단계부터 시작하고, 실행 폴더의 명세를 `.code-proof/drafts/` 로 복사하며, 기록 파일의 under 와 divergent 항목을 Flight 의 조사 대상에 넣는다. Flight 에서 Cert 로 갈 때는 승인된 명제를 Cert 의 초안으로 복사한 뒤 Cert 의 승인과 고정 단계를 따른다. 정리는 갈래 사이에서 옮겨 가지 않는다.

## 설치, 필요 도구, 결과물

README 는 설치 방법 4개를 든다. Claude Code 의 플러그인 마켓플레이스, `npx skills add facebookresearch/code-proof`, `gh skill install`, `bash install.sh` 다. 둘째 방법은 Claude Code 외에 Codex, pi, Cursor, Gemini CLI, GitHub Copilot, OpenCode 등에서도 쓴다.

모든 갈래에 bash, python3 3.11 이상, git, jq, elan 으로 설치한 Lean 이 필요하다. Breeze 의 검사·재현 스크립트는 표준 라이브러리만 쓴다. Flight 는 처음 쓸 때 Mathlib 등을 받는 네트워크와 언어마다 버전을 고정한 컴파일러·인터프리터, Go 가 필요하다. Cert 는 Linux x86_64, gcc, rustc 가 필요하다.

결과는 검사 대상 폴더 안의 `.code-proof/{breeze,flight,cert}/` 에 쓰고, 검사 대상 소스는 수정하지 않는다. Breeze 는 `REPORT.md`, `LEDGER.md`, `Verify.lean`, `difftest/`, `replay.*` 를 만든다. Flight 는 `Translated/`, 모델, 증명, `STATUS.md`, `TRUST.md` 를 만든다. Cert 는 추출한 C, 신뢰하는 명세, WP 증명, 전조건을 만족하고 반환까지 가는 호출이 있음을 보이는 실행(non-vacuity witness), `C_MODIFICATIONS.md`, `./check.sh` 를 만든다. 검사기는 `sorry`, 추가 공리, 그 밖의 우회를 거부한다.

스킬에는 자체 샌드박스가 없다. Lean 은 컴파일 중에 코드를 실행하고, Breeze 의 재현과 Flight 의 대조는 검사 대상 코드를 컴파일해 실행한다. README 는 신뢰할 수 없는 코드는 따로 만든 작업 폴더 또는 컨테이너에서 실행하라고 적는다.

## 출처

- `../vendor/code-proof/skills/code-proof/SKILL.md`: 1–71행(머리, 갈래 표, Start, Ground rules for all lanes, Promotion)
- `../vendor/code-proof/README.md`: 5–17행, Install, Requirements, What you get back, Security and local execution
- Anthropic, 「Equipping agents for the real world with Agent Skills」(2025-10-16 소개, 2025-12-18 공개 표준)
- 리뷰 논문의 그림 1(`images/lhl-structure.png`)
