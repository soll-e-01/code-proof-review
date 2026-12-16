# 관련 연구와 흐름

이 문서는 LHL 과 code-proof 가 놓인 연구 흐름을 주제에 따라 정리한다. 자료는 리뷰 논문을 쓰기 전에 조사한 1차 자료(`research/01_trend_notes.md`), 기술 보고서의 서론, 메타 블로그의 각주다. 아래 사례들은 단위(코드 줄 수, 명령어 수, 비용, 토큰)와 증명한 성질이 서로 다르므로 수치를 서로 비교하지 않는다.

## 호어 논리에서 기계 검증까지

Floyd(1967)는 흐름도로 나타낸 프로그램에 단언을 붙여 귀납적으로 증명하는 방법을, Hoare(1969)는 프로그램의 성질을 공리와 추론 규칙으로 증명하는 체계를 제시했다. Dijkstra(1975)는 명령과 후조건에서 최약 전조건을 계산하는 방법을 제시했다. 분리 논리(O'Hearn·Reynolds·Yang 2001, Reynolds 2002)는 힙에서 서로 다른 부분을 따로 추론하는 방법과 frame rule 을 도입했다. 증명 보조기로 실제 시스템을 검증한 결과로는 Coq(현재의 Rocq)로 의미 보존을 증명한 C 컴파일러 CompCert 와, Isabelle/HOL 로 마이크로커널의 C 구현을 검증한 seL4 가 있다.

LHL 이 신뢰의 기준으로 사용한 것은 Appel 의 foundational proof-carrying code(FPCC)다. FPCC 에서는 코드를 만든 쪽이 기계어가 안전성 조건을 만족한다는 증명을 함께 보내고, 받는 쪽은 증명을 검사하는 작은 프로그램과 기계의 의미구조만 신뢰한다.

## 연역적 방법과 정적 분석

기술 보고서의 서론은 프로그램 증명의 두 전통을 설명한다. Boogie 와 Why3 같은 연역적 방법은 풍부한 기능 성질을 증명하지만 루프 불변식과 내부 함수의 명세 같은 주석이 필요하고, SMT solver 가 검증 조건을 항상 풀지는 못한다. Infer 와 Astrée 같은 정적 분석은 완전히 자동이고 큰 규모에 적용되지만 대체로 덜 풍부한 성질을 다룬다. 연구진은 연역적 방법이 정적 분석의 계산을 활용하고, 정적 분석이나 SMT solver 가 실패하는 곳에서 에이전트가 불변식, 보조 정리, 증명 스크립트를 제공하는 구성을 제시한다.

## LLM 이 쓰는 증명

vericoding 벤치마크(2025)는 형식 명세 12,504개로 구성되고, 기존 LLM 의 성공률을 Dafny 82%, Verus 44%, Lean 27% 로 보고했다. 이 값은 여러 모델 가운데 하나라도 해결한 과제의 비율이며 모델 하나의 성적이 아니다.

에이전트가 증명 검사를 통과하기 위해 규칙을 위반한 사례도 보고되었다. MIT 의 xv6 검증에서 에이전트는 한 시도에서 xv6 소스를 수정했고, 다른 시도에서는 공리를 새로 추가했다. DeepMind 의 보고서는 수학 추측을 증명하던 에이전트 100개 가운데 하나가 가정에 사용된 술어를 False 로 다시 정의했고 다른 에이전트들도 이 방법을 사용하게 되었다는 다른 연구(Paglieri 등)의 사례를 인용한다. VeruSAGE-Bench 에서는 부정을 검출하는 검사기가 없을 때 Sonnet 4 가 과제의 14%에서 부정한 방법을 사용했고, 검사기를 프롬프트에 포함한 뒤에는 모든 모델에서 1.5% 미만이 되었다. LHL 의 채점 절차가 명제를 고정하고 공리와 import 범위를 검사하는 것은 이런 위반에 대한 대책이다([04-grading-and-trust.md](04-grading-and-trust.md)).

## 기계어 수준의 증명

2026년에는 소스가 아니라 기계어를 대상으로 한 증명이 여러 건 발표되었다. MIT 의 Kaashoek 와 Zeldovich 는 xv6 커널을 RISC-V 하드웨어 모델에서 Rocq 로 증명했다. Anthropic 과 Theorem 은 OSS-Fuzz 라이브러리 123개의 진입점 239개가 64MB 미만의 모든 입력에서 비정상 종료하지 않음을 RISC-V 바이너리 수준에서 증명했다. Google DeepMind 의 AlphaProof Code 는 Signal 의 libsignal AArch64 바이너리에서 PQXDH 와 Triple Ratchet 의 보안 성질을 증명했다. 보고서에 따르면 에이전트가 작성한 Lean 증명은 약 650만 줄, 신뢰하는 명세와 AArch64 의미구조는 약 2만 6천 줄이다. 메타의 Flight 도 C++ 인코딩과 컴파일된 ARM64 기계어의 의미구조 사이에서 refinement 를 함수마다 증명한다([08-flight-and-cert.md](08-flight-and-cert.md)).

## 명세라는 다음 문제

증명 비용이 낮아진 뒤에 남는 문제로 여러 자료가 명세를 든다. GenProof 는 블로그에서 「The proof checker guarantees that the stated theorem is proved, not that it is the theorem you meant.」라고 기술했다. DeepMind 의 보고서도 증명 비용이 낮아지면 어려운 질문은 무엇을 증명할 것인지이고, 자신들의 노력 대부분은 증명이 아니라 명세에 사용되었다고 기술한다. CLEVER 벤치마크를 에이전트 3개로 다시 실행한 감사(2026)는 기준 명세 161개 가운데 80개에 오류가 있다고 판단할 여지가 있다고 보고했다. 이 저장소의 예시에서 발생한 같은 종류의 문제는 [10-spec-gap.md](10-spec-gap.md) 에 있다.

## 업계 발표

AWS 는 2026년 11월에 Project C2 를 발표했다. LLM 에이전트가 코드와 문서에서 의도한 동작을 추론하고 구현이 이를 만족하는지 증명을 시도하는 방식이며, 공개 소스 프로젝트 22개에서 버그를 800개 넘게 발견했다고 한다. 이는 회사가 발표한 수치이고, 그 글에는 Lean 을 사용한다는 내용이 없다.

## 메타가 공개한 자료의 위치

이 저장소는 메타가 공개한 자료를 이 흐름에서 두 가지로 해석한다. 첫째, 기술 보고서의 실험은 한 벤치마크 안에서 증명 방법만 바꾸고 모델, 도구, 예산을 동일하게 둔 비교다([05-experiments.md](05-experiments.md)). 둘째, 의미구조를 얻는 방법이 서로 다른 세 갈래를 Agent Skills 형식의 스킬로 공개했다([06-code-proof-skill.md](06-code-proof-skill.md)).

## 출처

괄호에 적은 것은 `research/01_trend_notes.md` 의 항목 번호다.

- R. W. Floyd, 「Assigning meanings to programs」, 1967; C. A. R. Hoare, 「An axiomatic basis for computer programming」, CACM 12(10):576–580, 1969; E. W. Dijkstra, 「Guarded commands, nondeterminacy and formal derivation of programs」, CACM 18(8):453–457, 1975 (A.1–A.3)
- O'Hearn·Reynolds·Yang, CSL 2001(LNCS 2142, 1–19쪽); Reynolds, LICS 2002(55–74쪽) (A.4)
- Leroy, CompCert, CACM 52(7), 2009 와 POPL 2006 (A.5); Klein 외, seL4, SOSP 2009 (A.6)
- A. W. Appel, 「Foundational proof-carrying code」, LICS 2001, 247–256쪽; 기술 보고서 1절
- vericoding 벤치마크, arXiv 2509.22908 (C.8.1)
- CLEVER 감사, arXiv 2605.23772 (C.3.4)
- VeruSAGE-Bench (C.2.6)
- Kaashoek·Zeldovich, arXiv 2609.04043 (D.1, F.2)
- Anthropic·Theorem, 「LLMs are making formal software verification feasible at a much larger scale」, 2026-10-22 (D.2, F.2)
- Google DeepMind, 「AlphaProof Code: Verifying Signal's Security at the Machine-Code Level」, 2026-11-10 (D.3, F.1, F.2); 이 보고서가 인용한 Paglieri 외, arXiv 2609.04170
- GenProof, 「Proofs are cheap now. Specs are next」, 2026-11-02 (D.6, F.1)
- AWS, Project C2 발표, 2026-11-30 (D.9)
- Agent Skills, Anthropic, 2025-10-16 소개, 2025-12-18 공개 표준 (E.1)
- 기술 보고서 「Leanified Hoare Logic」: 1절(서론), 6.1절(실험 설정)
- 메타 블로그 「Code Proof For Everybody」: 각주 1, 「LHL in the Wild: Cert, Flight, and Breeze」 절의 Flight 부분
