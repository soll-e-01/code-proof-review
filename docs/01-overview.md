# 메타가 공개한 것

이 문서는 메타가 2026년 12월에 공개한 자료를 정리하고, 이 저장소가 다루는 범위를 적는다. 자료는 블로그 한 편, 기술 보고서 한 편, 깃허브 저장소 셋이다. 내용은 블로그와 기술 보고서 1절, 각 저장소의 README 에서 가져왔다.

## 공개 자료

블로그 「Code Proof For Everybody」는 2026-12-14 에 나왔고 Meta Superintelligence Labs 팀 14명이 기여자로 올라 있다. 기술 보고서 「Leanified Hoare Logic」은 arXiv 2612.19763 v1 이다(2026-12-12 제출, 32쪽, cs.PL, CC BY 4.0, 저자 13명). 블로그의 「Get Started」 절은 저장소 셋을 안내하고, 기술 보고서는 그 가운데 `leanified-hoare-logic` 에 벤치마크와 명세, 평가 스크립트를 공개했다고 적는다. 블로그에 따르면 메타는 모델 Muse Wonder 와 하네스 Muse Code 를 썼다.

표 1-1. 메타가 공개한 자료와 이 저장소에서 다루는 곳

| 자료 | 내용 | 이 저장소에서 |
|---|---|---|
| 블로그 「Code Proof For Everybody」 | 세 갈래(Breeze, Flight, Cert)와 Apache 예, LHL 소개 | 리뷰 논문, `docs/06`·`08` |
| 기술 보고서 「Leanified Hoare Logic」(arXiv 2612.19763) | LHL 언어와 의미구조, 증명 방법 넷, 세 벤치마크의 실험 | 리뷰 논문, `docs/02`~`05` |
| `facebookresearch/leanified-hoare-logic` | LHL 의 Lean 라이브러리, 평가 절차, 하네스, Textbook·SVD 과제, 동시성 확장 | `vendor/leanified-hoare-logic/` |
| `facebookresearch/proofcert` | CompCert 3.17 의 C 의미구조(`Csem`)를 Lean 으로 옮긴 것, C 코드 추출 도구, 검증기 | `vendor/proofcert/` |
| `facebookresearch/code-proof` | 에이전트 스킬(Breeze, Flight, Cert) | `vendor/code-proof/`, `.claude/skills/code-proof/`, `examples/transfer/` |

`leanified-hoare-logic` 의 README 는 LHL 을 Lean 4 로 의미구조를 정의한 작은 명령형 언어, 증명 방법 넷, LLM 으로 증명하는 실험의 평가 절차, 벤치마크로 소개한다. `proofcert` 는 C 프로그램에 정의되지 않은 동작이 없고 그 프로그램이 기능 명세를 만족함을 증명하는 검증기로, Lean 으로 옮긴 CompCert 3.17 의 C 의미구조 `Csem` 을 기준으로 삼는다. C 파일은 Rust 로 작성한 추출 도구 `csyntax2sexp-rs` 를 거쳐 Lean 으로 들어간다. `code-proof` 는 이 둘을 쓰는 에이전트 스킬이다.

## 자료 사이의 관계

![그림 1-1](images/release-map.png)
*그림 1-1. 메타 블로그와 기술 보고서, 저장소 셋, 이 저장소의 폴더 사이의 관계*

그림의 위쪽은 두 글이 가리키는 저장소다. 기술 보고서는 `leanified-hoare-logic` 만 가리키고(벤치마크·명세·평가 스크립트), 블로그는 「Get Started」의 저장소 셋을 가리킨다. 가운데의 `code-proof` 는 스킬 폴더 `skills/code-proof/` 안에 다른 두 저장소의 복사본을 갖고 있다. `breeze/lean/` 이 LHL 복사본, `proofcert/` 가 proofcert 복사본이고, `semantics/` 에는 Flight 의미구조(15개 언어)가 있다. `PINS.toml` 이 복사본마다 커밋을 고정한다.

그림의 아래쪽은 이 저장소다. 저장소 셋은 모두 12-16 23:01 에 `--depth 1` 로 받아 `vendor/` 에 두었고 수정하지 않았다. 스킬은 `.claude/skills/code-proof/` 에 설치했다. `examples/transfer/` 에는 Breeze 실행 셋이, `paper/` 와 `docs/` 에는 리뷰 논문과 문서가 있다.

## 메타 블로그의 구성

블로그의 차례는 도입, 「Two Patches and a Proof」, 「Leanified Hoare Logic」, 「LHL in the Wild: Cert, Flight, and Breeze」, 「Get Started」, 부록 「LHL in the Lab」과 「Proofs, Tests, and Vibes」, Contributors 다. 도입은 단위 테스트와 퍼징, 정형 검증을 그림으로 비교한다.

