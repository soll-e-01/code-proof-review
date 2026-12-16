# Breeze 절차

Breeze 는 에이전트가 함수 몇 개를 LHL 언어로 직접 옮겨 자연어 명세를 증명하거나 반박하는 갈래다. 이 문서는 스킬의 `breeze/BREEZE.md` 와 `breeze/references/` 의 파일 셋을 따라 절차와 근사 분류, 판정의 뜻을 정리한다. 이 절차를 실행한 결과는 [09-example-transfer.md](09-example-transfer.md) 에 있다.

## 의미구조 선택

Breeze 를 고르면 에이전트는 의미구조를 제안하고 이유를 설명한 뒤 사람의 선택을 기다린다(스킬 문서의 STOP).

표 7-1. Breeze 의 두 의미구조

| 의미구조(키) | 쓰는 곳 | 메모리 모델 | 정리 | 반박 | 증명 |
|---|---|---|---|---|---|
| 순차(`wp`) | 순차 코드(`LHL`) | 필요 없음(단일 스레드) | `LHL.Holds spec prog` | 인터프리터로 `main` 을 실행하고 `decide`/`rfl` 로 증명을 마침 | 최약 전조건 `WpD` 와 `wp_*` tactic, 마지막에 `LHL.WP.holds_of_specs` |
| 동시성(`sc`) | interleaving 되는 스레드(`LHLConc`) | sequential consistency(SC) | `LHL.Conc.CHolds spec prog` | interleaving 하나를 `Reach` 의 증명으로 작성(탐색은 하지 않음) | rely-guarantee 나 불변식 |

키 `wp` 와 `sc` 는 `--semantics` 옵션과 파일 이름에 쓰는 식별자이고, 스킬 문서는 이를 역사적 이름일 뿐이라고 적는다. `wp` 는 증명 방법인 최약 전조건에서 온 이름이지만 `wp` 아래의 반박에는 그 추론이 포함되지 않는다. 증명에 쓰는 `WpD` 는 LHL 의 wp 방법([03-proof-methods.md](03-proof-methods.md))과 같은 정의다.

## 절차

한 번의 실행에서 만든 파일은 검사할 저장소의 `.code-proof/breeze/<name>/` 에 모인다. 에이전트는 소스를 수정하지 않고 이 폴더에 복사한 뒤 원본의 경로와 해시(sha256)를 `INPUT.md` 에 기록하고, 다섯 단계를 차례로 진행한다.

![그림 7-1](images/breeze-steps.png)
*그림 7-1. Breeze 의 다섯 단계와 단계마다 만드는 파일, 각 파일을 검사하거나 대조하는 방법*

1. 읽기: `INPUT.md` 에 함수와 자연어 명세, 테스트, 허용되는 입력 범위, 명세가 정하지 않은 선택을 기록한다.
2. 인코딩: `Verify.lean` 에 함수를 LHL 언어로 옮기고, 자명하지 않은 구문마다 `LEDGER.md` 에 근사의 분류와 근거를 기록한다.
3. 명세와 점검: `spec` 을 쓰고 명세 점검을 컴파일한다. 이어 원본과 인코딩을 같은 입력으로 실행해 대조하고(`difftest/`), `breeze-freeze` 로 명세까지 해시로 고정한다.
4. 반박 또는 증명: 반박을 먼저 시도하고 다음에 증명한다. 정리의 이름은 `<f>_not_ok` 나 `<f>_ok` 다.
5. 재현과 보고: 반례를 수정하지 않은 원본에서 다시 실행하고(`breeze_replay.py`), `REPORT.md` 에 판정, 반례, 신뢰 표를 기록한다.

그림의 표시는 세 가지다. 명세 점검, 정리, `breeze_check.py` 의 감사는 Lean 커널이 검사하고, `difftest/` 와 재현은 원본 코드를 실행해 대조하며, 나머지 파일은 커널 밖(번역·기록)에 있다. 스킬 문서는 인코딩과 원본의 연결이 논증한 증거에 달려 있고 그 자체는 Lean 정리가 아니라고 적는다.

