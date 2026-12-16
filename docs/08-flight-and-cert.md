# Flight 와 Cert

Flight 와 Cert 는 code-proof 스킬에서 작업 기간이 며칠~몇 주인 두 갈래다. [Breeze](07-breeze.md) 의 정리가 에이전트가 작성한 인코딩에 대한 것이라면, Flight 의 정리는 도구가 번역한 코드와 버전을 고정한 의미구조에 대한 것이고 Cert 의 정리는 추출한 C 파일에 적용한 CompCert `Csem` 에 대한 것이다. 이 문서는 스킬의 `flight/FLIGHT.md`, `cert/CERT.md` 와 메타 블로그를 따라 두 갈래를 정리한다.

## Flight 의 절차

스킬 문서에 따르면 Lean 증명이 정하는 것은 모델이 성질을 만족한다는 것이다. 그 결과를 소스 프로그램과 연결하는 일은 번역과 의미구조에도 달려 있다. 절차는 다음과 같다.

1. 소스를 LLM 이 아닌 도구로 분석해 Lean 구문으로 번역한다.
2. 번역한 구문을 언어마다 함께 쓰는 의미구조로 해석한다. 의미구조는 정의로서 신뢰하고, 버전을 고정한 컴파일러·인터프리터와 신뢰하는 테스트 모음으로 컴파일러를 검증하는 방식으로 확인한다.
3. 함수마다 증명하기 쉬운 Lean 모델을 작성한다. 모델은 신뢰하지 않는다.
4. 번역이 그 모델을 계산함을 증명한다(간단히 쓰면 `run P f args = .ok (model args)`).
5. 성질을 모델 위에서 증명하고 사람이 승인한 명제까지 합성한다.

기본 경로는 호어 논리의 규칙을 쓰지 않는다. 스킬에 들어 있는 의미구조는 15개 언어의 부분집합이고, README 는 이를 완전한 명세가 아닌 예시라고 적는다. 지원하지 않는 언어가 나와도 중단하지 않고, 에이전트가 의미구조와 번역기를 만들어 고정한 구현과 대조해 테스트한다.

## 메타 블로그의 Flight

블로그의 설명은 스킬 문서와 다른 부분이 있다. 블로그에서 Flight 는 특정 프로그램 하나를 위한 의미구조를 LLM 으로 생성하고, 그 프로그램이 쓰는 기능만 다룬다. 스킬 문서에서는 의미구조를 언어마다 함께 쓰고 필요할 때 확장한다. 블로그는 생성한 의미구조를 컴파일러 적합성 시험으로 프로그램의 실행 환경과 대조하고, C++ 인코딩과 컴파일된 ARM64 기계어의 의미구조 사이에서 refinement 를 함수마다 증명한다고 적는다.

사례는 이름만 공개한 Project Z 다. 내부 C++ 코드 약 62k LOC 를 Lean 약 252k LOC 로 옮겨 버그를 여럿 찾았고 그 가운데 심각도가 높은 것도 있었다고 하지만, 수는 공개하지 않았고 메타가 스스로 보고한 내용이다. 블로그가 직접 적은 한계는 두 가지다. 검증의 가정을 사람이 검토하는 데 시간이 걸리고 그 가정은 프로젝트마다 다를 수 있다. 또 Flight 와 refinement 증명은 사람이 독립적으로 검토한 엄밀한 의미구조를 대신하지 못하고 보완한다.

블로그는 Project Z 규모에서 증명하며 얻은 교훈을 둘로 정리한다. 첫째, 모듈을 명시적으로 나누면 증명 과정이 훨씬 자동으로 진행된다. 모듈 사이의 논리적 경계를 LLM 에 지시하지 않으면 증명이 쉽게 막힌다고 적는다. 둘째가 위에서 말한 검증 가정의 검토다(「there remains time-consuming human review of verification assumptions, which can be project specific」).

## Cert 가 증명하는 것

Cert 의 바탕인 ProofCert 는 C 프로그램에 정의되지 않은 동작이 없고 기능 명세를 만족함을, CompCert 3.17 의 C 의미구조 `Csem` 을 Lean 으로 옮긴 것에 대해 증명한다. C 파일은 추출 도구를 거쳐 Lean 으로 들어간다. 정리는 두 가지다. `CSem_fun_safe` 는 전조건 `Pre` 를 만족하는 호출에서 `Csem` 의 정의되지 않은 동작이 없다는 것이고, `CSem_fun_spec_holds` 는 그런 호출이 끝나면 `Post` 가 성립한다는 것이다. 명제는 증명하기 전에 사람이 승인하고 고정한다. 스킬 문서는 다음 세 조건(non-vacuity)을 모두 통과한 명제만 주장으로 인정한다.

- 같은 `Pre` 에 대한 안전성 정리가 있다.
- 호출을 실행해 반환까지 가는 실행을 커널이 검사했다.
- 신뢰하는 명세가 정한 입력 범위를 포함하는 실행이 있다.

신뢰하는 것은 Lean 으로 옮긴 `Csem`, libc 명세, C 소스를 읽어 들이는 부분, 사람이 승인한 명제, SafeC 수정이다. gcc 나 clang 이 만든 바이너리에 대해서는 어떤 주장도 하지 않는다. 메타 블로그는 Cert 로 Apache 패치, CVE 패치, Karatsuba, Dijkstra, Heapsort, fastLZ 를 검증했다고 적는다. 지금의 검증기는 순차 C 만 다루고 동시성은 개발 중이라고 한다.