「Two Patches and a Proof」는 Apache httpd 의 경로 순회(path traversal) 취약점을 예로 든다. CVE-2021-41773 의 첫 패치(2.4.50)는 불완전했고(CVE-2021-42013) 2.4.51 에서 다시 고쳤다. 메타는 Muse Code 와 Muse Wonder Full 모델로 2.4.51 의 C 코드에 대한 증명을 만들었다고 적는다. 증명한 성질은 이렇다. 명세가 다루는 모든 요청 경로에서, 요청 경로를 처리하는 코드가 일치를 찾아 돌아오면 결과는 `Alias` 에 설정한 디렉터리 뒤에 `.`·`..` 조각이 없는 접미사가 붙은 것이다. 블로그는 이것이 범위 안의 모든 입력에서 특정 보안 성질이 성립한다는 증명이고, 코드가 의도한 모든 일을 한다는 증명은 아니라고 적는다. 링크를 따라가는 것처럼 파일 시스템이 경로를 해석하는 방식은 증명이 다루지 않는다.

「Leanified Hoare Logic」은 호어 트리플 `{precondition} code {postcondition}` 을 정렬 루틴의 명세로 설명한다. 예로 든 트리플은 `{A[n..m] is an array} sort(A,n,m) {A[n..m] is a sorted permutation of its initial values}` 이고, 블로그는 이것을 배열을 받아 프로그램이 끝나면 그 배열이 정렬되어 있다는 뜻으로 풀이한다. 트리플의 의미는 「For all terminating executions of the code, if the precondition is true of the start state then the postcondition is true of the end state and there are no runtime errors along the way」로 정의한다. 끝나는 실행만 다루고, 실행 중에 오류가 없어야 한다는 조건이 들어 있다. 이어지는 그림은 전조건을 만족하는 상태에서 시작한 실행이 후조건 안에서 끝나고, 전조건 밖에서 시작한 실행은 후조건 안에서 끝날 수도 있고 금지된 오류 상태에 이를 수도 있음을 보인다. 블로그는 LHL 을 Lean 에서 검사할 수 있게 만드는 방법을 설명하고, LHL 이 새로운 이론이 아니라고(「not a fancy new theory」) 적은 뒤 deep embedding 을 설명한다. 증명의 예로는 quicksort 를 든다. 이 저장소에서 LHL 의 `Holds` 가 무엇을 뜻하는지는 [02-lhl-language.md](02-lhl-language.md) 에 있다.

「LHL in the Wild」는 세 갈래를 소개한다. Cert 는 CompCert 의미구조에 기반한 ProofCert 검증기로 순차 C 프로그램을 다루며, Apache 패치와 CVE 패치, Karatsuba, Dijkstra, Heapsort, fastLZ 를 검증했다고 한다. Flight 는 LLM 이 만든 C++ 의미구조를 컴파일러 적합성 시험으로 확인한다. Project Z 의 일부인 약 62k LOC 의 내부 C++ 코드가 Lean 약 252k LOC 로 옮겨졌고, 찾은 버그의 수는 적지 않았다. Breeze 는 프로그램을 LHL 언어로 바로 옮기는 갈래로, Project J 의 첫 회차에서 버그 수백 개를 찾았다고 한다. 버그가 더 나오지 않은 뒤에는 Flight 를 썼다. Project Z 와 Project J 는 메타가 이름만 밝힌 자체 보고다. 세 갈래는 [06-code-proof-skill.md](06-code-proof-skill.md), [07-breeze.md](07-breeze.md), [08-flight-and-cert.md](08-flight-and-cert.md) 에서 자세히 다룬다.

부록 「LHL in the Lab」은 quicksort 한 예에서 의미구조 위의 증명에 1.38M 토큰, 검증 조건 생성기를 쓴 증명에 1.08M 토큰이 들었다고 적는다. 부록 「Proofs, Tests, and Vibes」는 증명의 한계를 다루며 「A proof is airtight, but only within its own world」라고 적는다. 이 부록의 설명으로는 증명이 다루는 프로그램과 의도가 모두 단순화한 것이고, 어느 쪽도 실제 시스템이나 사람의 생각 그 자체는 아니다. 같은 부록은 「The most rigorous semantics will still have gaps」라고도 적는다.

## 세 갈래

`code-proof` 의 README 는 세 갈래를 표 하나로 요약한다.

표 1-2. code-proof 스킬의 세 갈래

