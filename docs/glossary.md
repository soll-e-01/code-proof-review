# 용어

이 저장소의 용어는 이 분야의 한국어 문헌을 모은 말뭉치(`../corpus/`)에서 실제로 쓰는 표현을 선택했다. 말뭉치에 없는 말은 새로 만들지 않았다. 그런 말은 영어를 그대로 쓰고, 필요하면 풀어 썼다. 조사한 내용은 `../research/02_terms_ko.md` 에 있다. 아래 표의 「뜻」은 이 저장소의 문서가 쓰는 뜻이다.

## 호어 논리와 명세

표 G-1. 호어 논리와 명세의 용어

| 영어 | 이 저장소의 말 | 뜻 |
|---|---|---|
| formal verification | 정형 검증 | 프로그램이 명세를 만족함을 증명으로 보이는 일 |
| Hoare logic / Hoare triple | 호어 논리 / 호어 트리플 | {P} C {Q}, 곧 전조건 P 를 만족하는 상태에서 C 를 실행해 끝나면 후조건 Q 를 만족한다는 명제와 그 추론 규칙 |
| precondition / postcondition | 전조건 / 후조건 | 실행 전에 가정하는 조건 / 실행이 끝난 뒤 성립해야 하는 조건 |
| loop invariant / invariant | 루프 불변식 / 불변식 | 루프를 반복하는 동안 계속 성립하는 조건 |
| weakest precondition | 최약 전조건 | 후조건을 보장하는 가장 약한 전조건. 보고서의 wp 는 이것과 다르다 |
| semantics | 의미구조 | 프로그램의 동작을 정한 정의 |
| big-step semantics | big-step 의미구조 | 명령의 실행을 시작 상태와 결과의 관계로 정의한 의미구조 |
| inference rule | 추론 규칙 | 호어 논리에서 명령마다 정해 둔 증명 규칙 |
| verification condition / generator | 검증 조건 / 검증 조건 생성기 | 프로그램과 주석에서 만든 논리식 / 그 논리식을 만드는 프로그램 |
| specification / natural-language specification | 명세 / 자연어 명세 | 프로그램이 만족해야 하는 성질 / docstring 처럼 자연어로 적은 명세 |
| contract | 절차의 명세 | 절차 하나의 전조건과 후조건(`Contract`) |
| conjunct | 조건 | 명세를 이루는 조건 하나 |
| safety | 안전성 | 실행 중에 결함이 나지 않는다는 성질 |
| partial correctness | 풀어 씀 | 실행이 끝나면 후조건을 만족한다는 성질. 끝나는지는 따로 다룬다 |
| soundness / relative completeness | 풀어 쓰고 영어를 괄호로 | 규칙으로 증명한 것은 `Holds` 로도 성립함 / 명세를 정확히 주면 거꾸로도 성립함 |
| counterexample | 반례 | 명세가 성립하지 않음을 보이는 입력 |
| refutation | 반박 | 반례를 실행해 `¬ Holds` 를 증명하는 일 |
| symbolic execution | 기호 실행 | 프로그램을 명령 하나씩 실행하며 상태에 대한 논리식을 얻는 기법 |

## Lean 과 신뢰

표 G-2. Lean 과 신뢰에 관한 용어

| 영어 | 이 저장소의 말 | 뜻 |
|---|---|---|
| proof assistant | 증명 보조기 | 작성한 증명을 검사하는 도구. 이 저장소에서는 Lean |
| kernel | (Lean) 커널 | 증명을 검사하는 Lean 의 작은 프로그램 |
| theorem statement | 명제 | 정리가 주장하는 내용. Lean 에서는 정리의 타입 |
| axiom | 공리 | 증명 없이 사용하는 명제. 허용하는 공리는 `propext`, `Classical.choice`, `Quot.sound` |
| lemma | 보조 정리 | 다른 증명에 사용하는 정리 |
| tactic | tactic | Lean 에서 증명을 만드는 명령 |
| deep / shallow embedding | deep embedding / shallow embedding | 프로그램을 Lean 의 데이터로 나타내는 방식 / Lean 함수로 옮기는 방식 |
| foundational proof-carrying code | foundational proof-carrying code(FPCC) | 증명을 검사하는 작은 프로그램과 의미구조만 신뢰하는 방식 |
| trusted base | 풀어 씀(「신뢰하는 것」) | 검사 없이 옳다고 가정하는 구성 요소 |
| untrusted | 신뢰하지 않는(untrusted) | 결과를 커널이 검사하므로 옳다고 가정하지 않는 |
| machine-checked | 기계 검증 | 증명을 프로그램이 검사하는 것 |
| verifier | 검증기 | 프로그램이 명세를 만족하는지 검사하는 도구 |
| SMT solver | SMT solver | 논리식을 자동으로 푸는 도구 |
| static analysis | 정적 분석 | 프로그램을 실행하지 않고 분석하는 기법 |
| black-box | 블랙박스 | 내부 동작을 검사하지 않고 결과만 사용하는 도구 |

## LHL 과 실험

표 G-3. LHL 과 기술 보고서의 실험에 관한 용어