## 두 갈래의 비교

표 8-1. Flight 와 Cert 의 비교

| | Flight | Cert |
|---|---|---|
| 코드를 Lean 으로 | LLM 이 아닌 도구로 기계적으로 번역 | C 파일을 추출(Rust 로 작성한 추출 도구 `csyntax2sexp-rs`) |
| 신뢰하는 의미구조 | 언어마다 함께 쓰는 Lean 의미구조(버전을 고정한 컴파일러·인터프리터와 테스트 모음으로 검사) | Lean 으로 옮긴 CompCert 3.17 `Csem` |
| 증명하는 정리 | 번역이 함수 모델을 계산함, 모델 위의 성질 | `Csem` 에서 정의되지 않은 동작 없음(`CSem_fun_safe`), 후조건(`CSem_fun_spec_holds`) |
| 명세를 정하는 쪽 | 사람이 승인하고 고정 | 사람이 승인하고 고정 |
| 다루지 않는 것 | 번역과 의미구조가 원본과 일치하는지(테스트가 뒷받침하지만 증명은 아님) | 부호 있는 정수 오버플로(`Csem` 에서 wrap), 종료, 스택 오버플로, 모델링하지 않은 동시성, 컴파일러가 생성한 바이너리 |
| 결과 폴더 | `.code-proof/flight/`(`Translated/`, 모델, 증명, `STATUS.md`, `TRUST.md`) | `.code-proof/cert/`(추출한 C, 신뢰하는 명세, WP 증명, 전조건을 만족하고 반환까지 가는 호출이 있음을 보이는 실행(non-vacuity witness), `C_MODIFICATIONS.md`, `check.sh`) |
| 걸리는 시간 | 며칠~몇 주 | 며칠~몇 주 |

스킬 문서는 명세를 정하는 쪽에서 두 갈래를 Breeze 와 구분한다. Breeze 는 에이전트가 자연어 명세를 읽은 결과를 기록하고, Flight 와 Cert 는 사람의 승인과 고정이 필요하다.

## Apache 예

메타 블로그의 「Two Patches and a Proof」 절은 Cert 를 적용한 예다. Apache httpd 의 경로 순회(path traversal) 취약점 CVE-2021-41773 에 대한 2.4.50 의 패치는 불완전했고(CVE-2021-42013), 2.4.51 에서 다시 수정했다. 메타는 2.4.51 의 C 코드에 대한 증명을 Muse Code 하네스와 Muse Wonder Full 모델로 만들었다.

증명한 성질은 명세가 다루는 모든 요청 경로에 대한 것이다. 요청 경로를 처리하는 코드가 일치하는 항목을 찾아 반환하면, 결과는 `Alias` 디렉터리 뒤에 `.` 이나 `..` 조각이 없는 접미사를 붙인 경로다. 블로그는 이것이 범위에 드는 모든 입력에서 특정 보안 성질이 성립한다는 증명이고 코드가 의도한 일을 모두 한다는 증명은 아니라고 적는다. 증명은 경로를 나타내는 문자열에 대한 것이어서 파일 시스템이 경로를 해석하는 방식, 곧 링크를 따라가는 것 등은 다루지 않는다. 정규화 루프의 불변식은 입력을 읽는 동안 이미 쓴 부분이 그때까지 정리된 경로를 나타낸다는 것이다. 블로그는 이를 디렉터리 이름의 스택으로 설명한다. 이는 비유이며 불변식이 아니다.

## 이 저장소에서 실행하지 않은 이유

이 저장소는 두 갈래를 실행하지 않았다. Flight 는 처음 쓸 때 Mathlib 등을 내려받는 네트워크 접근과 언어마다 버전을 고정한 컴파일러·인터프리터가 필요하다. Cert 는 Linux x86_64 와 gcc, rustc 가 필요한데, 이 저장소의 PC 는 윈도우이고 gcc 와 rustc 가 없다([12-windows.md](12-windows.md)).

## 출처

- 메타 블로그 「Code Proof For Everybody」: 「Two Patches and a Proof」 절, 「LHL in the Wild: Cert, Flight, and Breeze」 절의 Flight·Cert 부분
- [flight/FLIGHT.md](https://github.com/facebookresearch/code-proof/blob/cfc4616452dbd273e2a14286441f40b89d174c9f/skills/code-proof/flight/FLIGHT.md): How the flight lane works 절(33–51행)
- [cert/CERT.md](https://github.com/facebookresearch/code-proof/blob/cfc4616452dbd273e2a14286441f40b89d174c9f/skills/code-proof/cert/CERT.md): 3절(30행), 4절(42–46행), 7절(70–76행), What the result means 절(93–96행)
- [SKILL.md](https://github.com/facebookresearch/code-proof/blob/cfc4616452dbd273e2a14286441f40b89d174c9f/skills/code-proof/SKILL.md): 갈래 설명(16–18행), Ground rules for all lanes 절(52행)
- [code-proof 의 README.md](https://github.com/facebookresearch/code-proof/blob/cfc4616452dbd273e2a14286441f40b89d174c9f/README.md): 갈래 표, 정리가 보장하는 것(7–17행), Requirements 절(54–59행), What you get back 절(77–79행)
- [proofcert 의 README.md](https://github.com/facebookresearch/proofcert/blob/f1eefd7661ea377a7e7467a07a749886bf274939/README.md): 첫 단락(3–6행), Repository layout 절(32–37행)
- 이 저장소의 실행 결과: `examples/shipped-recheck.md`