## 기록 파일의 근사 분류

`LEDGER.md` 는 구문과 제한마다 인코딩과 원본의 대응 관계를 네 분류 가운데 하나로 기록한다.

표 7-2. 근사 분류와 증명·반례의 해석

| 분류 | 뜻 | 증명이 원본에 대해 말하는 것 | 반례 |
|---|---|---|---|
| exact | 명시한 입력 범위에서 실행·상태 변화·결함이 원본과 대응 | 대응 논증이 옳은 경우에만 원본에 대한 주장을 뒷받침 | 재현으로 확인될 때까지 후보 |
| over | 원본의 관련 실행·결함을 모두 포함하고 그 밖의 동작도 포함할 수 있음 | 기록한 대응 관계를 전제로 원본에 대한 주장을 뒷받침 | 추가된 동작일 수 있으므로 재현 |
| under | 원본 실행 가운데 기록한 일부만 포함 | 그 일부에만 적용 | 반례를 재현하고, 그 경로·입력이 원본에서 허용되는 것인지 보임 |
| divergent | 충분한 대응 관계를 보이지 못함 | 별도 논증이 없으면 원본에 대한 주장 없음 | 재현 없이는 원본에 대한 주장 없음 |

스킬의 `translation.md` 는 `HAVOC` 을 사용했다는 사실 또는 유한한 테스트의 결과가 일치한다는 사실로 분류를 정하지 못하게 한다.

## 명세 점검과 원본과의 대조

명세의 조건은 하나씩 자연어 명세 또는 기록 파일에 적은 근거와 연결한다. 고정하기 전에는 `post` 가 테스트의 기대 출력을 받아들이는 것과 그럴듯한 틀린 출력의 거부를 컴파일해 확인한다. 이 저장소의 예시에서 이 점검이 놓친 것은 [10-spec-gap.md](10-spec-gap.md) 에서 다룬다.

원본을 격리된 환경에서 안전하게 실행할 수 있으면 명세를 쓴 뒤 고정하기 전에 원본과 인코딩을 대조한다. 입력은 경계값과 전조건을 만족하는 무작위 값이다. 입력마다 인코딩 결과 하나와 원본 결과 하나가 있어야 하고, 실행하지 못한 것은 일치로 세지 않는다.

## 고정, 검사, 재현

`breeze-freeze` 가 만든 해시는 파일의 import 부터 명세까지 포함하고, 에이전트는 이를 기록 파일에 적는다.

검사할 파일에는 `sorry`, `native_decide`, 새 `axiom` 을 쓰지 못한다. `#eval`, `macro`, `elab`, `unsafe`, `IO` 도 금지된다. 의미구조마다 컴파일은 25회까지 허용되고, `difftest/` 의 컴파일도 여기에 포함된다. 판정은 `breeze_check.py` 가 `PASS` 를 낼 때만 성립한다. 이 스크립트는 파일을 컴파일한 뒤 명제, 허용된 공리(`propext`, `Classical.choice`, `Quot.sound`), 고정한 정의와 해시를 감사한다.

반례는 원본 언어로 작성한 프로그램으로 재현해 확인한다. 이 프로그램은 주장한 위반이 나타나면 종료 코드 42 로, 아니면 0 으로 끝난다. 이를 실행하는 `breeze_replay.py` 의 종료 코드는 0 재현됨, 1 재현되지 않음, 3 실행하지 않음, 4 오류, 2 잘못된 사용법이다.

## 판정

판정은 검사한 정리와 기록 파일·원본 쪽 증거의 조합으로 정해진다.

표 7-3. Breeze 의 판정