| 갈래 | 목표 | 하는 일 | 언어 | 걸리는 시간 | 사람의 개입 |
|---|---|---|---|---|---|
| Breeze | 버그 탐지 | 함수 몇 개를 작은 Lean 모델로 옮기고, 단순화한 곳을 `LEDGER.md` 에 기록하고, 명세를 증명하거나 반박하고, 반례를 실제 코드에서 재현 | 아무 언어 | 몇 분 | 적음(자율 실행) |
| Flight | 여러 함수와 프로토콜에 걸친 버그 탐지 | 코드를 Lean 의미구조로 기계적으로 번역하고(의미구조는 그 언어의 컴파일러·인터프리터와 대조해 검사), 함수가 Lean 모델과 같음을 증명한 뒤 모델 위에서 여러 함수의 성질을 증명·반박 | 아무 언어(예시 의미구조 15개, 필요할 때 확장) | 며칠~몇 주 | 성질 승인과 의미구조 확장 때 사람의 확인을 위해 중단 |
| Cert | 버그가 없음을 증명 | C 를 CompCert 의 `Csem` 으로 추출해 정의되지 않은 동작이 없음, 후조건, 라이브러리 계약을 Lean 에서 증명 | C 만(Linux x86_64) | 며칠~몇 주 | 가정과 증명되지 않은 부분에서 사람의 확인을 위해 중단 |

README 는 Breeze 와 Flight 가 주로 버그를 찾는 갈래라고 적는다. 재현된 반례는 실제 버그를 증명하지만, 증명은 인코딩(Breeze)이나 테스트한 의미구조(Flight)가 실제 코드와 일치하는 만큼만 성립한다는 것이다.

## 이 저장소가 한 일과 하지 않은 일

이 저장소가 한 일은 다음과 같다.

- 저장소 셋을 `vendor/` 에 복사본으로 두었다(12-16 23:01, `--depth 1`, 수정하지 않음).
- 스킬을 설치하고, 직접 작성한 `transfer` 함수에 Breeze 를 실행했다. 함수 두 개와 docstring, 테스트 3개, 알고 넣은 버그는 에이전트(Claude Code 의 Claude Opus 5.5)가 작성했고, 인코딩과 명세, 증명도 같은 에이전트가 스킬의 절차를 따라 작성했다.
- 스킬의 검사·재현 스크립트를 윈도우에서 실행했다. 스크립트가 리눅스 전용 호출을 써서 그대로는 실행되지 않으므로, `tools/breeze_win.py` 가 원본을 수정하지 않고 실행 함수 하나만 바꿔 실행한다(Lean 4.35.0, CPython 3.12.10).
- 스킬에 딸린 Breeze 예시 5개를 다시 검사했다. 모두 `PASS` 였다(46–78초).
- 리뷰 논문과 이 폴더의 문서를 썼다.

하지 않은 일은 다음과 같다. 이 저장소의 예시는 기술 보고서의 실험을 재현한 것이 아니고 모델을 평가한 것도 아니다. 버그는 알고 넣은 것이다. 그래서 이 저장소는 이 예시를 숨은 버그를 찾아낸 사례가 아니라 절차를 보이는 사례로 읽는다. Flight 와 Cert 는 실행하지 않았다. Cert 는 Linux x86_64 와 gcc, rustc 가 필요한데 이 PC 는 윈도우다.

## 라이선스

메타 저장소 셋은 각 LICENSE 를 따른다. 라이선스는 Apache License 2.0 이고, `code-proof` 의 `skills/code-proof/proofcert/` 안에서 CompCert 3.17 에서 온 파일은 LGPL-2.1 이상이다. 세 LICENSE 의 첫 줄은 코드베이스가 ML 모델의 학습·평가 등에 쓰이도록 의도한 것이 아니라고 적는다. 이 저장소는 스킬로 코드를 점검하는 데만 쓴다. 기술 보고서는 CC BY 4.0 으로 공개되었다.

## 출처

- 메타 블로그 「Code Proof For Everybody」: Contributors, 「Two Patches and a Proof」, 「LHL in the Wild: Cert, Flight, and Breeze」, 「Get Started」, 부록 「LHL in the Lab」, 부록 「Proofs, Tests, and Vibes」
- 기술 보고서 「Leanified Hoare Logic」(arXiv 2612.19763 v1): 1절, 5절 첫 문장
- `../vendor/leanified-hoare-logic/README.md`(첫 단락, The language)
- `../vendor/proofcert/README.md`(첫 단락, Repository layout)
- `../vendor/code-proof/README.md`(7–17행, Requirements, License)
- 이 저장소의 실행 결과: `../examples/transfer/`, `../examples/shipped-recheck.md`, `../tools/breeze_win.py`