| 영어 | 이 저장소의 말 | 뜻 |
|---|---|---|
| Leanified Hoare Logic | LHL | 작은 명령형 언어와 그 의미구조, 증명 방법 4개를 Lean 에 정의한 것 |
| `Holds` | `Holds spec prog` | 전조건을 만족하는 모든 진입 상태에서 결함 없이 실행되고 끝나면 후조건을 만족한다는 명제 |
| `ProcHolds` | `ProcHolds` | 절차 하나가 그 절차의 명세를 만족한다는 명제 |
| fault | 결함 | LHL 의 실행 오류 7개 |
| opsem, hoare, wp, vcgen | opsem·hoare·wp·vcgen | 네 증명 방법. 차례로 의미구조 위의 증명, 호어 논리, 상태 하나에서 출발하는 기호 실행, 검증 조건 생성기 |
| interpreter | 인터프리터 | fuel 을 받아 LHL 프로그램을 실행하는 프로그램. 반박에 사용한다 |
| grader | 채점 프로그램(grader) | 제출한 증명을 검사해 판정하는 프로그램(`lhl-check`, comparator) |
| cheating submission | 규칙 위반 제출 | elaboration 은 성공했지만 검사에 실패한 제출(`cheat`) |
| harness | 하네스 | 모델에 도구를 제공하고 시도를 실행하는 프로그램 |
| checker calls | Lean 검사 횟수 | 시도 하나가 Lean 검사기를 호출한 횟수. 실험의 예산 |
| refine@k | refine@k | 시도 하나가 검사와 수정을 k회 안에서 반복하는 평가 방식 |
| benchmark | 벤치마크 | 방법을 비교하는 데 쓰는 과제 모음(Textbook-83, SVD-100, CLIB-106) |
| agent / LLM | 에이전트 / 대규모 언어 모델(LLM) | 도구를 사용해 작업하는 LLM 프로그램 / 그 모델 |

## code-proof 스킬

표 G-4. code-proof 스킬의 용어

| 영어 | 이 저장소의 말 | 뜻 |
|---|---|---|
| Agent Skills | 에이전트 스킬(Agent Skills) | `SKILL.md` 가 들어 있는 폴더로 에이전트에게 절차를 제공하는 형식 |
| lane | 갈래(lane) | 스킬이 코드를 검사하는 세 방식 가운데 하나 |
| Breeze, Flight, Cert | Breeze·Flight·Cert | 세 갈래. 차례로 LLM 이 함수를 LHL 언어로 옮기는 갈래, 도구로 번역해 테스트한 의미구조를 쓰는 갈래, CompCert `Csem` 에 대해 C 를 증명하는 갈래 |
| encoding | 인코딩 | 원본 함수를 LHL 언어로 옮긴 것 |
| ledger | 기록 파일(`LEDGER.md`) | 인코딩의 근사, 명세의 근거, 원본과의 대조 결과를 적는 파일 |
| `REPORT.md` | `REPORT.md` | 판정, 반례, 신뢰 표를 적는 파일 |
| freeze | 고정 | 인코딩과 명세를 해시로 고정하는 일 |
| replay | 재현 | 반례를 수정하지 않은 원본에서 다시 실행하는 일 |
| differential testing | 풀어 씀 | 원본과 인코딩을 같은 입력으로 실행해 결과를 대조하는 일 |
| conformance test | 적합성 시험 | 구현이 언어의 정의를 따르는지 확인하는 테스트 |
| `Csem` | `Csem` | CompCert 3.17 의 C 의미구조. proofcert 에 Lean 으로 옮긴 것이 있다 |
| undefined behaviour | 정의되지 않은 동작 | 언어가 결과를 정의하지 않은 동작 |
| path traversal | 경로 순회(path traversal) | 메타 블로그가 예로 든 Apache 취약점의 종류 |
| security property | 보안 성질 | 증명 대상으로 정한 보안에 관한 성질 |

## 프로그램과 테스트

표 G-5. 프로그램과 테스트에 관한 용어

| 영어 | 이 저장소의 말 | 뜻 |
|---|---|---|
| bug / fault | 버그 / 결함 | 코드의 잘못 / LHL 의 실행 오류. 두 말을 구분한다 |
| buggy / fixed version | 버그가 있는 함수 / 수정한 함수 | 예시의 `transfer.py` / `transfer_fixed.py` |
| test case / unit test | 테스트 케이스 / 단위 테스트 | 입력과 기대 출력 / 함수 하나를 확인하는 테스트 |
| fuzzing | 퍼징 | 무작위 입력으로 프로그램을 실행해 오류를 찾는 기법 |
| heap / pointer / dynamic allocation | 힙 / 포인터 / 동적 메모리 할당 | 실행 중에 할당하는 메모리 / 메모리 주소를 나타내는 값 / 실행 중에 메모리를 할당하는 일 |
| casting / integer overflow | 캐스팅 / 정수 오버플로 | 값의 타입을 바꾸는 일 / 정수 연산의 결과가 범위를 넘는 일 |
| prototype | 프로토타입 | 완성하기 전의 구현 |
| instruction set | 명령어 집합 | 프로세서가 실행하는 명령어의 모음 |

## 출처

- `../paper/뼈대_cp.md` 4장 「용어(확정)」 표
- `../research/02_terms_ko.md`
- 뜻은 이 폴더의 문서(`01-overview.md` ~ `12-windows.md`)의 정의를 따른다