| 검사한 정리 | 기록 파일·원본 증거 | 판정 |
|---|---|---|
| `_ok` | exact·over 항목만 | `no bug found in the encoding` |
| `_ok` | under 항목이 있음 | `no bug found in the encoding, under assumptions`(포함한 입력 범위·경로를 명시) |
| `_ok` | 충분한 논증이 없는 divergent 항목 | 원본에 대해 `inconclusive`(인코딩의 정리는 별도로 보고) |
| `_not_ok` | 수정하지 않은 소스, 유효한 반례, 주장한 위반의 원본 실행 증거 | `bug confirmed` |
| `_not_ok` | 반례가 불가능하거나 위반이 실제가 아니라는 증거 | `spurious counterexample` |
| `_not_ok` | 재현 실패, 결론 없음, 관찰 부족 등 | `bug suspected`(부족한 증거를 명시) |
| 없음(동시성 `sc`) | 예산 안에 `Reach` 반례도 증명도 없음, 탐색은 하지 않음 | `no counterexample found (not a search)` |
| 없음(그 밖) | — | `inconclusive` |

## 자동 버그 찾기 모드와 주장의 경계

사람의 개입 없이 진행하는 일괄 실행에서는 조건이 더 엄격하다. `bug confirmed` 는 재현을 돕는 스크립트의 증거와, 원본 프로젝트의 빌드와 진입점으로 실행한 재현이 모두 있어야 하고, 복사한 코드에서만 재현된 것은 `bug suspected` 다. 민감한 경로부터 검사하고, 검사 대상마다 약 10분을 쓴다.

`LHL.Holds`([02-lhl-language.md](02-lhl-language.md))는 인코딩의 `main` 이 결함을 내지 않고 끝나는 실행이 모두 후조건을 만족한다는 명제이며, 실행이 끝나는지는 다루지 않는다. 인터프리터의 fuel 이 떨어진 것만으로는 반례가 되지 않는다. 스킬 문서는 `_ok` 판정도 함수가 옳다는 것을 보이지는 않는다고 적는다.

## 메타가 Breeze 를 쓴 사례

메타 블로그는 이름만 공개한 Project J 를 든다. 에이전트가 테스트를 목표로 프로그램을 반복해 개선하고 있었고, 이 반복이 매번 Flight 를 실행하기에는 너무 빨라 Breeze 를 사용했다고 한다. 블로그는 첫 반복에서 버그 수백 개를 찾았다고 적는다. 메타가 스스로 보고한 수치이고, 그 버그를 확인한 방법은 블로그에 없다. 버그가 더 나오지 않고 원하는 성질이 증명된 뒤에는 Flight([08-flight-and-cert.md](08-flight-and-cert.md))를 적용했다. 블로그는 공개한 저장소에 「Breeze 는 성공했으나 Flight 는 버그를 찾은 예」를 포함했다고 적는다.

## 출처

- [breeze/BREEZE.md](https://github.com/facebookresearch/code-proof/blob/cfc4616452dbd273e2a14286441f40b89d174c9f/skills/code-proof/breeze/BREEZE.md): 첫 단락(5행), Semantics 절(13–24행), The run 절(54–110행), Automatic bug-hunting mode 절(112–122행), Claim boundary 절(124–126행)
- [breeze/references/translation.md](https://github.com/facebookresearch/code-proof/blob/cfc4616452dbd273e2a14286441f40b89d174c9f/skills/code-proof/breeze/references/translation.md): Ledger classes 절(7–16행)
- [breeze/references/spec-patterns.md](https://github.com/facebookresearch/code-proof/blob/cfc4616452dbd273e2a14286441f40b89d174c9f/skills/code-proof/breeze/references/spec-patterns.md): Where each part comes from 절(13행), The two spec checks 절(35–52행)
- [breeze/references/report-template.md](https://github.com/facebookresearch/code-proof/blob/cfc4616452dbd273e2a14286441f40b89d174c9f/skills/code-proof/breeze/references/report-template.md): Outcomes 절(9–18행)
- [leanified-hoare-logic 의 docs/METHODS.md](https://github.com/facebookresearch/leanified-hoare-logic/blob/1cd8c69c00f9295cbe2bd82861cafbd2684ea480/docs/METHODS.md): wp 절(87행)
- 메타 블로그 「Code Proof For Everybody」: 「LHL in the Wild: Cert, Flight, and Breeze」 절의 Breeze 부분
