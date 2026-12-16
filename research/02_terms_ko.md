# 한국어 용어 대조표 — 정형 검증·프로그램 논리·LLM 증명 (말뭉치 기준)

작성 2026-12-17. 말뭉치 `corpus/ko/` 146개 파일, 서로 다른 호스트 29곳(등록 도메인 27곳). 표의 숫자는 `tools/ko_corpus/render_terms_md.py`가 `term_count.py`와 같은 방식으로 센 값이고, 권장 꼴과 설명만 사람이 적었다.

## 0. 한눈에 보기

「판정」은 권장 꼴(또는 그 근거 후보들)이 나온 **학술 파일** 수로 정했다. 학술 3개 파일 이상 = 있음, 1~2개 = 적음, 학술 0개이나 사전·기관·보도·위키·블로그에 있음 = 학술 밖, 어디에도 없음 = 없음. 괄호 안은 사람이 덧붙인 단서다. 「갈림」은 학술 글끼리 꼴이 달라 하나로 모이지 않는 경우에 사람이 붙였고, 그 항목에는 학술 파일 수로만 본 판정도 함께 적었다.

「그중 PDF」는 근거 학술 파일 가운데 글을 PDF 에서 얻은 파일 수다(1.4 참고).

| 영어 개념 | 권장 표기 | 판정 | 근거 학술 파일 | 그중 PDF | 근거 전체 파일 |
|---|---|---|---:|---:|---:|
| Hoare logic | 호어 논리(Hoare logic) | 있음 | 4 | 3 | 5 |
| Hoare triple | 호어 트리플(Hoare triple) | 적음 | 1 | 0 | 1 |
| Hoare rules (inference rules) | 추론 규칙(inference rule)·증명 규칙(proof rule) | 있음(한 저자 몰림) | 7 | 6 | 10 |
| precondition | 전조건(precondition) — 「선행 조건」도 학술 근거가 있음 | 있음(두 꼴) | 7 | 5 | 7 |
| postcondition | 후조건(postcondition) — 「후행 조건」도 학술 근거가 있음 | 있음(두 꼴) | 5 | 4 | 5 |
| loop invariant | 루프 불변식(loop invariant) | 갈림(학술 넷이 모두 다른 꼴) | 4 | 4 | 6 |
| invariant | 불변식(invariant) | 있음 | 3 | 2 | 4 |
| operational semantics | operational semantics(영어 유지). 한국어를 쓰면 실행 의미구조(operational semantics) | 갈림(합의 없음) | 3 | 2 | 3 |
| big-step / small-step semantics | big-step / small-step(영어 유지) | 적음(한 저자) | 2 | 2 | 2 |
| axiomatic semantics | axiomatic semantics(영어 유지). TTA 꼴은 공리적 의미론 | 학술 밖 | 0 | 0 | 1 |
| denotational semantics | denotational semantics(영어 유지). TTA 꼴은 표시적 의미론 | 적음(한 저자) | 1 | 1 | 3 |
| semantics (general) | 의미구조(semantics) | 있음 | 12 | 8 | 13 |
| deep embedding | 깊은 임베딩(deep embedding) — 학술 1편, 영어를 꼭 붙임 | 적음(학술 1) | 1 | 1 | 1 |
| shallow embedding | 얕은 임베딩(shallow embedding) — 학술 1편, 영어를 꼭 붙임 | 적음(학술 1) | 1 | 1 | 1 |
| embedding (logic in prover) | 없음 — 「논리를 Lean 안에 넣는다」 뜻의 한국어 쓰임 없음(가까운 쓰임은 깊은·얕은 임베딩) | 없음 | 0 | 0 | 0 |
| weakest precondition | 최약 전조건(weakest precondition) — 「최약 선행 조건」도 있음 | 있음(두 꼴) | 3 | 3 | 3 |
| verification condition | 검증 조건(verification condition) | 있음 | 3 | 3 | 4 |
| VC generation (VCGen) | 검증 조건 생성기(verification condition generator) | 적음 | 2 | 2 | 2 |
| separation logic | 분리 논리(separation logic) | 있음(ROSAEC 자료만) | 4 | 4 | 4 |
| termination | 종료(termination) — 「종료성」은 0건 | 있음 | 3 | 3 | 4 |
| partial correctness | 부분 정확성(partial correctness) — 학술 근거 없음, 영어를 괄호에 남김 | 학술 밖 | 0 | 0 | 2 |
| total correctness | 총 정확성(total correctness) — 학술 근거 없음, 영어를 괄호에 남김 | 학술 밖 | 0 | 0 | 1 |
| trusted computing base | 신뢰 컴퓨팅 기반(trusted computing base, TCB) | 학술 밖(사전 1) | 0 | 0 | 1 |
| untrusted | 신뢰할 수 없는(untrusted) — 이름표로는 비신뢰(untrusted) | 적음 | 2 | 2 | 5 |
| soundness | 건전성(soundness) — 학술 PL 글은 안전성(soundness)이 더 많음 | 있음(두 꼴, 학술은 안전성 쪽이 많음) | 7 | 6 | 8 |
| completeness | 완전성(completeness) | 있음 | 6 | 6 | 8 |
| relative completeness | 없음 — 영어 relative completeness 유지 | 없음 | 0 | 0 | 0 |
| differential testing | 없음 — 영어 differential testing 유지 | 없음 | 0 | 0 | 0 |
| symbolic execution | 기호 실행(symbolic execution) | 있음 | 6 | 5 | 9 |
| tactic | tactic(영어 유지). 위키 꼴은 전술(tactic) | 학술 밖(위키 1) | 0 | 0 | 2 |
| proof script | 없음 — 영어 proof script 유지 | 없음 | 0 | 0 | 1 |
| SMT solver | SMT solver(영어 그대로). 한국어를 쓰면 SMT 해결기(SMT solver) | 있음(대부분 영어 그대로) | 8 | 6 | 8 |
| interpreter | 인터프리터(interpreter) | 있음 | 4 | 2 | 6 |
| encoding (program into logic) | 인코딩(encoding) — 문장으로는 「논리식으로 변환」 | 있음 | 6 | 4 | 8 |
| formal verification | 정형 검증(formal verification) | 있음 | 13 | 5 | 16 |
| formal methods | 정형 기법(formal methods) | 있음 | 5 | 4 | 8 |
| formal specification | 정형 명세(formal specification) | 있음 | 5 | 3 | 6 |
| specification | 명세(specification) | 있음 | 20 | 14 | 30 |
| proof assistant | 증명 보조기(proof assistant) | 있음 | 6 | 4 | 7 |
| theorem prover | 정리 증명기(theorem prover) | 있음 | 4 | 3 | 5 |
| interactive theorem proving | 없음 — 영어 interactive theorem proving 유지 | 없음 | 0 | 0 | 0 |
| automated theorem proving | 자동 증명(automated theorem proving) | 있음 | 6 | 6 | 6 |
| proof kernel / kernel checking | (Lean) 커널(kernel) — 하는 일을 풀어 쓸 때는 증명 확인기(proof checker) | 적음(학술 1) | 1 | 1 | 2 |
| refinement | 정제(refinement) — 학술 1편, 영어를 꼭 붙임 | 적음 | 1 | 1 | 1 |
| undefined behaviour | 정의되지 않은 동작(undefined behaviour) | 적음 | 1 | 1 | 1 |
| counterexample | 반례(counterexample) | 있음 | 8 | 6 | 10 |
| fuzzing | 퍼징(fuzzing) | 있음 | 6 | 5 | 9 |
| unit test | 단위 테스트(unit test) | 있음(두 꼴) | 5 | 2 | 10 |
| mutation testing | 뮤테이션 테스팅(mutation testing) | 적음 | 2 | 0 | 2 |
| conformance test | 적합성 시험(conformance testing) — 학술 근거 없음 | 학술 밖 | 0 | 0 | 1 |
| certified / verified compiler | 검증된 컴파일러(verified compiler) | 적음 | 1 | 0 | 1 |
| mechanized proof | 정형 증명(formal proof)·기계적 검증(mechanized verification) | 있음 | 5 | 4 | 5 |
| proof obligation | 없음 — 영어 proof obligation 유지 | 없음 | 0 | 0 | 0 |
| correctness (general) | 정확성(correctness) | 있음 | 12 | 6 | 24 |
| correctness proof | 정확성 증명(correctness proof) — 학술 근거 약함 | 학술 밖 | 0 | 0 | 3 |
| concurrency | 동시성(concurrency) | 있음 | 5 | 4 | 7 |
| rely-guarantee | 없음 — 영어 rely-guarantee 유지 | 없음 | 0 | 0 | 0 |
| sequential consistency | 없음 — 영어 sequential consistency 유지 | 없음 | 0 | 0 | 0 |
| data race | 경합(data race) / 자료경합 | 있음 | 3 | 0 | 3 |
| model checking | 모델 체킹(model checking) | 있음(두 꼴) | 10 | 4 | 10 |
| static analysis | 정적 분석(static analysis) | 있음 | 20 | 15 | 26 |
| path traversal vulnerability | 경로 탐색(path traversal) 취약점 — 학술 근거 없음(보안 공지·보도·블로그 꼴) | 학술 밖(기관·보도·블로그) | 0 | 0 | 3 |
| path normalization | 없음 — 영어 path normalization 유지 | 없음 | 0 | 0 | 0 |
| CVE | CVE(약어 그대로) | 있음 | 5 | 5 | 11 |
| patch | 패치(patch) | 있음 | 5 | 5 | 16 |
| coding agent | 코딩 에이전트(coding agent) | 학술 밖 | 0 | 0 | 5 |
| agentic | 에이전틱(agentic) — 보도·기관만 | 학술 밖 | 0 | 0 | 2 |
| large language model | 대규모 언어 모델(LLM) | 있음 | 6 | 4 | 10 |
| hallucination | 환각(hallucination) | 있음 | 3 | 1 | 8 |
| benchmark | 벤치마크(benchmark) | 있음 | 3 | 0 | 6 |
| autoformalization | 자동 형식화(autoformalization) — 학술 1편 | 적음(1편) | 1 | 0 | 1 |
| vibe coding | 바이브 코딩(vibe coding) | 학술 밖 | 0 | 0 | 4 |
| machine code | 기계어(machine code) | 있음 | 3 | 3 | 5 |
| refinement proof | 없음 — 영어 refinement 유지 | 없음 | 0 | 0 | 0 |
| memory safety | 메모리 안전성(memory safety) | 있음 | 3 | 3 | 3 |
| tool names | Lean·Coq·Isabelle·CompCert 는 영어 그대로 | 있음 | 3 | 0 | 9 |
| checker / validator (proof or result checking) | 검증기(verifier) / 검산기(validator) | 있음 | 11 | 11 | 14 |
| program verification | 프로그램 검증(program verification) | 있음 | 12 | 8 | 14 |
| abstract interpretation | 요약 해석(abstract interpretation) | 있음 | 11 | 9 | 12 |
| proof (general) | 증명(proof) | 있음 | 36 | 27 | 58 |
| lemma | 보조정리(lemma) | 적음 | 1 | 1 | 2 |
| formalization | 정형화(formalization) / 형식화(수학 형식화) | 있음(두 꼴) | 7 | 3 | 13 |
| type system | 타입 시스템(type system) | 있음 | 8 | 8 | 9 |
| dependent type | 의존 타입(dependent type) — 위키 1 | 학술 밖(위키 1) | 0 | 0 | 1 |
| assertion | assertion(영어 유지). 한국어를 쓰면 단언(assertion) | 갈림(학술 1편씩) | 1 | 1 | 1 |
| false positive / negative | 오탐(false positive) / 미탐(false negative) | 있음 | 7 | 7 | 11 |
| regression test | 회귀 테스트(regression test) | 적음 | 1 | 0 | 5 |
| test case | 테스트 케이스(test case) | 있음 | 11 | 7 | 16 |
| vulnerability | 취약점(vulnerability) | 있음 | 19 | 15 | 38 |
| bug | 버그(bug) / 결함(defect) / 오류(error) | 있음 | 13 | 9 | 27 |
| memory model | 메모리 모델(memory model) | 있음 | 3 | 1 | 3 |
| intermediate representation | 중간 언어(intermediate language) / 중간 표현 | 있음 | 7 | 7 | 7 |
| test harness | 하네스(harness) | 학술 밖(학술 1편은 「하니스」) | 0 | 0 | 4 |
| coverage | 커버리지(coverage) | 있음 | 6 | 5 | 11 |
| prompt | 프롬프트(prompt) | 있음 | 6 | 4 | 17 |
| agent | 에이전트(agent) | 적음 | 2 | 1 | 14 |
| reasoning | 추론(reasoning) | 있음 | 17 | 12 | 28 |
| open source | 오픈소스(open source) | 있음 | 12 | 9 | 25 |
| certificate (proof cert) | 증명 인증서(proof certificate) — 보도 1 | 학술 밖(보도 1) | 0 | 0 | 1 |
| simulation (compiler proof) | 시뮬레이션(simulation) — 증명 뜻은 학술 1편 | 적음 | 1 | 0 | 1 |
| crash | 크래시(crash) | 있음 | 5 | 4 | 5 |

## 1. 말뭉치와 세는 방법

### 1.1 파일 구성

| 무리 | 뜻 | 파일 수 |
|---|---|---:|
| 학술(A) | KCI·KoreaScience·ScienceON 논문(초록 또는 본문)과 보고서 요약, 정보과학회지 특집원고, 대학 강의·워크숍 발표 자료, ROSAEC 소식지, 고등과학원 HORIZON | 80 |
| 용어사전(D) | TTA 정보통신용어사전 표제어, 서울대 ROPAS 「번역 용례」(정해 둔 말이라 본문 쓰임과 따로 셈) | 27 |
| 기관(I) | ETRI 전자통신동향분석, KISA 가이드·보호나라, NIA 용어 해설, SPRi 보고서 | 10 |
| 보도(N) | 디지털데일리·디지털투데이·지디넷코리아·블로터·바이라인네트워크·전자신문 | 9 |
| 위키(W) | 한국어 위키백과 | 12 |
| 블로그(B) | 회사 기술 블로그(안랩·카카오페이·LY·삼성SDS·토스·우아한형제들)와 수업 필기 블로그 1 | 8 |

사이트(호스트별 파일 수, `www.` 뺌, 웹 아카이브 사본은 원 주소로 셈):

koreascience.kr 31, terms.tta.or.kr 26, kci.go.kr 18, ko.wikipedia.org 12, rosaec.snu.ac.kr 11, kwangkeunyi.snu.ac.kr 10, scienceon.kisti.re.kr 4, ropas.snu.ac.kr 3, spri.kr 3, techblog.lycorp.co.jp 2, ettrends.etri.re.kr 2, horizon.kias.re.kr 2, kisa.or.kr 2, ddaily.co.kr 2, digitaltoday.co.kr 2, zdnet.co.kr 2, nia.or.kr 2, asec.ahnlab.com 1, js970.github.io 1, tech.kakaopay.com 1, samsungsds.com 1, toss.tech 1, techblog.woowahan.com 1, boho.or.kr 1, bloter.net 1, byline.network 1, etnews.com 1, kihongheo.kaist.ac.kr 1, prl.korea.ac.kr 1

### 1.2 세는 방법

- 띄어쓰기와 줄바꿈은 무시하고 센다(「정형 검증」과 「정형검증」을 한 후보로 셈). 다만 후보에 없는 자리의 공백은 그 말이 낱말 첫머리에서 시작할 때만 받는다(「특정 제품」 속 「정제」, 「이미 탐색」 속 「미탐」을 막음). 참고문헌 줄은 뺀다. 그래서 띄어쓰기만 다른 후보는 표에서 한 줄로 합쳐 「·」로 이었다(「보안 약점·보안약점」).
- 한 파일 안에서 똑같이 되풀이된 줄(슬라이드 빌드, 쪽 머리글)은 한 번만 센다.
- 「검증기」처럼 「-기」로 끝나는 후보는 「검증 기법」「증명 기술」 안에서 잡히지 않게 막았다. 「전조건」「후조건」은 「사전 조건」「사후 조건」 안에서 잡히지 않게 막았다.
- 「영어 병기 파일」은 그 후보 바로 뒤에 괄호 영어(「호어 논리(Hoare logic)」, 「(영어: …)」)가 한 번이라도 붙은 파일 수다.
- 「한국어 줄 속 영어」는 한글이 든 줄 안에서 영어 이름이 나온 수다. KCI 화면의 영문 초록·영문 키워드 줄은 세지 않았다.
- 장르 칸 숫자는 **파일 수**다. `·`은 0.
- 예문은 파일의 글을 그대로 옮겼다(앞의 글머리 기호만 뺌). 예문 속 「 / 」는 PDF 에서 뽑은 글의 줄바꿈 자리다. 그 자리에 띄어쓰기가 있었는지는 알 수 없어 손대지 않았다.

### 1.3 읽을 때 주의할 점

- KCI 파일은 초록만 있다(호어 논리 논문 1편만 KCI 원문 보기 화면의 본문 전체). KoreaScience 파일은 주소가 `.page` 면 초록, `.pdf` 면 본문이다(스캔본 가운데 정보과학회지 2010·정보과학회논문지 2002 는 일부 절만 옮겼고, 옮긴 범위를 파일 둘째 줄에 적었다). ScienceON 파일은 보고서 화면의 요약이다. 초록만 있는 논문은 본문에서 쓴 용어가 빠졌을 수 있다.
- 학술 파일 가운데 서울대 이광근 강의·발표와 ROSAEC(서울대 소프트웨어무결점연구센터) 자료가 많다. 「의미구조」 계열, 「안전성(soundness)」, 「실행기」, 「검산기」는 이 무리의 말이라는 점을 함께 본다. 「안전성(soundness)」은 고려대 오학주·KAIST 허기홍 자료에도 있지만, 두 사람도 ROSAEC 소식지 2011·2012 에 서울대학교 소속 발표자로 나온다. 「최약 전조건」은 인하대 한 연구실, 「분리 논리」는 ROSAEC 자료에만 있다.
- 위키백과 문서 일부(표시적 의미론 등)는 영어판을 옮긴 흔적이 있어 근거로 약하다. 기계 번역으로 보이는 문서 (동작적 의미론, 공리적 의미론, 의미론 (컴퓨터 과학))는 말뭉치에 넣지 않았다.
- 고등과학원 HORIZON 「수학, 인공지능, 그리고 형식화」 연재는 문장 교정에 Claude 를 썼다고 밝힌다.
- 일반어와 겹치는 후보(전제 조건, 정제, 안전성, 불변성, 커널, 내장, 명세, 경합)는 뜻을 따로 확인했다(각 항목 설명).
- TTA 바이브 코딩 항목의 「형식 검증」 1건은 「이메일 형식 검증」(입력 형식 확인)이다. TTA 에는 TCB 가 「태스크 제어 블록」인 항목도 있다(드론 논문의 TCB 도 이 뜻이라 세지 않음).
- 웹 검색 할당량이 떨어진 뒤에는 검색을 쓰지 않고 알려진 주소, 학술지 목차, 사전 표제어 화면, 강의 페이지 링크만 따라가 모았다.

### 1.4 PDF 에서 얻은 글

- 146개 파일 가운데 49개는 글을 PDF 에서 얻었다(학술 45, 기관 4). 부록 목록에 [PDF] 로 표시했다.
- 방법: 공개된 PDF 를 HTTP 로 받아 디스크에 쓰지 않고 메모리에서 글만 뽑았다(`fetch_save.py`, pdfminer). 이 가운데 5개([PDF·OCR] 표시)는 글자 층이 없는 스캔본이라, 메모리에서 쪽 그림(PNG)만 그려 Windows 내장 OCR 로 읽고, 쪽 그림과 대조해 손으로 고쳐 적었다(한 문단을 한 줄로). PDF 파일 자체는 저장하지 않았다.
- 이 PC 의 규칙(「받은 PDF 는 저장하기 전에 메모리에서 본문과 쪽 그림만 뽑는다. 보호(/Encrypt)된 PDF 는 본문을 뽑지 않는다」)에 따른 방법이다. 2026-12-17 에 출처 PDF 를 모두 다시 받아 메모리에서 확인했더니 /Encrypt 가 있는 파일은 없었다. 이제 `fetch_save.py` 는 빈 암호로 열리는 /Encrypt 파일도 보호된 것으로 보고 뽑지 않는다.
- 나머지 파일은 HTML 화면(논문 초록 화면, 사전 표제어, 보도, 블로그, 위키백과, 웹 아카이브 사본), KCI 원문 보기의 XML 본문 1편, NIA 가 PDF 와 함께 올린 마크다운(.md) 원문 2편에서 얻었다.

## 2. 핵심 프로그램 논리·의미구조 용어 (먼저 요청받은 것)

### 2.1 Hoare logic

- **권장: 호어 논리(Hoare logic)** — 판정 있음
- 학술 파일 넷 중 KCI 2020(이계식·김화정)만 「호어 논리」로 쓰고, ROSAEC 발표 둘(POSTECH 박종현 2011, 박성우 2014)과 정보과학회지 2016(서울대 허충길, 「관계형 Hoare 논리」)은 「Hoare 논리」로 쓴다. 위키도 「호어 논리」. 「호아 논리」「호어 로직」은 0건이다. 한글로 적은 학술 쓰임은 한 편이므로 처음 쓸 때 영어를 붙인다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 호어 논리 | 25 | 2 | 1 | · | · | · | 1 | · | 2 |
| Hoare 논리 | 4 | 3 | 3 | · | · | · | · | · | 0 |
| 플로이드-호어 논리 | 1 | 1 | · | · | · | · | 1 | · | 1 |
| (영어) Hoare logic | 12 | 3 | 2 | · | · | · | 1 | · | 0 |
| (한국어 줄 속 영어) hoare logic / floyd-hoare | 13 | 4 | 3 | · | · | · | 1 | · | 한국어 뒤 괄호 5 |

찾았으나 0건: 호아 논리, 호어 로직

근거 학술 파일: `kci_hoare_logic_curry_howard`, `ksci_kiise_mag_compiler_translation_validation_2016`, `univ_rosaec_framac_talk_2011`, `univ_rosaec_separation_logic_prover_talk_2014`

예문:
- 「호어 논리는 C언어 계의 명령형 프로그래밍 언어를 대상으로 작동한다.」 — `kci_hoare_logic_curry_howard` (학술)
- 「우리가 LLVM의 다양한 최적화 알고리즘을 분석한 결과에 따르면 거의 모든 최적화 과정이 관계형 Hoare 논리를 이용하여 검산이 가능할 것으로 보인다.」 — `ksci_kiise_mag_compiler_translation_validation_2016` (학술)

영어 병기: 권장 꼴이 나온 파일 5개 중 2개가 괄호 영어를 붙였다(일부만 붙인다).

### 2.2 Hoare triple

- **권장: 호어 트리플(Hoare triple)** — 판정 적음
- 학술 쓰임은 KCI 2020(이계식·김화정) 한 편의 「호어 트리플(Hoare triples)」뿐이다. 위키는 「호어 세 쌍」을 쓴다. 「삼중항」「삼중쌍」은 0건이다. 한 편뿐이므로 처음 쓸 때 영어를 꼭 붙인다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 호어 세 쌍 | 15 | 1 | · | · | · | · | 1 | · | 1 |
| 호어 트리플 | 12 | 1 | 1 | · | · | · | · | · | 1 |
| (영어) Hoare triple | 3 | 2 | 1 | · | · | · | 1 | · | 0 |
| (한국어 줄 속 영어) hoare triple | 2 | 2 | 1 | · | · | · | 1 | · | 한국어 뒤 괄호 2 |

찾았으나 0건: 호어 삼중쌍, 호어 삼중항, Hoare 삼중항, Hoare 트리플, 삼중항

근거 학술 파일: `kci_hoare_logic_curry_howard`

예문:
- 「호어 논리에 포함된 호어 규칙(Hoare rules)은 호어 트리플(Hoare triples)을 기본 논리식으로 사용하며, 연속되는 명령문을 호어 트리플 사이의 추론관계로 묘사한다.」 — `kci_hoare_logic_curry_howard` (학술)

영어 병기: 권장 꼴이 나온 파일 1개 중 1개가 괄호 영어를 붙였다(대개 붙인다).

### 2.3 Hoare rules (inference rules)

- **권장: 추론 규칙(inference rule)·증명 규칙(proof rule)** — 판정 있음(한 저자 몰림)
- 학술 일곱 가운데 다섯이 서울대 이광근 강의다: 「증명 규칙」 셋(「증명규칙inference rules, proof rules」 등)과 「추론 규칙」 둘(「추론규칙(inference rules)」, 타입 추론 규칙). 나머지 둘은 정보과학회지 2016(허충길)의 「추론 규칙(Inf Rulei)」(검산기에 넣는 규칙)과 KCI 2020의 「호어 규칙(Hoare rules)」. 「추론 규칙」은 TTA(형식 의미론 항목)와 위키 호어 논리 문서에도 있어 사전·위키·강의에 두루 있다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 호어 규칙 | 4 | 2 | 1 | · | · | · | 1 | · | 2 |
| 추론 규칙 | 25 | 6 | 3 | 1 | · | · | 2 | · | 2 |
| 증명 규칙 | 8 | 3 | 3 | · | · | · | · | · | 1 |
| (한국어 줄 속 영어) hoare rule / inference rule | 7 | 6 | 5 | · | · | · | 1 | · | 한국어 뒤 괄호 4 |

근거 학술 파일: `kci_hoare_logic_curry_howard`, `ksci_kiise_mag_compiler_translation_validation_2016`, `univ_snu_pl_theory_slides_0_0_logic`, `univ_snu_pl_theory_slides_2_2_static_semantics_soundness`, `univ_snu_program_analysis_note1_induction_soundness`, `univ_snu_program_analysis_note3_operational`, `univ_snu_program_analysis_tb5_type_based_soundness`

예문:
- 「이후 이 최적화 이유를 이해하는 특별한 추론 규칙(Inf Rulei)을 정의하고 이 규칙이 옳음을 증명한 후 일반 검산기에 장착한다.」 — `ksci_kiise_mag_compiler_translation_validation_2016` (학술)
- 「증명 규칙(inference rule): 프로그램 구조마다 하나 이상 씩」 — `univ_snu_program_analysis_note3_operational` (학술, 문장이 아닌 항목)

영어 병기: 권장 꼴이 나온 파일 10개 중 5개가 괄호 영어를 붙였다(대개 붙인다).

### 2.4 precondition

- **권장: 전조건(precondition) — 「선행 조건」도 학술 근거가 있음** — 판정 있음(두 꼴)
- 학술 쓰임이 두 꼴로 갈린다. 「전조건」 넷: 인하대 유원희 연구실 검증 조건 논문 두 편, 한양대 정승철 ROSAEC 발표(2013), ROSAEC 소식지 2012. 「선행 조건」 셋: KCI 2020 호어 논리 논문(이계식·김화정), 정보과학회논문지 2002(정인상 외, 명세 기반 슬라이싱), 정보과학회논문지 2017(KAIST 김윤호·김문주, 「함수 선행 조건」). 파일 수와 「최약 전조건」과의 짝을 보아 「전조건」을 권하되, 「선행 조건」을 써도 근거가 있다. 위키 호어 논리 문서는 「전제 조건(precondition)」, 블로그 수업 필기는 「사전조건(precondition)」을 쓴다. 「전제 조건」의 학술 1건은 퍼징 하니스 논문의 「함수 호출에 필요한 전제 조건」(함수 명세의 일부)이라 뜻이 가깝지만 영어를 붙이지 않았다. 위키 퍼징 문서와 회사 블로그의 「전제 조건」은 일반 뜻이다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 사전 조건 | 7 | 1 | · | · | · | · | · | 1 | 1 |
| 전제 조건 | 14 | 4 | 1 | · | · | · | 2 | 1 | 1 |
| 선행 조건 | 23 | 3 | 3 | · | · | · | · | · | 1 |
| 전조건 | 36 | 4 | 4 | · | · | · | · | · | 2 |
| (한국어 줄 속 영어) pre-condition | 11 | 9 | 6 | · | 1 | · | 1 | 1 | 한국어 뒤 괄호 4 |

찾았으나 0건: 선조건, 사전 상태

근거 학술 파일: `kci_hoare_logic_curry_howard`, `ksci_android_kernel_unit_test_generation`, `ksci_bytecode_vc_birs`, `ksci_kiise_spec_based_slicing_wp_2002`, `ksci_vc_visualization_gml`, `univ_rosaec_concurrent_program_verifier_talk_2013`, `univ_snu_rosaec_newsletter_2012`

예문:
- 「기본경로의 / 시작점은 함수 전조건(requires 절)이나 루프 불변자일 수 / 있고 기본경로의 끝점은 루프 불변자, 단언(assert), 또는 함 / 수 후조건(ensures 절)이 될 수 있다.」 — `ksci_bytecode_vc_birs` (학술)
- 「명세 C는 선행-후행 조건 쌍 (P,Q)로 표현된다.」 — `ksci_kiise_spec_based_slicing_wp_2002` (학술)

영어 병기: 권장 꼴이 나온 파일 7개 중 3개가 괄호 영어를 붙였다(일부만 붙인다).

### 2.5 postcondition

- **권장: 후조건(postcondition) — 「후행 조건」도 학술 근거가 있음** — 판정 있음(두 꼴)
- 「전조건」을 쓰는 학술 파일 셋(인하대 BIRS 논문, 한양대 ROSAEC 발표, ROSAEC 소식지 2012)이 「후조건」을 쓰고, 「선행 조건」을 쓰는 KCI 2020과 정보과학회논문지 2002가 「후행 조건」을 쓴다. 전조건 쪽과 짝을 맞춘다. 위키·블로그는 「사후 조건」.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 사후 조건 | 15 | 2 | · | · | · | · | 1 | 1 | 2 |
| 후조건 | 17 | 3 | 3 | · | · | · | · | · | 0 |
| 후행 조건 | 14 | 2 | 2 | · | · | · | · | · | 1 |
| (한국어 줄 속 영어) post-condition | 6 | 5 | 3 | · | · | · | 1 | 1 | 한국어 뒤 괄호 2 |

찾았으나 0건: 사후 상태

근거 학술 파일: `kci_hoare_logic_curry_howard`, `ksci_bytecode_vc_birs`, `ksci_kiise_spec_based_slicing_wp_2002`, `univ_rosaec_concurrent_program_verifier_talk_2013`, `univ_snu_rosaec_newsletter_2012`

예문:
- 「실제로는 오류가 나지 않기 / 위한 전조건과 프로그램의 실행 결과를 말하는 후조건을 유추하는 방향은 다르지만, 대부분의 경우는 / 한방향으로 유추해도 큰 문제가 없다.」 — `univ_snu_rosaec_newsletter_2012` (학술)
- 「후행 조건 Q는 출력 변수들에 관한 술어로써 슬라이싱이 목표로 하는 컴포넌트의 행위에 대한 요구사항들을 표현한다.」 — `ksci_kiise_spec_based_slicing_wp_2002` (학술)

영어 병기: 권장 꼴이 나온 파일 5개 중 1개가 괄호 영어를 붙였다(일부만 붙인다).

### 2.6 loop invariant

- **권장: 루프 불변식(loop invariant)** — 판정 갈림(학술 넷이 모두 다른 꼴) (근거 후보의 학술 파일 수로만 보면 「있음」)
- 학술 쓰임은 네 편이고 꼴이 모두 다르다: ROSAEC 소식지 2011은 「루프 불변식」·「반복문 불변식」, 인하대 BIRS 논문은 「루프 불변자」, 정보과학회논문지 2002(정인상 외)는 「루프 인베리언트(loop invariant)」, 고려대 오학주 강의(2022)는 「반복문 불변 성질 (Invariant)」. 위키 루프 불변성 문서는 「루프 불변성」(문서 이름)·「루프 불변자」·「루프 불변량」을 섞어 쓰고, 호어 논리 문서는 「반복 불변량(loop invariant)」을 쓴다. invariant 자체는 학술에서 「불변식」이 가장 많으므로(아래) 「루프 불변식」을 권한다. 영어를 꼭 붙인다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 루프 불변식 | 4 | 2 | 1 | · | · | · | · | 1 | 1 |
| 루프 불변량 | 2 | 1 | · | · | · | · | 1 | · | 0 |
| 루프 불변성 | 3 | 1 | · | · | · | · | 1 | · | 0 |
| 루프 불변자 | 13 | 2 | 1 | · | · | · | 1 | · | 1 |
| 반복 불변량 | 3 | 1 | · | · | · | · | 1 | · | 1 |
| 반복문 불변식 | 3 | 1 | 1 | · | · | · | · | · | 0 |
| 반복문 불변 성질 | 1 | 1 | 1 | · | · | · | · | · | 1 |
| 루프 인베리언트 | 2 | 1 | 1 | · | · | · | · | · | 1 |
| (한국어 줄 속 영어) loop invariant | 4 | 3 | 1 | · | · | · | 2 | · | 한국어 뒤 괄호 4 |

찾았으나 0건: 반복 불변식

근거 학술 파일: `ksci_bytecode_vc_birs`, `ksci_kiise_spec_based_slicing_wp_2002`, `univ_korea_cose212_program_analysis`, `univ_snu_rosaec_newsletter_2011`

예문:
- 「기존에 있는 여러 기술을 조합하여 어떻게 루프 불변식을 찾을 수 / 있는지 보여주는 연구입니다.」 — `univ_snu_rosaec_newsletter_2011` (학술)
- 「이 경우 주어진 선행 조건 p는 S의 수행 전후에 언제나 만족하는 루프 인베리언트(loop invariant)이다.」 — `ksci_kiise_spec_based_slicing_wp_2002` (학술)

영어 병기: 권장 꼴이 나온 파일 6개 중 4개가 괄호 영어를 붙였다(대개 붙인다).

### 2.7 invariant

- **권장: 불변식(invariant)** — 판정 있음
- 「불변식」 학술 셋은 KCI 2020 호어 논리 논문, 한양대 ROSAEC 발표, ROSAEC 소식지 2011. 영어 invariant 를 그대로 쓰는 학술 파일이 더 많다(표의 「(영어) invariant」 줄). ROPAS 번역 용례는 invariant 를 「불변성질」로 옮기고, 고려대 오학주 강의도 「불변 성질」을 쓴다. 「불변성」의 학술 1건은 Rust 논문의 「Rust의 수명 및 불변성 개념」으로 프로그램 논리의 invariant 와 뜻이 다르다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 불변식 | 24 | 4 | 3 | · | · | · | · | 1 | 1 |
| 불변량 | 6 | 3 | 1 | · | · | · | 2 | · | 1 |
| 불변성(「불변 성질」 뺌) | 7 | 2 | 1 | · | · | · | 1 | · | 0 |
| 불변 성질 | 3 | 2 | 1 | 1 | · | · | · | · | 1 |
| 인베리언트 | 2 | 1 | 1 | · | · | · | · | · | 1 |
| (영어) invariant | 43 | 11 | 8 | 1 | · | · | 2 | · | 0 |
| (한국어 줄 속 영어) invariant | 8 | 6 | 4 | · | · | · | 2 | · | 한국어 뒤 괄호 1 |

찾았으나 0건: 불변 조건, 불변 속성

근거 학술 파일: `kci_hoare_logic_curry_howard`, `univ_rosaec_concurrent_program_verifier_talk_2013`, `univ_snu_rosaec_newsletter_2011`

예문:
- 「이를 위해 반복 과정에서 항상 참이어야 하는 불변식 I를 사용하였으며, B 는 조건식을 나타낸다.」 — `kci_hoare_logic_curry_howard` (학술)

영어 병기: 권장 꼴이 나온 파일 4개 중 1개가 괄호 영어를 붙였다(일부만 붙인다).

### 2.8 operational semantics

- **권장: operational semantics(영어 유지). 한국어를 쓰면 실행 의미구조(operational semantics)** — 판정 갈림(합의 없음) (근거 후보의 학술 파일 수로만 보면 「있음」)
- 학술 쓰임은 있으나 파일마다 꼴이 다르다: 서울대 이광근 2025 슬라이드 「실행 의미구조」, 같은 저자 2026 강의노트 「과정을 드러내는 의미구조」, 정보과학회논문지 2010(신승철) 주제어 「동작 의미구조」(본문의 「자연 의미구조」는 natural semantics). TTA는 「운용 의미론」 표제어와 「조작적 의미론」(형식 의미론 항목), ROPAS 번역 용례는 「실행과정을 생각하는 의미구조」, 위키는 「연산 의미론」. 합의된 한국어가 없다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 조작적 의미론 | 1 | 1 | · | 1 | · | · | · | · | 0 |
| 연산 의미론 | 1 | 1 | · | · | · | · | 1 | · | 1 |
| 동작 의미구조 | 1 | 1 | 1 | · | · | · | · | · | 0 |
| 운용 의미론 | 1 | 1 | · | 1 | · | · | · | · | 0 |
| 실행 의미구조 | 1 | 1 | 1 | · | · | · | · | · | 0 |
| 과정을 드러내는 의미구조 | 1 | 1 | 1 | · | · | · | · | · | 1 |
| 실행과정을 생각하는 의미구조 | 1 | 1 | · | 1 | · | · | · | · | 0 |
| 자연 의미구조 | 1 | 1 | 1 | · | · | · | · | · | 0 |
| (한국어 줄 속 영어) operational semantics / natural semantics | 7 | 5 | 2 | 1 | · | · | 1 | 1 | 한국어 뒤 괄호 2 |

찾았으나 0건: 연산적 의미론, 동작 의미론, 동작적 의미론, 운영 의미론, 작동 의미론, 구조적 연산 의미론, 자연 의미론

근거 학술 파일: `ksci_ld_semantics_coq`, `univ_snu_pl_theory_slides_0_1_semantics`, `univ_snu_program_analysis_note3_operational`

예문:
- 「과정을 드러내는, 실행 의미구조operational semantics」 — `univ_snu_pl_theory_slides_0_1_semantics` (학술, 문장이 아닌 항목)
- 「과정을 드러내는 의미구조(operational semantics)」 — `univ_snu_program_analysis_note3_operational` (학술, 문장이 아닌 항목)

영어 병기: 권장 꼴이 나온 파일 3개 중 1개가 괄호 영어를 붙였다(일부만 붙인다).

### 2.9 big-step / small-step semantics

- **권장: big-step / small-step(영어 유지)** — 판정 적음(한 저자)
- 서울대 이광근 강의노트 두 편뿐이다: 강의노트 3의 「큰 보폭으로(big-step operational semantics)」·「작은 보폭으로(small-step operational semantics)」, tb-5의 「큰 보폭」·「좁은 보폭」. 한 저자의 꼴이므로 영어를 그대로 둔다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 큰 보폭 | 3 | 2 | 2 | · | · | · | · | · | 0 |
| 작은 보폭 | 3 | 1 | 1 | · | · | · | · | · | 0 |
| 좁은 보폭 | 1 | 1 | 1 | · | · | · | · | · | 0 |
| (한국어 줄 속 영어) big-step / small-step | 2 | 1 | 1 | · | · | · | · | · | 한국어 뒤 괄호 2 |

찾았으나 0건: 큰 단계 의미론, 작은 단계 의미론, 빅스텝, 스몰스텝

근거 학술 파일: `univ_snu_program_analysis_note3_operational`, `univ_snu_program_analysis_tb5_type_based_soundness`

예문:
- 「큰 보폭으로(big-step operational semantics)」 — `univ_snu_program_analysis_note3_operational` (학술, 문장이 아닌 항목)
- 「작은 보폭으로(small-step operational semantics)」 — `univ_snu_program_analysis_note3_operational` (학술, 문장이 아닌 항목)

영어 병기: 권장 꼴이 나온 파일 2개 중 0개가 괄호 영어를 붙였다(붙인 곳이 없다).

### 2.10 axiomatic semantics

- **권장: axiomatic semantics(영어 유지). TTA 꼴은 공리적 의미론** — 판정 학술 밖
- 학술 쓰임은 찾지 못했다. TTA 「형식 의미론」 항목이 「공리적 의미론」, 위키(표시적 의미론 문서)가 「공리적인 의미론」. 블로그 수업 필기는 영어 Axiomatic Semantics 를 그대로 쓴다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 공리적 의미론 | 1 | 1 | · | 1 | · | · | · | · | 0 |
| 공리적인 의미론 | 1 | 1 | · | · | · | · | 1 | · | 1 |
| (한국어 줄 속 영어) axiomatic semantics | 3 | 2 | · | · | · | · | 1 | 1 | 한국어 뒤 괄호 1 |

찾았으나 0건: 공리 의미론, 공리적 의미구조, 공리 의미구조

예문:
- 「㉡공리적 의미론:공리적인 논리 체계(공리와 추론 규칙)로부터 의미 기술을 부여받는 것.」 — `tta_term_formal_semantics` (용어사전, 문장이 아닌 항목)

영어 병기: 권장 꼴이 나온 파일 1개 중 0개가 괄호 영어를 붙였다(붙인 곳이 없다).

### 2.11 denotational semantics

- **권장: denotational semantics(영어 유지). TTA 꼴은 표시적 의미론** — 판정 적음(한 저자)
- 학술 쓰임은 서울대 이광근 슬라이드의 「무엇 의미구조」 하나다. TTA 표제어는 「표시적 의미론」, 위키 문서 이름도 「표시적 의미론」(본문은 「표시론적 의미론」)인데 영어판 첫머리를 옮긴 짧은 글이다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 표시적 의미론 | 2 | 2 | · | 2 | · | · | · | · | 0 |
| 표시론적 의미론 | 3 | 1 | · | · | · | · | 1 | · | 1 |
| 무엇 의미구조 | 3 | 1 | 1 | · | · | · | · | · | 0 |
| 고정점 의미구조 | 2 | 1 | 1 | · | · | · | · | · | 0 |
| (한국어 줄 속 영어) denotational semantics | 6 | 4 | 1 | 1 | · | · | 1 | 1 | 한국어 뒤 괄호 1 |

찾았으나 0건: 표시 의미론, 지시적 의미론, 외연적 의미론, 표기적 의미론, 표시 의미구조, 궁극을 드러내는 의미구조

근거 학술 파일: `univ_snu_pl_theory_slides_0_1_semantics`

예문:
- 「뭐냐를 드러내는, 무엇 의미구조denotational semantics」 — `univ_snu_pl_theory_slides_0_1_semantics` (학술, 문장이 아닌 항목)
- 「㉣표시적 의미론:언어의 구성 요소로부터 어느 수학적 실체(정수, 집합, 함수 등)에 대한 사상(寫像)으로서 의미를 정의하는 입장.」 — `tta_term_formal_semantics` (용어사전, 문장이 아닌 항목)

영어 병기: 권장 꼴이 나온 파일 3개 중 0개가 괄호 영어를 붙였다(붙인 곳이 없다).

### 2.12 semantics (general)

- **권장: 의미구조(semantics)** — 판정 있음
- 학술 PL 문헌은 「의미구조」가 많다. 서울대·ROSAEC 계열이 대부분이지만 KCI CompCert 논문(김용현·허충길)과 정보과학회논문지 2010(신승철)도 같은 꼴(「의미 구조」 포함)이다. 「의미론」은 TTA·위키와 일부 논문. 이광근의 2024 발표는 「의미론」과 「의미구조」를 구별해 쓰자고 한다. 꾸밈말 「의미론적」은 세지 않았다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 의미론(「의미론적」 뺌) | 25 | 8 | 3 | 3 | · | · | 2 | · | 3 |
| 의미구조 | 53 | 13 | 12 | 1 | · | · | · | · | 4 |
| 의미정의 | 4 | 3 | 3 | · | · | · | · | · | 0 |
| 시맨틱스 | 1 | 1 | 1 | · | · | · | · | · | 0 |
| 형식 의미 | 1 | 1 | · | 1 | · | · | · | · | 0 |
| (한국어 줄 속 영어) semantics | 46 | 18 | 13 | 3 | · | · | 1 | 1 | 한국어 뒤 괄호 6 |

근거 학술 파일: `kci_intptr_memory_model_compcert`, `ksci_ld_semantics_coq`, `scion_cps_code_level_formal_verification`, `univ_kaist_pl_meets_ml_talk`, `univ_rosaec_js_semantics_mechanized_talk_2013`, `univ_snu_pl_theory_slides_0_1_semantics`, `univ_snu_program_analysis_course`, `univ_snu_program_analysis_note3_operational`, `univ_snu_ropas_maso_bugfinding_2002`, `univ_snu_rosaec_newsletter_2011`, `univ_snu_rosaec_newsletter_2012`, `univ_snu_sigpl_history_easyword_talk`

예문:
- 「PLC 프로그램 분석과 검증을 위한 연구에서 우선적으로 해야 할 일은 PLC 프로그래밍 언어의 의미구조를 정형적으로 제시하는 것이다.」 — `ksci_ld_semantics_coq` (학술)
- 「그 의미구조(semantics)를 정의하는 데도 이런 저런 의견이 부닥쳤다.」 — `univ_snu_rosaec_newsletter_2012` (학술)

영어 병기: 권장 꼴이 나온 파일 13개 중 4개가 괄호 영어를 붙였다(일부만 붙인다).

### 2.13 deep embedding

- **권장: 깊은 임베딩(deep embedding) — 학술 1편, 영어를 꼭 붙임** — 판정 적음(학술 1)
- 정보과학회지 2018 특집원고(신승철, 코드마인드) 한 편이 「얕은 임베딩(shallow embedding)과 깊은 임베딩(deep embedding)」으로 쓴다. 이 글은 Haskell 안에 DSL 을 넣는 방법(내장형 DSL)을 말하며, 구문을 새 타입(추상구문트리)으로 정의하는 쪽이 깊은 임베딩이다. 증명기 안에 논리나 프로그래밍 언어를 넣는다는 뜻으로 쓴 한국어 글은 찾지 못했다. 이 파일은 스캔본 PDF 를 OCR 로 읽은 것이다(1.4).

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 깊은 임베딩 | 6 | 1 | 1 | · | · | · | · | · | 1 |
| (한국어 줄 속 영어) deep(ly) embedd… | 1 | 1 | 1 | · | · | · | · | · | 한국어 뒤 괄호 1 |

찾았으나 0건: 깊은 내장, 심층 임베딩, 딥 임베딩, 깊은 삽입

근거 학술 파일: `ksci_kiise_mag_embedded_dsl_shallow_deep_embedding_2018`

예문:
- 「깊은 임베딩의 경우 내장형 DSL의 구문을 Haskell 타입으로 정의하고 추상구문트리를 데이터로 저장하거나 처리할 수 있기 때문에 코드 생성에 적합하다.」 — `ksci_kiise_mag_embedded_dsl_shallow_deep_embedding_2018` (학술)

영어 병기: 권장 꼴이 나온 파일 1개 중 1개가 괄호 영어를 붙였다(대개 붙인다).

### 2.14 shallow embedding

- **권장: 얕은 임베딩(shallow embedding) — 학술 1편, 영어를 꼭 붙임** — 판정 적음(학술 1)
- 「깊은 임베딩」과 같은 정보과학회지 2018(신승철) 한 편뿐이다. 기존 타입을 그대로 써서 DSL 구문을 함수로 나타내는 쪽이 얕은 임베딩이다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 얕은 임베딩 | 5 | 1 | 1 | · | · | · | · | · | 1 |
| (한국어 줄 속 영어) shallow(ly) embedd… | 1 | 1 | 1 | · | · | · | · | · | 한국어 뒤 괄호 1 |

찾았으나 0건: 얕은 내장, 섈로 임베딩, 얕은 삽입

근거 학술 파일: `ksci_kiise_mag_embedded_dsl_shallow_deep_embedding_2018`

예문:
- 「얕은 임베딩과 깊은 임베딩의 차이는 내장형 DSL 구문을 함수로 표현하느냐 새로운 타입으로 정의하느냐이다.」 — `ksci_kiise_mag_embedded_dsl_shallow_deep_embedding_2018` (학술)

영어 병기: 권장 꼴이 나온 파일 1개 중 1개가 괄호 영어를 붙였다(대개 붙인다).

### 2.15 embedding (logic in prover)

- **권장: 없음 — 「논리를 Lean 안에 넣는다」 뜻의 한국어 쓰임 없음(가까운 쓰임은 깊은·얕은 임베딩)** — 판정 없음
- 「임베딩」은 신승철 2018 의 내장형 DSL 글(깊은·얕은 임베딩)을 빼면 벡터 임베딩(기계학습) 뜻이고, 「내장」·「탑재」는 기능을 넣는다는 일반 뜻으로만 나온다. 영어 embed 의 학술 쓰임도 신승철 2018 을 빼면 임베디드 시스템 등 다른 뜻이다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 임베딩 | 20 | 4 | 3 | · | · | · | · | 1 | 2 |
| 내장 | 31 | 8 | 5 | · | · | 1 | 2 | · | 0 |
| 탑재 | 16 | 6 | 4 | · | · | 1 | 1 | · | 0 |
| (영어) embed… | 22 | 9 | 8 | · | 1 | · | · | · | 0 |
| (한국어 줄 속 영어) embedd… | 12 | 4 | 3 | · | 1 | · | · | · | 한국어 뒤 괄호 4 |

찾았으나 0건: 구현한 논리

### 2.16 weakest precondition

- **권장: 최약 전조건(weakest precondition) — 「최약 선행 조건」도 있음** — 판정 있음(두 꼴)
- 학술 셋이 두 꼴로 쓴다: 인하대 유원희 연구실(김제민 외) 논문 두 편은 「최약 전조건(weakest precondition)」, 정보과학회논문지 2002(정인상·윤광식·이완권·권용래)는 「최약 선행 조건(weakest precondition)」과 짝말 「최강 후행 조건(strongest postcondition)」. 각 논문이 precondition 을 옮긴 꼴(전조건/선행 조건)을 그대로 따른다. 블로그 수업 필기는 「최약 사전조건」. 세 편 모두 처음에 영어를 붙였으므로 리뷰에서도 붙인다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 최약 사전조건·최약 사전 조건 | 2 | 1 | · | · | · | · | · | 1 | 1 |
| 최약 전조건 | 23 | 2 | 2 | · | · | · | · | · | 2 |
| 최약 선행조건 | 11 | 1 | 1 | · | · | · | · | · | 1 |
| (한국어 줄 속 영어) weakest (liberal )pre-condition | 5 | 4 | 3 | · | · | · | · | 1 | 한국어 뒤 괄호 2 |

찾았으나 0건: 최약 전제조건·최약 전제 조건, 가장 약한 사전조건·가장 약한 사전 조건, 가장 약한 전제 조건, 최약 자유 전제조건

근거 학술 파일: `ksci_bytecode_vc_birs`, `ksci_kiise_spec_based_slicing_wp_2002`, `ksci_vc_visualization_gml`

예문:
- 「배정문 VarId := Expr의 경우 후조건 Q / 의 VarId를 Expr로 치환함으로써 최약 전조건을 구한다.」 — `ksci_bytecode_vc_birs` (학술)
- 「이 논문에서는 최약 선행 조건(weakest precondition)과 최강 후행 조건(strongest postcondition)의 개념을 이용하여 명세 기반 슬라이스를 도출한다.」 — `ksci_kiise_spec_based_slicing_wp_2002` (학술)

영어 병기: 권장 꼴이 나온 파일 3개 중 3개가 괄호 영어를 붙였다(대개 붙인다).

### 2.17 verification condition

- **권장: 검증 조건(verification condition)** — 판정 있음
- 학술 셋(인하대 논문 두 편, POSTECH Frama-C 발표)과 ETRI 동향 1편. 붙여 쓴 「검증조건」도 많다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 검증 조건 | 218 | 4 | 3 | · | 1 | · | · | · | 1 |
| (한국어 줄 속 영어) verification condition | 0 | 0 | · | · | · | · | · | · | 한국어 뒤 괄호 0 |

찾았으나 0건: 증명 조건

근거 학술 파일: `ksci_bytecode_vc_birs`, `ksci_vc_visualization_gml`, `univ_rosaec_framac_talk_2011`

예문:
- 「본 논문에서는 BIRS 코드에 대한 검증조건을 생성하는 방법을 제시한다.」 — `ksci_bytecode_vc_birs` (학술)

영어 병기: 권장 꼴이 나온 파일 4개 중 1개가 괄호 영어를 붙였다(일부만 붙인다).

### 2.18 VC generation (VCGen)

- **권장: 검증 조건 생성기(verification condition generator)** — 판정 적음
- 두 학술 파일이 모두 인하대 유원희 연구실 논문이고, 둘 다 붙여 쓴 「검증조건 생성기」다. 약어 VCGen 은 0건이다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 검증 조건 생성 | 51 | 2 | 2 | · | · | · | · | · | 0 |
| 검증조건 생성기 | 18 | 2 | 2 | · | · | · | · | · | 0 |
| (한국어 줄 속 영어) vc gen… / verification condition generat… | 0 | 0 | · | · | · | · | · | · | 한국어 뒤 괄호 0 |

찾았으나 0건: VC 생성, (영어) VCGen

근거 학술 파일: `ksci_bytecode_vc_birs`, `ksci_vc_visualization_gml`

예문:
- 「검증조건 생성기는 명세가 표기된 프로그램 / 코드를 이용해 검증조건을 생성한다.」 — `ksci_bytecode_vc_birs` (학술)

영어 병기: 권장 꼴이 나온 파일 2개 중 0개가 괄호 영어를 붙였다(붙인 곳이 없다).

### 2.19 separation logic

- **권장: 분리 논리(separation logic)** — 판정 있음(ROSAEC 자료만)
- 학술 넷이 모두 ROSAEC 자료다(소식지 2012, POSTECH 박성우, 한양대 정승철, 서울대 강지훈 발표). 「분할 논리」 0건.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 분리 논리 | 37 | 4 | 4 | · | · | · | · | · | 2 |
| (한국어 줄 속 영어) separation logic | 4 | 2 | 2 | · | · | · | · | · | 한국어 뒤 괄호 4 |

찾았으나 0건: 분할 논리, 세퍼레이션 로직

근거 학술 파일: `univ_rosaec_concurrency_memory_model_talk_2014`, `univ_rosaec_concurrent_program_verifier_talk_2013`, `univ_rosaec_separation_logic_prover_talk_2014`, `univ_snu_rosaec_newsletter_2012`

예문:
- 「금지논리가 분리논리와 자동화 입장에서 다른 점은 방향성이었다.」 — `univ_snu_rosaec_newsletter_2012` (학술)

영어 병기: 권장 꼴이 나온 파일 4개 중 2개가 괄호 영어를 붙였다(대개 붙인다).

### 2.20 termination

- **권장: 종료(termination) — 「종료성」은 0건** — 판정 있음
- 「종료성」은 0건이고, 학술 글은 「종료」를 그대로 쓴다: ROSAEC 소식지 2011 「rewriting rule의 종료 (termination)를 판단하는」, ROSAEC 소식지 2012 「종료 여부를 판별하는」(종료 분석기 이야기), 정보과학회논문지 2002(정인상 외) 「반복문의 종료가 보장되는 경우」. 종료를 증명하는 일은 소식지 2011 이 영어를 섞어 「termination 증명」으로 쓰고, 「종료 증명」은 0건이다. 퍼징 하니스 논문의 「비정상 종료 여부」는 실행이 비정상으로 끝났는지를 말하는 다른 뜻이라 세지 않았다. 위키는 「명령이 종료(termination)하는지」. halting problem 은 「종료문제(halting problem)」(정보과학회지 2016, 오학주)와 「정지 문제」(위키)로 옮기고, 허충길 2016 과 오학주 강의는 영어 Halting Problem 을 그대로 쓴다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 종료 여부(「비정상 종료 여부」 뺌) | 1 | 1 | 1 | · | · | · | · | · | 0 |
| 종료가 보장 | 3 | 1 | 1 | · | · | · | · | · | 0 |
| 종료(termination) 붙임 | 2 | 2 | 1 | · | · | · | 1 | · | 2 |
| 정지 문제 | 1 | 1 | · | · | · | · | 1 | · | 0 |
| 종료 문제 | 1 | 1 | 1 | · | · | · | · | · | 1 |
| 종료됨 | 2 | 2 | 1 | 1 | · | · | · | · | 0 |
| (한국어 줄 속 영어) termination / halting problem | 12 | 6 | 5 | · | · | · | 1 | · | 한국어 뒤 괄호 3 |

찾았으나 0건: 종료성, 종료 증명, 정지성

근거 학술 파일: `ksci_kiise_spec_based_slicing_wp_2002`, `univ_snu_rosaec_newsletter_2011`, `univ_snu_rosaec_newsletter_2012`

예문:
- 「term / rewriting rule의 종료 (termination)를 판단하는 도구들이 경쟁하는 termination competition 학회가 있다고 합니다.」 — `univ_snu_rosaec_newsletter_2011` (학술)
- 「또 규칙 7에 의해, 주어진 후행 조건이 루프 인베리언트(loop invariant)이고, 반복문의 종료가 보장되는 경우, 반복문 전체가 삭제될 수 있다.」 — `ksci_kiise_spec_based_slicing_wp_2002` (학술)

영어 병기: 권장 꼴이 나온 파일 4개 중 2개가 괄호 영어를 붙였다(대개 붙인다).

### 2.21 partial correctness

- **권장: 부분 정확성(partial correctness) — 학술 근거 없음, 영어를 괄호에 남김** — 판정 학술 밖
- 학술 쓰임은 찾지 못했다. 위키(호어 논리·루프 불변성 문서)가 「부분 정확성(partial correctness)」, TTA 단체표준 용어(TTAS.KO-11.0019)는 「부분적 정당성」·「부분 정확도」를 쓴다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 부분 정확성 | 4 | 2 | · | · | · | · | 2 | · | 1 |
| 부분적 정당성 | 1 | 1 | · | 1 | · | · | · | · | 0 |
| 부분 정확도 | 1 | 1 | · | 1 | · | · | · | · | 0 |
| (한국어 줄 속 영어) partial correctness | 2 | 2 | · | 1 | · | · | 1 | · | 한국어 뒤 괄호 1 |

찾았으나 0건: 부분 정당성, 부분적 정확성, 부분 올바름

예문:
- 「즉, 호어 논리는 프로그램의 부분 정확성(partial correctness)만을 검증한다.」 — `wiki_hoare_logic` (위키)
- 「루프와 재귀 프로그램의 유사성 때문에 불변성을 사용하여 루프의 부분 정확성을 증명하는 것은 귀납법을 통해 재귀 프로그램의 정확성을 증명하는 것과 매우 유사하다.」 — `wiki_loop_invariant` (위키)

영어 병기: 권장 꼴이 나온 파일 2개 중 1개가 괄호 영어를 붙였다(대개 붙인다).

### 2.22 total correctness

- **권장: 총 정확성(total correctness) — 학술 근거 없음, 영어를 괄호에 남김** — 판정 학술 밖
- 학술 쓰임은 찾지 못했다. 위키 「총 정확성(total correctness)」, TTA 「총 정확도」.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 총 정확성 | 7 | 1 | · | · | · | · | 1 | · | 1 |
| 총 정확도 | 2 | 2 | · | 2 | · | · | · | · | 1 |
| (한국어 줄 속 영어) total correctness | 3 | 3 | · | 2 | · | · | 1 | · | 한국어 뒤 괄호 2 |

찾았으나 0건: 완전 정확성, 전체 정당성, 전체 정확성, 완전한 정확성, 총체적 정확성, 완전 정당성

예문:
- 「총 정확성(total correctness)을 보이기 위해서는 명령이 종료(termination)하는지 추가로 검증해야 한다.」 — `wiki_hoare_logic` (위키)

영어 병기: 권장 꼴이 나온 파일 1개 중 1개가 괄호 영어를 붙였다(대개 붙인다).

## 3. 그림 이름표 용어 (나중에 요청받은 것)

그림 이름표로 쓸 9개 항목(개념으로는 12개)이다. 처음 말뭉치에 없던 것은 서울대 강의노트 4편, TTA 표제어 5개(신뢰 컴퓨팅 기반, 인터프리터, 해석기, 부호화, 적합성 시험), KoreaScience 논문 초록 6편, 정보과학회지 특집원고 4편(스캔본 OCR)을 더해 다시 셌다. 정보과학회 학술지 목차와 초록도 훑었다(3.6 설명).

### 3.1 trusted computing base

- **권장: 신뢰 컴퓨팅 기반(trusted computing base, TCB)** — 판정 학술 밖(사전 1)
- TTA 표제어가 「신뢰 컴퓨팅 기반(Trusted Computing Base, TCB)」이다. 학술 1건(TEE 프레임워크 동향 논문)은 약어 TCB 와 「신뢰 영역」만 쓴다. TTA 에는 TCB 가 「태스크 제어 블록」인 항목도 있으니 약어만 쓰지 않는다. trusted base 를 줄인 「신뢰 기반」은 0건이다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 신뢰 컴퓨팅 기반 | 1 | 1 | · | 1 | · | · | · | · | 0 |
| TCB | 6 | 2 | 1 | 1 | · | · | · | · | 1 |
| 신뢰 영역 | 3 | 1 | 1 | · | · | · | · | · | 0 |
| (한국어 줄 속 영어) trusted computing base / trusted base | 1 | 1 | · | 1 | · | · | · | · | 한국어 뒤 괄호 0 |

찾았으나 0건: 신뢰 기반, 신뢰 컴퓨팅 베이스, 신뢰해야 하는

예문:
- 「운영체제와 하드웨어, 펌웨어, 소프트웨어 등이 포함된 컴퓨터시스템내의 총체적 보호 메커니즘.」 — `tta_term_trusted_computing_base` (용어사전, 문장이 아닌 항목)

영어 병기: 권장 꼴이 나온 파일 1개 중 0개가 괄호 영어를 붙였다(붙인 곳이 없다).

### 3.2 untrusted

- **권장: 신뢰할 수 없는(untrusted) — 이름표로는 비신뢰(untrusted)** — 판정 적음
- 학술 둘: TEE 프레임워크 논문(정보보호학회논문지 2021)은 「신뢰 영역과 비신뢰(untrusted) 영역」, 정보과학회지 2010 특집원고(서울여대 김진형 외)는 제목에 「신뢰하지 않는 서버」, 본문에 「신뢰할 수 없는 통신 환경」「신뢰할 수 없는 단말 또는 서버」를 쓴다. 그 밖에 「신뢰할 수 없는 입력(Untrusted Input)」(토스 블로그), 「신뢰할 수 없는 데이터」(KISA 가이드, 안랩 블로그). 「신뢰하지 않는」의 나머지 1건(NIA)은 사람끼리 믿지 않는다는 뜻이다. 문장에서는 「신뢰할 수 없는」이 가장 많고, 그림 이름표처럼 짧게 쓸 때는 학술 쓰임이 있는 「비신뢰」를 쓴다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 비신뢰 | 3 | 1 | 1 | · | · | · | · | · | 1 |
| 신뢰하지 않는 | 3 | 2 | 1 | · | 1 | · | · | · | 0 |
| 신뢰할 수 없는 | 5 | 4 | 1 | · | 1 | · | · | 2 | 0 |
| (한국어 줄 속 영어) untrusted | 4 | 2 | 1 | · | · | · | · | 1 | 한국어 뒤 괄호 2 |

찾았으나 0건: 신뢰하지 않은, 신뢰되지 않은

근거 학술 파일: `ksci_confidential_computing_tee_frameworks`, `ksci_kiise_mag_cloud_untrusted_server_2010`

예문:
- 「다만, 신뢰 영역 / 과 비신뢰(untrusted) 영역을 구분하여 프로그램을 / 구현하는 형태의 Intel SGX SDK의 디자인은 그 / 대로 차용하였다.」 — `ksci_confidential_computing_tee_frameworks` (학술)
- 「서버 지원 연산(Server Aided computation)는 신뢰할 수 없는 통신 환경에서 서버를 인증 하는 것을 통해 신뢰된 통신을 보장하고자 제안 된 방법이다.」 — `ksci_kiise_mag_cloud_untrusted_server_2010` (학술)

영어 병기: 권장 꼴이 나온 파일 5개 중 1개가 괄호 영어를 붙였다(일부만 붙인다).

### 3.3 soundness

- **권장: 건전성(soundness) — 학술 PL 글은 안전성(soundness)이 더 많음** — 판정 있음(두 꼴, 학술은 안전성 쪽이 많음)
- 두 꼴이 있고 학술 파일은 「안전성」 쪽이 더 많다. 「안전(성)」에 영어를 바로 붙인 학술 다섯: 서울대 이광근 강의 셋(「기계의 안전성 soundness」, 「안전sound」), KAIST 허기홍 2022 발표(「안전성 (soundness)」), 정보과학회지 2016 고려대 오학주(「안전성(Soundness): 정적 분석이 주어진 프로그램의 실제 실행을 모두 포섭하는지」). ROPAS 번역 용례도 soundness 를 「안전성」으로 옮긴다. 「건전성」은 학술 둘이다: 성균관대 Rust 논문(정보보호학회논문지 2023)은 정적 분석의 「건전성(soundness)」, KCI 2020 호어 논리 논문은 「프로그램의 건전성(soundness)」을 프로그램이 원하는 성질을 갖는다는 뜻으로 쓴다. 위키는 논리학의 「건전성」(「건전성 정리」). 그런데도 「건전성」을 권하는 까닭은 「안전성」이 말뭉치에서 대부분 safety 뜻(학술 20개 파일)이고 리뷰가 「메모리 안전성(memory safety)」도 함께 쓰기 때문이다. 「안전성」을 쓰려면 매번 영어를 붙여야 한다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 건전성 | 13 | 3 | 2 | · | · | · | 1 | · | 3 |
| 안전성 | 103 | 25 | 20 | 2 | 2 | 1 | · | · | 4 |
| 안전(성)+sound(ness) 바로 붙임 | 6 | 5 | 5 | · | · | · | · | · | 2 |
| 타당성 | 2 | 2 | · | · | 1 | · | 1 | · | 0 |
| (한국어 줄 속 영어) soundness / sound | 13 | 8 | 7 | · | · | · | 1 | · | 한국어 뒤 괄호 10 |

찾았으나 0건: 건전한, 무모순성

근거 학술 파일: `kci_hoare_logic_curry_howard`, `ksci_kiise_mag_high_performance_static_analysis_2016`, `ksci_rust_c_safe_interaction`, `univ_kaist_pl_meets_ml_talk`, `univ_snu_pl_theory_slides_0_0_logic`, `univ_snu_pl_theory_slides_2_2_static_semantics_soundness`, `univ_snu_program_analysis_note1_induction_soundness`

예문:
- 「안전성(Soundness): 정적 분석이 주어진 프로그램의 실제 실행을 모두 포섭하는지를 의미한다.」 — `ksci_kiise_mag_high_performance_static_analysis_2016` (학술)
- 「논리학에서 건전성(영어: soundness)이란, 형식 체계 내에서 증명가능한 명제(즉 정리)가 의미론 상으로도 참이 되는 성질이다.」 — `wiki_soundness` (위키)

영어 병기: 권장 꼴이 나온 파일 8개 중 5개가 괄호 영어를 붙였다(대개 붙인다).

### 3.4 completeness

- **권장: 완전성(completeness)** — 판정 있음
- 근거 학술 파일 여섯 가운데 넷이 논리·분석의 completeness 뜻이다: 서울대 이광근 강의 셋(「기계의 완전성 completeness」, 「완전complete」)과 성균관대 Rust 논문(「동적 분석법은 완전성(completeness)」). 나머지 둘(CC 고등급 평가 논문, 드론 일정 검증 논문)의 「일관성 및 완전성」은 명세나 모델이 빠짐없는지를 말하는 다른 뜻이다. 위키 건전성 문서는 논리학의 「완전성」(「완전성 정리」), ROPAS 번역 용례는 「완전성, 빠뜨림이 없음」. KCI 2020 호어 논리 논문의 「불완전성 정리」(괴델)는 세지 않았다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 완전성(「불완전성」 뺌) | 16 | 7 | 5 | 1 | · | · | 1 | · | 1 |
| 완전(성)+complete(ness) 바로 붙임 | 4 | 4 | 4 | · | · | · | · | · | 1 |
| (한국어 줄 속 영어) completeness | 4 | 4 | 4 | · | · | · | · | · | 한국어 뒤 괄호 1 |

찾았으나 0건: 완비성

근거 학술 파일: `ksci_cc_high_assurance_evaluation`, `ksci_drone_scheduler_zeves_verification`, `ksci_rust_c_safe_interaction`, `univ_snu_pl_theory_slides_0_0_logic`, `univ_snu_pl_theory_slides_2_2_static_semantics_soundness`, `univ_snu_program_analysis_note1_induction_soundness`

예문:
- 「반대로 현재의 / 동적 분석법은 완전성(completeness)에 있어서 문 / 제가 될 수 있으나, 그것이 좀 더 안전한 방법이라고 / 주장하였다.」 — `ksci_rust_c_safe_interaction` (학술)
- 「기계의 완전성completeness: 빼먹지않는다」 — `univ_snu_pl_theory_slides_0_0_logic` (학술)

영어 병기: 권장 꼴이 나온 파일 8개 중 1개가 괄호 영어를 붙였다(일부만 붙인다).

### 3.5 relative completeness

- **권장: 없음 — 영어 relative completeness 유지** — 판정 없음
- 「상대적 완전성」「상대 완전성」 0건, 한국어 문장 속 영어도 0건이다.

한국어 후보 모두 0건. 한국어 줄 속 영어: 0회 0개 파일.

찾았으나 0건: 상대적 완전성, 상대 완전성, 상대적으로 완전

### 3.6 differential testing

- **권장: 없음 — 영어 differential testing 유지** — 판정 없음
- 한국어 후보(차분/차등 테스팅·테스트·퍼징, 디퍼렌셜 테스팅, 비교 테스팅) 모두 0건이다. 학술 1건(UNIST 곽영준·문현곤, ACK 2024)은 제목과 본문에 영어 Differential Fuzzing 을 그대로 쓴다. 가까운 말로 정보과학회지 2016(허충길)이 컴파일러 시험 도구 CSmith·EMI 를 「무작위 테스팅 도구」라 부르지만, 이것은 random testing 이고 differential testing 을 옮긴 말이 아니다. KoreaScience 의 정보과학회 학술지 여섯 종 목차와 초록(5,145편: 정보과학회지 17~36권, 소프트웨어 및 응용 28~37·41권, 시스템 및 이론 27~37권, 컴퓨팅의 실제 및 레터 5~16권, 정보과학회논문지 41~45권, 컴퓨팅의 실제 논문지 20~24권)을 훑었으나 differential testing 을 한국어로 적은 논문은 없었다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| (영어) differential fuzzing | 5 | 1 | 1 | · | · | · | · | · | 0 |
| 무작위 테스팅 | 2 | 2 | 1 | · | · | · | 1 | · | 0 |
| (한국어 줄 속 영어) differential (testing·fuzzing) | 4 | 1 | 1 | · | · | · | · | · | 한국어 뒤 괄호 0 |

찾았으나 0건: 차분 테스팅, 차등 테스팅, 차분 테스트, 차등 테스트, 차분 퍼징, 차등 퍼징, 디퍼렌셜 테스팅, 비교 테스팅, (영어) differential testing

### 3.7 symbolic execution

- **권장: 기호 실행(symbolic execution)** — 판정 있음
- 학술 여섯: 고려대 오학주 강의, KAIST 김윤호·김문주 논문(「동적 기호 실행 기법」), ROSAEC 소식지 2011·2012, 하이브리드 퍼징 논문(붙여 쓴 「기호실행」), 정보과학회지 2018 신승철(「기호실행기」). TTA 표제어와 위키 두 문서도 「기호 실행」. 「심볼릭 실행」은 ScienceON 과제 보고서 1건.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 기호 실행 | 49 | 9 | 6 | 1 | · | · | 2 | · | 2 |
| 심볼릭 실행 | 3 | 1 | 1 | · | · | · | · | · | 0 |
| 기호 실행기 | 2 | 1 | 1 | · | · | · | · | · | 0 |
| (한국어 줄 속 영어) symbolic execution | 3 | 2 | 1 | 1 | · | · | · | · | 한국어 뒤 괄호 2 |

찾았으나 0건: 기호적 실행, 심벌릭 실행

근거 학술 파일: `ksci_android_kernel_unit_test_generation`, `ksci_hybrid_fuzzing_binary`, `ksci_kiise_mag_embedded_dsl_shallow_deep_embedding_2018`, `univ_korea_cose212_program_analysis`, `univ_snu_rosaec_newsletter_2011`, `univ_snu_rosaec_newsletter_2012`

예문:
- 「안드로이드 커널 모듈의 각 함수를 대상으로 테스트 드라이버/스텁 함수를 자동 생성하고 동적 기호 실행 기법을 사용하여 테스트 입력 값을 자동으로 생성한다.」 — `ksci_android_kernel_unit_test_generation` (학술)
- 「그 외에도 Ivory는 타입검사로 보장할 수 없는 두 가지 부류에 대하여 조건식(assertion)을 삽입하고 이에 대한 검증은 차후에 모델체커나 기호실행기를 이용할 수 있도록 하고 있다.」 — `ksci_kiise_mag_embedded_dsl_shallow_deep_embedding_2018` (학술)

영어 병기: 권장 꼴이 나온 파일 9개 중 2개가 괄호 영어를 붙였다(일부만 붙인다).

### 3.8 tactic

- **권장: tactic(영어 유지). 위키 꼴은 전술(tactic)** — 판정 학술 밖(위키 1)
- 학술 글은 영어를 그대로 쓴다: KAIST 박지희·류석영 논문(Coq 배중률 증명 구조, KCI) 「Coq tactic을 정의하였다」, ROSAEC 소식지 2011 「Coq tactics」「새로운 tactic을 정의해서」. 고등과학원 HORIZON 연재 2회는 「새로운 전략tactic들」처럼 「전략」 뒤에 영어를 붙인다(이 연재는 문장 교정에 Claude 를 썼다고 밝힘, 1.3). Lean 뜻의 「전술」은 Lean 위키 한 문서(「전술(영어: tactic)」, 「전술 모드」)뿐이고, 블로그 1건은 대회 전략이라는 뜻이다. 「택틱」 0건.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 전술(「전술한」 뺌) | 4 | 2 | · | · | · | · | 1 | 1 | 1 |
| 전략+tactic 바로 붙임 | 1 | 1 | 1 | · | · | · | · | · | 0 |
| (한국어 줄 속 영어) tactic | 6 | 4 | 3 | · | · | · | 1 | · | 한국어 뒤 괄호 1 |

찾았으나 0건: 택틱

예문:
- 「Lean은 의존 타입 이론을 논리적 기반으로 사용하며, 사용자가 전술(영어: tactic)이나 자동화 도구로 구성한 증명은 작은 핵심 검사 프로그램인 커널(영어: kernel)이 확인한다.」 — `wiki_lean` (위키)
- 「모델 성능뿐 아니라 병렬 실행량, 토큰 예산, 이전 분석을 재사용하는 방법이 전술의 일부가 됐습니다.」 — `blog_lycorp_defcon_ctf_ai_vuln_verification` (블로그)

영어 병기: 권장 꼴이 나온 파일 2개 중 1개가 괄호 영어를 붙였다(대개 붙인다).

### 3.9 proof script

- **권장: 없음 — 영어 proof script 유지** — 판정 없음 (근거 후보의 학술 파일 수로만 보면 「학술 밖」)
- 「증명 스크립트」 0건. 보도 1건이 Lean 증명을 「형식 증명 코드」라 부른다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 증명 코드 | 1 | 1 | · | · | · | 1 | · | · | 0 |
| (한국어 줄 속 영어) proof script | 0 | 0 | · | · | · | · | · | · | 한국어 뒤 괄호 0 |

찾았으나 0건: 증명 스크립트

예문:
- 「1700만줄이 넘는 형식 증명 코드가 공개된 가운데, 독립 검증에 나선 두 단체도 증명이 정확하다는 데 신뢰를 표명했다.」 — `news_digitaltoday_lean_formal_proof_riemann` (보도)

영어 병기: 권장 꼴이 나온 파일 1개 중 0개가 괄호 영어를 붙였다(붙인 곳이 없다).

### 3.10 SMT solver

- **권장: SMT solver(영어 그대로). 한국어를 쓰면 SMT 해결기(SMT solver)** — 판정 있음(대부분 영어 그대로)
- 학술 파일 대부분이 영어 SMT solver(SMT-solver, SMT Solver)를 한국어 문장 안에 그대로 쓴다. 한국어로 옮긴 꼴은 정보과학회논문지 두 편이 서로 다르다: 경기대 이태훈·권기현 2009 「SMT 해결기」(제목·주제어), 한양대 김성호·박용수 2015 「SMT 해석기」(주제어). 「SMT 솔버」「솔버」는 0건. SAT solver 는 「SAT 처리기」(경기대 권기현 2007)와 「SAT 문제 해결기」(ROSAEC 소식지 2012)로 옮긴 예가 있다. 인하대 BIRS 논문은 「SMT-solver와 같은 참거짓 자동 판별기」로 풀어 쓰고, ROPAS 번역 용례는 decision procedure 를 「참거짓 자동 판별기」로 옮긴다. 「해석기」는 interpreter 의 TTA 표제어이기도 해서 「SMT 해석기」는 헷갈릴 수 있다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SMT 해결기 | 2 | 1 | 1 | · | · | · | · | · | 0 |
| SMT 해석기 | 3 | 1 | 1 | · | · | · | · | · | 0 |
| SAT·SMT 처리기 | 4 | 1 | 1 | · | · | · | · | · | 0 |
| 해결기 | 3 | 2 | 2 | · | · | · | · | · | 0 |
| 자동 판별기 | 5 | 2 | 1 | 1 | · | · | · | · | 1 |
| (영어) SMT solver | 18 | 8 | 8 | · | · | · | · | · | 0 |
| 자동 정리 증명기 | 1 | 1 | 1 | · | · | · | · | · | 0 |
| (한국어 줄 속 영어) smt solver / sat solver / solver | 13 | 5 | 5 | · | · | · | · | · | 한국어 뒤 괄호 0 |

찾았으나 0건: SMT 솔버, SMT 풀이기, 솔버

근거 학술 파일: `ksci_bytecode_vc_birs`, `ksci_hybrid_fuzzing_binary`, `ksci_smt_java_memory_model`, `ksci_smt_taint_vuln_analysis`, `univ_korea_cose212_program_analysis`, `univ_rosaec_separation_logic_prover_talk_2014`, `univ_snu_rosaec_newsletter_2011`, `univ_snu_rosaec_newsletter_2012`

예문:
- 「SMT 해결기를 이용한 자바 메모리 모델 시뮬레이션」 — `ksci_smt_java_memory_model` (학술, 문장이 아닌 항목)
- 「SMT solver가 푸는 문제와 SAT solver가 푸는 문제의 차이처럼요.」 — `univ_snu_rosaec_newsletter_2011` (학술)

영어 병기: 권장 꼴이 나온 파일 8개 중 0개가 괄호 영어를 붙였다(붙인 곳이 없다).

### 3.11 interpreter

- **권장: 인터프리터(interpreter)** — 판정 있음
- 학술 넷: 정보과학회논문지 두 편(경성대 변석우 2010 「어셈블리 언어 인터프리터」, 동국대 오세만·정찬성 2000 「인터프리터 방식」), 정보과학회지 2018 특집원고(신승철, 「실행시간 다단계 인터프리터 방식」), Rust 암호 라이브러리 논문(「런타임 인터프리터」). TTA 표제어도 「인터프리터」(동의어로 번역기·해석기를 적음)이고, TTA 단체표준 용어는 「해석기」를 따로 표제어로 둔다. 서울대 이광근 강의노트 둘과 ROPAS 번역 용례는 「실행기」(예: 「실행기 함수」). 「실행기」 학술 넷의 나머지 둘은 이 뜻이 아니다: 정보과학회지 2018(신승철)의 「기호실행기」는 symbolic executor 이고, 퍼징 하니스 논문의 1건은 두 단이 섞여 뽑힌 글에서 「실행 기반」이 줄바꿈으로 잘린 자리다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 인터프리터 | 9 | 6 | 4 | 1 | · | · | 1 | · | 0 |
| 해석기(「SMT 해석기」 뺌) | 3 | 3 | · | 2 | · | · | · | 1 | 1 |
| 실행기 | 11 | 6 | 4 | 1 | · | · | · | 1 | 0 |
| (한국어 줄 속 영어) interpreter | 3 | 3 | · | 2 | · | · | · | 1 | 한국어 뒤 괄호 1 |

근거 학술 파일: `ksci_java_bytecode_sparc_interpreter`, `ksci_kiise_mag_embedded_dsl_shallow_deep_embedding_2018`, `ksci_monad_assembly_interpreter`, `ksci_rust_crypto_lib_validation`

예문:
- 「본 연구에서는 순수 함수형 프로그래밍 방식으로 코딩된 어셈블리 언어 인터프리터 구현을 모나드 방식으로 재 구성함으로써 모나드 추상화와 프로그래밍 기법의 특성을 부각시킨다.」 — `ksci_monad_assembly_interpreter` (학술)
- 「실행시간 다단계 인터프리터 방식은 실행시간 메타프로그래밍이라고 하는데, 실행시간에 연산하면서 DSL 코드를 생성하고, 또 생성하면서 연산한다.」 — `ksci_kiise_mag_embedded_dsl_shallow_deep_embedding_2018` (학술)

영어 병기: 권장 꼴이 나온 파일 6개 중 0개가 괄호 영어를 붙였다(붙인 곳이 없다).

### 3.12 encoding (program into logic)

- **권장: 인코딩(encoding) — 문장으로는 「논리식으로 변환」** — 판정 있음
- 문제나 프로그램을 논리식으로 옮기는 뜻의 한 낱말은 「인코딩」이다: 경기대 권기현 2007 「수도쿠를 SAT 처리기의 표준 입력 언어인 CNF 논리식으로 인코딩」, KAIST 이낙원·백종문 2017 「블록 인코딩(Block Encoding)」(소프트웨어 모델 체킹). 문장으로는 「논리식으로 변환」(고려대 오학주 강의 「프로그램 실행 의미와 오류 조건을 논리식으로 변환」, CC 고등급 평가 논문)과 「논리식으로 표현」(오학주 강의, 인하대 검증 조건 논문)을 쓴다. 「인코딩」의 나머지 학술 1건은 문자 인코딩 뜻이다. 「부호화」는 ROSAEC 소식지 2011에 「타입이 있는 람다 프로그램을 부호화하고」가 있으나 TTA 표제어와 다른 학술 1건은 데이터 부호화 뜻이다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 인코딩 | 19 | 5 | 3 | · | · | · | 2 | · | 1 |
| 부호화 | 11 | 3 | 2 | 1 | · | · | · | · | 0 |
| 논리식으로 변환 | 4 | 2 | 2 | · | · | · | · | · | 0 |
| 논리식으로 표현 | 3 | 2 | 2 | · | · | · | · | · | 0 |
| 식으로 변환 | 5 | 3 | 2 | · | 1 | · | · | · | 0 |
| (한국어 줄 속 영어) encod… | 2 | 2 | 1 | 1 | · | · | · | · | 한국어 뒤 괄호 0 |

근거 학술 파일: `ksci_arg_model_checking_block_encoding`, `ksci_cc_high_assurance_evaluation`, `ksci_drone_scheduler_zeves_verification`, `ksci_sat_sudoku_encoding`, `ksci_vc_visualization_gml`, `univ_korea_cose212_program_analysis`

예문:
- 「SAT을 이용해서 수도쿠 퍼즐을 풀기 위해서는 수도쿠를 SAT 처리기의 표준 입력 언어인 CNF 논리식으로 인코딩 해야 한다.」 — `ksci_sat_sudoku_encoding` (학술)
- 「프로그램 실행 의미와 오류 조건을 논리식으로 변환」 — `univ_korea_cose212_program_analysis` (학술, 문장이 아닌 항목)

영어 병기: 권장 꼴이 나온 파일 8개 중 1개가 괄호 영어를 붙였다(일부만 붙인다).

## 4. 처음 요청 목록의 나머지 개념

### 4.1 formal verification

- **권장: 정형 검증(formal verification)** — 판정 있음
- 학술 글은 「정형 검증」(붙여 쓴 「정형검증」 포함)을 쓴다. 「형식 검증」은 보도·위키·KIAS(수학 형식화 글)에서 쓰이고, TTA 바이브 코딩 항목의 1건은 「이메일 형식 검증」(입력 형식 확인)이라 다른 뜻이다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 정형 검증 | 79 | 16 | 13 | 2 | 1 | · | · | · | 6 |
| 형식 검증 | 12 | 6 | 2 | 1 | · | 2 | 1 | · | 0 |
| 정형 증명 | 5 | 3 | 3 | · | · | · | · | · | 0 |
| 형식 증명 | 4 | 3 | 1 | · | 1 | 1 | · | · | 0 |
| (한국어 줄 속 영어) formal(ly) verif… | 11 | 10 | 7 | 2 | 1 | · | · | · | 한국어 뒤 괄호 6 |

찾았으나 0건: 정형적 검증, 형식적 검증, 공식 검증, 포멀 검증

예문:
- 「프로그래머블 로직 콘트롤러(PLC)가 원자력 계측제어 시스템과 같은 안전 필수 시스템 구현에 많이 사용됨에 따라, PLC 프로그램에 대한 정형검증의 필요가 높아지고 있다.」 — `kci_fbd_plc_formal_verification` (학술)
- 「정형 검증은 소프트웨어의 정확성을 검증할 수 있는 유용한 기법이지만, 운영체제와 같이 규모가 큰 소프트웨어 전체를 대상으로 한번에 적용하는 것에는 상태 폭발같은 문제로 인해 어려움이 따른다.」 — `kci_fmprojector_os_verification` (학술)

영어 병기: 권장 꼴이 나온 파일 16개 중 6개가 괄호 영어를 붙였다(일부만 붙인다).

### 4.2 formal methods

- **권장: 정형 기법(formal methods)** — 판정 있음
- TTA 표제어 「정형기법」. 「정형 방법(론)」도 학술 둘.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 정형 기법 | 33 | 8 | 5 | 1 | · | · | 2 | · | 1 |
| 정형 방법 | 23 | 3 | 2 | · | · | · | 1 | · | 0 |
| 정형 방법론 | 23 | 3 | 2 | · | · | · | 1 | · | 0 |
| (한국어 줄 속 영어) formal method | 4 | 4 | 3 | 1 | · | · | · | · | 한국어 뒤 괄호 1 |

찾았으나 0건: 형식 기법, 형식 방법, 형식적 방법, 정형적 방법, 포멀 메소드

예문:
- 「정형기법에 의한 소프트웨어 검증으로서 범용 소프트웨어 시스템, 객체 지향형 소프트웨어 시스템, Java 소스코드 등의 자동검증을 연구하였다.」 — `scion_program_safety_formal_proof` (학술)
- 「정형기법은 정형명세(formal specification)와 정형검증(formal verification) 과정으로 크게 나눌 수 있다.」 — `tta_term_formal_methods` (용어사전)

영어 병기: 권장 꼴이 나온 파일 8개 중 1개가 괄호 영어를 붙였다(일부만 붙인다).

### 4.3 formal specification

- **권장: 정형 명세(formal specification)** — 판정 있음
- 학술 다섯(붙여 쓴 「정형명세」 포함)과 TTA 정형기법 표제어. TTA 단체표준 용어는 「형식 명세서」.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 정형 명세 | 32 | 6 | 5 | 1 | · | · | · | · | 4 |
| 형식 명세 | 3 | 2 | · | 1 | 1 | · | · | · | 0 |
| 정형적 명세 | 2 | 1 | 1 | · | · | · | · | · | 0 |
| (한국어 줄 속 영어) formal specification | 5 | 5 | 3 | 2 | · | · | · | · | 한국어 뒤 괄호 4 |

찾았으나 0건: 형식적 명세, 정형 사양, 형식 사양, 정형명세화·정형 명세화

예문:
- 「정형기법은 크게 정형명세(formal specification)와 / 정형검증(formal verification)으로 나뉜다.」 — `ksci_drone_scheduler_zeves_verification` (학술)
- 「정형기법은 정형명세(formal specification)와 정형검증(formal verification) 과정으로 크게 나눌 수 있다.」 — `tta_term_formal_methods` (용어사전)

영어 병기: 권장 꼴이 나온 파일 6개 중 4개가 괄호 영어를 붙였다(대개 붙인다).

### 4.4 specification

- **권장: 명세(specification)** — 판정 있음
- 학술·사전·기관·위키에 두루 있다. 「스펙」은 학술 다섯(논문 둘: 퍼징 하니스 논문의 「함수 스펙」, TEE 논문의 「SGX 기능에 대한 스펙」; ROSAEC 발표 둘과 소식지 2012)과 회사 블로그 1.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 명세 | 233 | 30 | 20 | 4 | 3 | · | 1 | 2 | 6 |
| 사양 | 5 | 2 | · | · | 1 | · | 1 | · | 0 |
| 스펙 | 15 | 6 | 5 | · | · | · | · | 1 | 0 |
| 규격 | 6 | 4 | · | 2 | · | · | · | 2 | 0 |
| (한국어 줄 속 영어) specification / spec | 19 | 12 | 8 | 2 | 1 | · | · | 1 | 한국어 뒤 괄호 4 |

예문:
- 「그러나 테스트 자원과 시간이 제한되어 있을 때 어떤 명세를 이용하여 테스트 케이스를 만드는 것이 더 효율적인지, 또한 어떤 특성이 있는지 알 필요가 있다.」 — `kci_mutation_test_dynamic_diagrams` (학술)
- 「본 검증에서는 RACE 프로토콜의 모델을 SMV 입력 언어로 명세하며, 검증할 특성들을 CTL(Computational Tree Logic)을 이용하여 나타낸다.」 — `kci_smv_race_protocol_verification` (학술)

영어 병기: 권장 꼴이 나온 파일 30개 중 6개가 괄호 영어를 붙였다(일부만 붙인다).

### 4.5 proof assistant

- **권장: 증명 보조기(proof assistant)** — 판정 있음
- 학술 여섯: KCI 2020(이계식·김화정), 정보과학회논문지 2010(신승철 「증명 보조기 Coq」), 정보과학회지 2016(허충길 「Coq 증명 보조기」), ROSAEC 발표 둘(POSTECH 박종현 2011, 한경대 이계식 2012)과 소식지 2012. 위키는 Lean 문서. 「증명 보조 도구」는 학술 둘(허충길 2016, 소식지 2012)·보도 1.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 증명 보조기 | 13 | 7 | 6 | · | · | · | 1 | · | 0 |
| 증명 보조 도구 | 4 | 3 | 2 | · | · | 1 | · | · | 0 |
| 증명 보조 툴 | 2 | 1 | 1 | · | · | · | · | · | 0 |
| 증명 도구 | 2 | 2 | 1 | · | · | 1 | · | · | 0 |
| 증명 보조 | 19 | 9 | 7 | · | · | 1 | 1 | · | 0 |
| (한국어 줄 속 영어) proof assistant | 3 | 3 | 3 | · | · | · | · | · | 한국어 뒤 괄호 0 |

찾았으나 0건: 증명 도우미, 증명 지원 도구, 증명 보조 프로그램, 대화형 정리 증명기

예문:
- 「본 논문은 Symbolic LD의 의미구조를 자연 의미구조 기법으로 정의하고, 증명 보조기 Coq을 이용하여 정형화하였다.」 — `ksci_ld_semantics_coq` (학술)
- 「우리는 Coq 증명 보조기를 사용하여 기본적인 번역 검산기를 개발하고 검증했다.」 — `ksci_kiise_mag_compiler_translation_validation_2016` (학술)

영어 병기: 권장 꼴이 나온 파일 7개 중 0개가 괄호 영어를 붙였다(붙인 곳이 없다).

### 4.6 theorem prover

- **권장: 정리 증명기(theorem prover)** — 판정 있음
- 학술 넷(KCI 2020, 인하대 검증조건 시각화 논문, ROSAEC 발표 둘)과 Lean 위키. 붙여 쓴 「정리증명기」가 많다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 정리 증명기 | 9 | 5 | 4 | · | · | · | 1 | · | 1 |
| 증명기(「정리 증명기」 뺌) | 8 | 4 | 3 | 1 | · | · | · | · | 0 |
| 자동 정리 증명기 | 1 | 1 | 1 | · | · | · | · | · | 0 |
| (한국어 줄 속 영어) theorem prover | 6 | 3 | 3 | · | · | · | · | · | 한국어 뒤 괄호 1 |

찾았으나 0건: 정리 증명 도구, 정리 증명자, 정리 증명 시스템

예문:
- 「마틴-뢰프 유형론은 80년대 초반부터 본격적으로 발전하기 시작한 증명보조기, 정리증명기 등의 기초 이론을 제공하였다[4,6].」 — `kci_hoare_logic_curry_howard` (학술, 문장이 아닌 항목)
- 「검증조건은 논리식으로 표현되는데 정리증명기는 논리식 / 을 풀어 유효한지 아닌지를 확인해 준다.」 — `ksci_vc_visualization_gml` (학술)

영어 병기: 권장 꼴이 나온 파일 5개 중 1개가 괄호 영어를 붙였다(일부만 붙인다).

### 4.7 interactive theorem proving

- **권장: 없음 — 영어 interactive theorem proving 유지** — 판정 없음
- 「대화형/대화식 정리 증명」·「대화형 증명」 모두 0건이다.

한국어 후보 모두 0건. 한국어 줄 속 영어: 0회 0개 파일.

찾았으나 0건: 대화형 정리 증명, 상호작용 정리 증명, 대화식 정리 증명, 대화형 증명, 대화식 증명

### 4.8 automated theorem proving

- **권장: 자동 증명(automated theorem proving)** — 판정 있음
- 「자동 증명」 학술 다섯은 모두 ROSAEC·ROPAS 발표와 소식지다(한양대 정승철 2013, 한경대 이계식 2012, POSTECH 박성우 2014 「분리논리 자동증명기」, 서울대 PCC 과제 발표, 소식지 2012). 「자동 정리 증명기」는 POSTECH 박종현 2011 Frama-C 발표 1건.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 자동 정리 증명 | 1 | 1 | 1 | · | · | · | · | · | 0 |
| 자동 증명 | 6 | 5 | 5 | · | · | · | · | · | 0 |
| 정리 증명 | 17 | 8 | 6 | 1 | · | · | 1 | · | 1 |
| (한국어 줄 속 영어) automated theorem prov… / theorem proving | 5 | 5 | 4 | 1 | · | · | · | · | 한국어 뒤 괄호 1 |

찾았으나 0건: 자동화된 정리 증명, 정리 자동 증명

예문:
- 「모두들 자동 증명에는 큰 관심이 없어서 아쉬웠지만, 세미나를 통해 / 금지논리의 의미와 금지논리를 사용하여 손으로 증명하는 핵심 기술들을 쉽게 전수받을 수 있었다.」 — `univ_snu_rosaec_newsletter_2012` (학술)

영어 병기: 권장 꼴이 나온 파일 6개 중 0개가 괄호 영어를 붙였다(붙인 곳이 없다).

### 4.9 proof kernel / kernel checking

- **권장: (Lean) 커널(kernel) — 하는 일을 풀어 쓸 때는 증명 확인기(proof checker)** — 판정 적음(학술 1)
- 학술 파일의 「커널」은 모두 운영체제 커널 뜻이다. 증명을 확인하는 커널은 Lean 위키(「작은 핵심 검사 프로그램인 커널(영어: kernel)」)와 보도(「린 커널」, 「독립 증명 검사기」)에만 있다. 「증명 커널」 0건. 같은 일을 하는 도구를 학술 글은 「증명 확인기」로 부른다: 정보과학회지 2016(허충길) 「이 증명을 증명 확인기(Proof Checker)가 다시 한번 확인한다」(그 문장은 120자가 넘어 예문에 넣지 않음). 한 편뿐이므로 리뷰에서는 「Lean 커널(kernel)」로 쓰고, 하는 일을 풀어 말할 때 「증명 확인기」를 쓴다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 증명 검사기 | 1 | 1 | · | · | · | 1 | · | · | 0 |
| 증명 확인기 | 1 | 1 | 1 | · | · | · | · | · | 1 |
| 증명 검사 | 1 | 1 | · | · | · | 1 | · | · | 0 |
| 커널 | 88 | 12 | 6 | · | 1 | 2 | 2 | 1 | 2 |
| (한국어 줄 속 영어) (proof )kernel / proof checker | 20 | 4 | 2 | · | 1 | · | 1 | · | 한국어 뒤 괄호 3 |

찾았으나 0건: 증명 커널, 커널 검사, 신뢰 커널, 증명 검증기

예문:
- 「Lean은 의존 타입 이론을 논리적 기반으로 사용하며, 사용자가 전술(영어: tactic)이나 자동화 도구로 구성한 증명은 작은 핵심 검사 프로그램인 커널(영어: kernel)이 확인한다.」 — `wiki_lean` (위키)
- 「워털루대의 마이클 루빈스타인도 별도로 전체 파일과 사용 공리, 독립 증명 검사기 등을 점검했다.」 — `news_digitaltoday_lean_formal_proof_riemann` (보도)

영어 병기: 권장 꼴이 나온 파일 2개 중 1개가 괄호 영어를 붙였다(대개 붙인다).

### 4.10 refinement

- **권장: 정제(refinement) — 학술 1편, 영어를 꼭 붙임** — 판정 적음
- 모델·프로그램을 단계적으로 다듬는 뜻의 「정제」는 ROSAEC 소식지 2012 한 편이다(발표 제목 「컴포넌트 모델 정제 과정의 행위 일관성 검증을 위한 모델 변환기」, 모델 체킹 논문 소개의 「반례를 사용해 모델을 정제」). 그래서 판정은 「모델(을) 정제」 줄로 셌다. 「정제」 줄의 나머지 학술 셋은 일반 뜻이다(「AI 산출물을 설계 관점에서 정제하는」, 「정제되지 않은 취약한 코드」, 「정제된 모듈 처리기능」). 블로그 1건은 테스트 목록을 다듬는다는 뜻이다. CC 평가 논문의 「상세화」는 공통평가기준의 설계 상세화 뜻이다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 정제 | 10 | 5 | 4 | · | · | · | · | 1 | 0 |
| 모델(을) 정제 | 2 | 1 | 1 | · | · | · | · | · | 0 |
| 상세화 | 4 | 1 | 1 | · | · | · | · | · | 0 |
| 세분화 | 5 | 4 | 1 | · | 2 | · | · | 1 | 0 |
| 구체화 | 4 | 3 | 3 | · | · | · | · | · | 0 |
| (한국어 줄 속 영어) refinement | 1 | 1 | 1 | · | · | · | · | · | 한국어 뒤 괄호 0 |

찾았으나 0건: 리파인먼트, 정련

예문:
- 「컴포넌트 모델 정제 과정의 행위 일관성 검증을 위한 모델 변환기」 — `univ_snu_rosaec_newsletter_2012` (학술, 문장이 아닌 항목)

영어 병기: 권장 꼴이 나온 파일 1개 중 0개가 괄호 영어를 붙였다(붙인 곳이 없다).

### 4.11 undefined behaviour

- **권장: 정의되지 않은 동작(undefined behaviour)** — 판정 적음
- 학술 1건(Rust 암호 라이브러리 검증 논문). 서울대 강지훈 ROSAEC 발표는 영어 undefined behavior 를 그대로 쓴다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 정의되지 않은 동작 | 2 | 1 | 1 | · | · | · | · | · | 1 |
| (한국어 줄 속 영어) undefined behaviour | 1 | 1 | 1 | · | · | · | · | · | 한국어 뒤 괄호 0 |

찾았으나 0건: 미정의 동작, 정의되지 않은 행위, 미정의 행위, 정의되지 않은 행동, 미정의 행동

예문:
- 「오픈소스 도구: MIRAI의 정적 분석과 / Miri의 동적 분석은 잘못된 Drop 구현으로 / 인한 리소스 누수나 정의되지 않은 동작을 / 탐지할 수 있다.」 — `ksci_rust_crypto_lib_validation` (학술)

영어 병기: 권장 꼴이 나온 파일 1개 중 1개가 괄호 영어를 붙였다(대개 붙인다).

### 4.12 counterexample

- **권장: 반례(counterexample)** — 판정 있음
- 학술 여덟이 여러 기관에 걸쳐 있다: KAIST(KCI PLC 정형 검증 논문), 고려대(오학주 강의, 최진영 ROSAEC 발표), 인하대(검증조건 시각화 논문), POSTECH(박성우 발표), ROSAEC 소식지 2012, CC 평가 논문, KIAS HORIZON. 다른 꼴 후보는 없다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 반례 | 20 | 10 | 8 | · | · | 1 | 1 | · | 2 |
| (한국어 줄 속 영어) counter-example | 1 | 1 | 1 | · | · | · | · | · | 한국어 뒤 괄호 0 |

찾았으나 0건: 반증 사례, 반대 사례, 카운터 예제

예문:
- 「FBD Verifier는 FBD 프로그램으로부터 Verilog 모델로의 자동변환 기능뿐 아니라 모델체킹 결과 생성된 반례를 직관적이고 효과적으로 분석할 수 있는 기능 또한 제공한다.」 — `kci_fbd_plc_formal_verification` (학술)
- 「모델체킹의 경우 하나의 모델에서 다양한 반례를 찾을 수 있다.」 — `univ_snu_rosaec_newsletter_2012` (학술)

영어 병기: 권장 꼴이 나온 파일 10개 중 2개가 괄호 영어를 붙였다(일부만 붙인다).

### 4.13 fuzzing

- **권장: 퍼징(fuzzing)** — 판정 있음
- TTA 표제어는 「퍼즈 시험」(동의어 퍼징). 「퍼즈 테스팅」 학술 셋.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 퍼징 | 326 | 9 | 6 | 1 | · | 1 | 1 | · | 5 |
| 퍼즈 테스팅 | 19 | 4 | 3 | · | · | · | 1 | · | 2 |
| 퍼즈 테스트 | 1 | 1 | · | 1 | · | · | · | · | 0 |
| 퍼저 | 36 | 3 | 2 | · | · | · | 1 | · | 0 |
| (영어) fuzzing | 66 | 9 | 7 | 1 | · | · | 1 | · | 0 |
| (한국어 줄 속 영어) fuzz… | 75 | 8 | 6 | 1 | · | · | 1 | · | 한국어 뒤 괄호 11 |

예문:
- 「또한, 총 50개 프로젝트에서 수집한 690건의 퍼징 테스트 코드 변경 사례를 수집하고 분석하여 기술적 문제 파악하였다.」 — `scion_fuzzing_continuous_testing` (학술)
- 「초기 퍼징 툴은 유닉스(Unix) 환경에서 명령줄(command-line) 파라미터로 무작위 데이터 파일을 입력하는 형태였다.」 — `tta_term_fuzzing` (용어사전)

영어 병기: 권장 꼴이 나온 파일 9개 중 5개가 괄호 영어를 붙였다(대개 붙인다).

### 4.14 unit test

- **권장: 단위 테스트(unit test)** — 판정 있음(두 꼴)
- 「단위 테스트」(학술 둘·기관·블로그 셋)와 「유닛 테스트」(학술 셋·위키)가 거의 같다. TTA 표제어는 「단위 시험」. 파일 수가 많고 학술·기관·회사 기술 블로그에 두루 있는 「단위 테스트」를 권한다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 단위 테스트 | 15 | 6 | 2 | · | 1 | · | · | 3 | 0 |
| 유닛 테스트 | 22 | 4 | 3 | · | · | · | 1 | · | 1 |
| 단위 시험 | 3 | 1 | · | 1 | · | · | · | · | 0 |
| 단위 테스팅 | 3 | 3 | 1 | · | 2 | · | · | · | 0 |
| (한국어 줄 속 영어) unit test / unit testing | 2 | 2 | · | 1 | · | · | 1 | · | 한국어 뒤 괄호 1 |

예문:
- 「Java 프로그램 단위 테스트 코드에서 발생하는 결함의 분류와 패턴 정의」 — `kci_java_unit_test_code_bugs` (학술, 문장이 아닌 항목)
- 「본 논문에서는 안드로이드 커널 모듈의 취약점을 탐지하기 위한 자동 유닛 테스트 생성 기법을 제안한다.」 — `ksci_android_kernel_unit_test_generation` (학술)

영어 병기: 권장 꼴이 나온 파일 10개 중 1개가 괄호 영어를 붙였다(일부만 붙인다).

### 4.15 mutation testing

- **권장: 뮤테이션 테스팅(mutation testing)** — 판정 적음
- 학술 쓰임은 KCI 두 편이 꼴이 다르다: 「뮤테이션 테스트/테스팅」(이혁수·최은만)과 「돌연변이 소프트웨어 테스팅」(이민수·이찬근).

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 뮤테이션 테스팅 | 2 | 1 | 1 | · | · | · | · | · | 1 |
| 뮤테이션 테스트 | 2 | 1 | 1 | · | · | · | · | · | 0 |
| 돌연변이 소프트웨어 테스팅 | 3 | 1 | 1 | · | · | · | · | · | 0 |
| 뮤턴트 | 2 | 1 | 1 | · | · | · | · | · | 1 |
| 뮤테이션 분석 | 1 | 1 | 1 | · | · | · | · | · | 0 |
| 뮤테이션 점수 | 1 | 1 | 1 | · | · | · | · | · | 1 |
| (한국어 줄 속 영어) mutation (testing·test·analysis) / mutant | 2 | 1 | 1 | · | · | · | · | · | 한국어 뒤 괄호 2 |

찾았으나 0건: 변이 테스팅, 변이 테스트, 돌연변이 테스팅, 돌연변이 테스트, 변이 분석, 돌연변이 분석

예문:
- 「또한 뮤테이션 테스팅(Mutation Testing)을 실시하여 각 테스트 케이스에 대한 효율을 평가 하였다.」 — `kci_mutation_test_dynamic_diagrams` (학술)
- 「본 논문은 심층 신경망에 기반한 버그 담당자 추천 시스템의 품질 좋은 테스트 데이터를 자동적으로 생성하는 방법을 제안하고 돌연변이 소프트웨어 테스팅을 활용하여 자동 생성된 데이터의 품질을 평가 및 분석한다.」 — `kci_mutation_testing_dnn_test_data` (학술)

영어 병기: 권장 꼴이 나온 파일 2개 중 1개가 괄호 영어를 붙였다(대개 붙인다).

### 4.16 conformance test

- **권장: 적합성 시험(conformance testing) — 학술 근거 없음** — 판정 학술 밖
- TTA 단체표준(TTAS.KO-09.0019/R1 적합성 시험 용어) 표제어뿐이다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 적합성 시험 | 2 | 1 | · | 1 | · | · | · | · | 0 |
| (한국어 줄 속 영어) conformance test / conformance testing | 1 | 1 | · | 1 | · | · | · | · | 한국어 뒤 괄호 0 |

찾았으나 0건: 적합성 테스트, 적합성 검사, 준수 테스트, 표준 적합성, 정합성 시험, 컨포먼스 테스트, 호환성 시험

예문:
- 「시험 대상이 적합한 구현임을 시험 (출처: ISO/IEC 9646-1 ITU-T X.290)」 — `tta_term_conformance_testing` (용어사전, 문장이 아닌 항목)

영어 병기: 권장 꼴이 나온 파일 1개 중 0개가 괄호 영어를 붙였다(붙인 곳이 없다).

### 4.17 certified / verified compiler

- **권장: 검증된 컴파일러(verified compiler)** — 판정 적음
- KCI CompCert 논문(김용현·허충길)의 「검증된 C 컴파일러인 CompCert」 1건(그 문장은 130자라 예문에 넣지 않음). certified 에 맞는 「인증된 컴파일러」는 0건.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 검증된 C 컴파일러 | 1 | 1 | 1 | · | · | · | · | · | 0 |
| 컴파일러 검증 | 1 | 1 | 1 | · | · | · | · | · | 0 |
| (한국어 줄 속 영어) (certified·verified) (c )compiler / compiler verification | 4 | 2 | 2 | · | · | · | · | · | 한국어 뒤 괄호 0 |

찾았으나 0건: 검증된 컴파일러, 인증된 컴파일러, 증명된 컴파일러, 정형 검증된 컴파일러, 검증 컴파일러

영어 병기: 권장 꼴이 나온 파일 1개 중 0개가 괄호 영어를 붙였다(붙인 곳이 없다).

### 4.18 mechanized proof

- **권장: 정형 증명(formal proof)·기계적 검증(mechanized verification)** — 판정 있음
- 「기계화된 증명」 0건. 학술은 「정형 증명」(셋: 경북대 과제 보고서 제목, 한경대 이계식 2012 발표, ROSAEC 소식지 2012)과 「기계적 검증」(둘: KAIST 배성경 2013 발표 「JavaScript 의미구조의 기계적 검증」, POSTECH 박성우 2014 발표). 보도·KIAS 는 Lean 증명을 「형식 증명」이라 부른다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 기계적 검증 | 4 | 2 | 2 | · | · | · | · | · | 0 |
| 기계 검증 | 1 | 1 | · | · | · | 1 | · | · | 0 |
| 기계적으로 확인 | 1 | 1 | 1 | · | · | · | · | · | 0 |
| 형식 증명 | 4 | 3 | 1 | · | 1 | 1 | · | · | 0 |
| 정형 증명 | 5 | 3 | 3 | · | · | · | · | · | 0 |
| (한국어 줄 속 영어) mechanized (proof·verification) / machine-checked | 0 | 0 | · | · | · | · | · | · | 한국어 뒤 괄호 0 |

찾았으나 0건: 기계화된 증명, 기계 증명, 기계적 증명, 기계적으로 검증, 기계로 검증, 컴퓨터로 검증

예문:
- 「프로그램의 안전성을 위한 정형 증명 기술」 — `scion_program_safety_formal_proof` (학술, 문장이 아닌 항목)
- 「목표 결과물: Schorr-Waite algorithm 기계적 검증」 — `univ_rosaec_separation_logic_prover_talk_2014` (학술, 문장이 아닌 항목)

영어 병기: 권장 꼴이 나온 파일 5개 중 0개가 괄호 영어를 붙였다(붙인 곳이 없다).

### 4.19 proof obligation

- **권장: 없음 — 영어 proof obligation 유지** — 판정 없음
- 「증명 의무」「증명 책무」 0건. 「증명 목표」(학술 1·위키 1)는 proof goal 뜻이다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 증명 목표 | 3 | 3 | 2 | · | · | · | 1 | · | 0 |
| (한국어 줄 속 영어) proof obligation | 0 | 0 | · | · | · | · | · | · | 한국어 뒤 괄호 0 |

찾았으나 0건: 증명 의무, 증명 책무, 증명 과제, 증명해야 할

### 4.20 correctness (general)

- **권장: 정확성(correctness)** — 판정 있음
- 「올바름」은 학술 셋(정보과학회논문지 2002 「올바름을 보존」, ROSAEC 소식지 2012 「구현의 올바름」, LLM 코드 생성 논문 「기능적 올바름」)과 ROPAS 번역 용례(「정확성, 올바름」).

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 정확성 | 47 | 24 | 12 | 3 | 1 | 1 | 5 | 2 | 3 |
| 정당성 | 6 | 3 | 2 | 1 | · | · | · | · | 0 |
| 올바름 | 6 | 4 | 3 | 1 | · | · | · | · | 0 |
| (한국어 줄 속 영어) correctness | 12 | 8 | 4 | 3 | · | · | 1 | · | 한국어 뒤 괄호 2 |

찾았으나 0건: 정확함

예문:
- 「2020–2024년 주요 해킹 사례 20건을 대상으로 한 평가에서 95%의 탐지율과 1.72초의 평균 지연 시간을 기록하며 기존 도구 대비 정확성과 효율성을 입증하였다.」 — `kci_defi_static_analysis` (학술)
- 「본 논문은 Z 언어를 이용한 휘처 모델의 정형적 명세와 모델검사를 통해서, 휘처 모델의 정확성을 검사하는 기법을 제시한다.」 — `kci_feature_model_z_spec` (학술)

영어 병기: 권장 꼴이 나온 파일 24개 중 3개가 괄호 영어를 붙였다(일부만 붙인다).

### 4.21 correctness proof

- **권장: 정확성 증명(correctness proof) — 학술 근거 약함** — 판정 학술 밖
- TTA 단체표준 용어 「정확성 증명」과 위키의 「정확성을 증명」. 학술 파일은 「건전성 증명」(KCI 2020)처럼 무엇을 증명하는지로 쓴다. 위키 호어 논리 문서의 1건은 수식 바로 뒤에서 시작하는 문장이라 예문에서 뺐다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 정확성 증명 | 1 | 1 | · | 1 | · | · | · | · | 0 |
| 정확성을 증명 | 3 | 2 | · | · | · | · | 2 | · | 0 |
| (한국어 줄 속 영어) (proof of·proving) correctness / correctness proof | 1 | 1 | · | 1 | · | · | · | · | 한국어 뒤 괄호 0 |

찾았으나 0건: 정당성 증명, 올바름 증명

예문:
- 「정확성 증명, proof of correctness」 — `tta_term_proof_of_correctness` (용어사전, 문장이 아닌 항목)
- 「루프와 재귀 프로그램의 유사성 때문에 불변성을 사용하여 루프의 부분 정확성을 증명하는 것은 귀납법을 통해 재귀 프로그램의 정확성을 증명하는 것과 매우 유사하다.」 — `wiki_loop_invariant` (위키)

영어 병기: 권장 꼴이 나온 파일 3개 중 0개가 괄호 영어를 붙였다(붙인 곳이 없다).

### 4.22 concurrency

- **권장: 동시성(concurrency)** — 판정 있음
- 「병행성」 학술 둘. 「멀티쓰레드」는 프로그램 종류를 말할 때.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 동시성 | 28 | 7 | 5 | · | · | · | 1 | 1 | 0 |
| 병행성 | 2 | 2 | 2 | · | · | · | · | · | 0 |
| 병렬성 | 3 | 1 | 1 | · | · | · | · | · | 0 |
| 멀티스레드 | 3 | 2 | 1 | · | · | 1 | · | · | 0 |
| 멀티쓰레드 | 16 | 3 | 3 | · | · | · | · | · | 0 |
| (한국어 줄 속 영어) concurren… | 4 | 2 | 2 | · | · | · | · | · | 한국어 뒤 괄호 1 |

찾았으나 0건: 다중 스레드

예문:
- 「다른 하나는 동시성 분석이다.」 — `univ_snu_rosaec_newsletter_2012` (학술)
- 「예시로는 동시성, 프로시저, 점프 및 포인터에 대한 추론 규칙이 있다.」 — `wiki_hoare_logic` (위키)

영어 병기: 권장 꼴이 나온 파일 7개 중 0개가 괄호 영어를 붙였다(붙인 곳이 없다).

### 4.23 rely-guarantee

- **권장: 없음 — 영어 rely-guarantee 유지** — 판정 없음
- 한국어 후보(의존-보장, 가정-보장 등)와 영어 모두 0건이다.

한국어 후보 모두 0건. 한국어 줄 속 영어: 0회 0개 파일.

찾았으나 0건: 의존-보장, 의존 보장, 신뢰-보장, 가정-보장, 가정 보장, (영어) rely-guarantee, (영어) assume-guarantee

### 4.24 sequential consistency

- **권장: 없음 — 영어 sequential consistency 유지** — 판정 없음
- 「순차 일관성」 0건. 서울대 강지훈 ROSAEC 발표가 영어 sequentially consistent 를 그대로 쓴다.

한국어 후보 모두 0건. 한국어 줄 속 영어: 2회 1개 파일.

찾았으나 0건: 순차 일관성, 순차적 일관성, 순서 일관성, 순차 일관

### 4.25 data race

- **권장: 경합(data race) / 자료경합** — 판정 있음
- KCI 두 편(경상대 전용기 연구실 OpenMP 논문 등)과 정보과학회논문지 2004가 data race 를 「경합」으로 쓰고, 논문 제목에 「자료경합」이 있다. 「데이터 경합」「데이터 레이스」는 0건. 「경쟁 상태」(TTA)는 race condition.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 자료 경합·자료경합 | 1 | 1 | 1 | · | · | · | · | · | 0 |
| 경쟁 상태 | 5 | 3 | 1 | 1 | · | · | · | 1 | 0 |
| 경쟁 조건 | 2 | 2 | · | · | 2 | · | · | · | 0 |
| 경합 | 27 | 3 | 3 | · | · | · | · | · | 0 |
| (한국어 줄 속 영어) data race / race condition | 4 | 2 | 1 | 1 | · | · | · | · | 한국어 뒤 괄호 0 |

찾았으나 0건: 데이터 레이스, 데이터 경쟁, 데이터 경합, 경합 조건, 레이스 컨디션

예문:
- 「공유메모리 병렬프로그램의 디버깅을 위해서 비결정적인 수행결과를 초래하는 경합을 탐지하는 것은 중요하다.」 — `kci_first_race_access_history` (학술)
- 「디렉티브를 가진 프로그램에서 경합은 프로그램의 의도하지 않은 비결정적 수행결과를 초래하기 때문에 디버깅을 위해서 반드시 탐지되어야 한다.」 — `kci_openmp_data_race_tool` (학술)

영어 병기: 권장 꼴이 나온 파일 3개 중 0개가 괄호 영어를 붙였다(붙인 곳이 없다).

### 4.26 model checking

- **권장: 모델 체킹(model checking)** — 판정 있음(두 꼴)
- 학술은 「모델 체킹」이 많고, TTA 표제어(TTAK.KO-11.0117)·ETRI·보도는 「모델 검사」. 둘 다 근거가 있으나 학술 쓰임을 따른다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 모델 검사 | 16 | 7 | 3 | 2 | 1 | 1 | · | · | 4 |
| 모델 체킹 | 40 | 10 | 10 | · | · | · | · | · | 0 |
| 모델 확인 | 1 | 1 | · | · | · | · | 1 | · | 0 |
| 모델 검증·모델검증 | 19 | 4 | 2 | 2 | · | · | · | · | 0 |
| 모델 체커 | 7 | 4 | 4 | · | · | · | · | · | 0 |
| 모델 검사기 | 1 | 1 | · | 1 | · | · | · | · | 0 |
| (한국어 줄 속 영어) model check… | 8 | 8 | 4 | 2 | 1 | 1 | · | · | 한국어 뒤 괄호 4 |

예문:
- 「FBD 프로그램을 검증하기 위해서 먼저 FBD 프로그램을 검증언어인 Verilog로 변환하고, 변환된 Verilog 모델에 대해 SMV 모델체커를 호출해 모델체킹을 수행한다.」 — `kci_fbd_plc_formal_verification` (학술)
- 「본 연구에서는 추상 도달가능성 그래프(ARG) 기반의 소프트웨어 모델체킹에서 그래프 탐색전략을 설정할 수 있는 새로운 방법을 제시한다.」 — `ksci_arg_model_checking_block_encoding` (학술)

영어 병기: 권장 꼴이 나온 파일 10개 중 0개가 괄호 영어를 붙였다(붙인 곳이 없다).

### 4.27 static analysis

- **권장: 정적 분석(static analysis)** — 판정 있음
- 출현 336회 가운데 붙여 쓴 「정적분석」이 190회, 띄어 쓴 「정적 분석」이 146회다. 한글 맞춤법 제50항(전문 용어는 단어별로 띄어 씀을 원칙으로 하되 붙여 쓸 수 있음)에 따라 띄어 쓴 꼴을 권한다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 정적 분석 | 336 | 26 | 20 | 1 | 3 | · | 1 | 1 | 6 |
| 정적 프로그램 분석 | 6 | 4 | 3 | · | · | · | 1 | · | 2 |
| 정적 검사 | 2 | 2 | 1 | · | 1 | · | · | · | 0 |
| 정적 검증 | 5 | 2 | 2 | · | · | · | · | · | 1 |
| 정적 분석기 | 18 | 8 | 7 | · | · | · | 1 | · | 0 |
| 프로그램 분석 | 58 | 16 | 14 | 1 | · | · | 1 | · | 3 |
| (한국어 줄 속 영어) static (program )analy… | 15 | 10 | 6 | 1 | 2 | · | 1 | · | 한국어 뒤 괄호 10 |

예문:
- 「본 논문은 스마트 컨트랙트 IR(Intermediate Representation)을 기반으로 연산 흐름, 상태 변화, 권한 검증 패턴을 통합 분석하는 지능형 정적 분석 프레임워크를 제안한다.」 — `kci_defi_static_analysis` (학술)
- 「스트립 바이너리는 디버깅 정보가 제거되어 있어 기존 소스 코드 기반의 정적 분석 기법을 그대로 적용하기 어렵다.」 — `kci_llm_stripped_binary_vuln` (학술)

영어 병기: 권장 꼴이 나온 파일 26개 중 6개가 괄호 영어를 붙였다(일부만 붙인다).

### 4.28 path traversal vulnerability

- **권장: 경로 탐색(path traversal) 취약점 — 학술 근거 없음(보안 공지·보도·블로그 꼴)** — 판정 학술 밖(기관·보도·블로그)
- 취약점 이름의 「경로 탐색」은 보호나라 공지(「경로 탐색(Path Traversal)으로 인해 발생하는 정보노출 취약점」), 디지털데일리(「경로 탐색(CVE-2023-25914)」), 안랩 블로그(「경로 탐색(Directory Traversal, 상위 경로 접근) 취약점」)에 있다. 판정은 뒤에 「취약점」·괄호 영어·괄호 CVE 번호가 붙은 「경로 탐색」 줄로 셌다. 「경로 탐색」 줄의 학술 셋은 퍼징이 프로그램 실행 경로를 찾아 나간다는 뜻(path exploration)이고, LY 블로그 1건도 취약점 이름이 아니다. KISA 소프트웨어 보안약점 진단가이드의 항목 이름은 「경로 조작 및 자원 삽입」이고 본문은 「경로조작」「경로순회」, TTA 표제어는 「디렉터리 접근 공격(Directory Traversal)」. 보안약점 이름으로 쓸 때는 KISA 꼴을 쓴다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 경로 탐색 취약점 | 1 | 1 | · | · | · | · | · | 1 | 0 |
| 경로 탐색 | 11 | 7 | 3 | · | 1 | 1 | · | 2 | 2 |
| 경로 탐색(취약점 뜻: 뒤에 취약점·괄호 영어·괄호 CVE) | 6 | 3 | · | · | 1 | 1 | · | 1 | 3 |
| 경로 조작 및 자원 삽입 | 5 | 3 | · | · | 3 | · | · | · | 0 |
| 경로 조작 | 14 | 3 | · | · | 3 | · | · | · | 0 |
| 경로 순회 | 6 | 1 | · | · | 1 | · | · | · | 1 |
| 디렉터리 접근 | 1 | 1 | · | 1 | · | · | · | · | 0 |
| (영어) path traversal | 3 | 2 | · | · | 2 | · | · | · | 0 |
| (영어) directory traversal | 4 | 4 | · | 1 | 2 | · | · | 1 | 0 |
| (한국어 줄 속 영어) path traversal / directory traversal | 6 | 4 | · | 1 | 2 | · | · | 1 | 한국어 뒤 괄호 5 |

찾았으나 0건: 디렉터리 트래버설, 디렉토리 트래버설, 디렉터리 순회, 디렉토리 순회, 경로 이동, 상위 디렉터리, 상위 디렉토리, 경로 traversal

예문:
- 「CVE-2026-59310 Broadcom VMware vCenter Server의 경로 탐색(Directory Traversal, 상위 경로 접근) 취약점으로, 호스트 시스템에서 임의 코드 실행이 가능했다.」 — `blog_ahnlab_vuln_trends_path_traversal` (블로그)

영어 병기: 권장 꼴이 나온 파일 3개 중 3개가 괄호 영어를 붙였다(대개 붙인다).

### 4.29 path normalization

- **권장: 없음 — 영어 path normalization 유지** — 판정 없음
- 「경로 정규화」 0건이다. 「정규화」는 다른 뜻으로 2건 있다.

한국어 후보 모두 0건. 한국어 줄 속 영어: 0회 0개 파일.

찾았으나 0건: 경로 정규화, 경로 표준화, 정규화된 경로, 정규 경로, 경로 정상화, 경로 검증

### 4.30 CVE

- **권장: CVE(약어 그대로)** — 판정 있음
- TTA 표제어는 「공통 보안 취약성 및 노출(CVE)」. 글에서는 CVE-연도-번호 꼴로 쓴다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CVE | 68 | 11 | 5 | 1 | 1 | 3 | · | 1 | 2 |
| 공통 취약점 및 노출 | 1 | 1 | · | · | · | 1 | · | · | 1 |
| (한국어 줄 속 영어) common vulnerabilities and exposures | 1 | 1 | 1 | · | · | · | · | · | 한국어 뒤 괄호 0 |

찾았으나 0건: 공통 취약성 및 노출, 취약점 식별 번호, CVE 번호

예문:
- 「이 목록은 CVE 명칭(일련 번호 포함), 취약성 및 노출 개요, 대응 참조 사항 등으로 작성된다.」 — `tta_term_cve` (용어사전)
- 「7일 SK쉴더스 보안리포트에 따르면 10월 공개된 PHP 취약점 'CVE-2026-109618'과 'CVE-2026-109619'는 모두 원격코드실행(RCE)을 허용하는 보안 결함이다.」 — `news_bloter_php_memory_rce` (보도)

영어 병기: 권장 꼴이 나온 파일 11개 중 2개가 괄호 영어를 붙였다(일부만 붙인다).

### 4.31 patch

- **권장: 패치(patch)** — 판정 있음
- 「보안 패치」「보안 업데이트」도 쓰인다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 패치 | 92 | 16 | 5 | 1 | 2 | 4 | 1 | 3 | 0 |
| 보안 업데이트 | 5 | 2 | · | · | 1 | · | 1 | · | 0 |
| 보안 패치 | 3 | 2 | · | · | · | 1 | 1 | · | 0 |
| 수정 패치 | 1 | 1 | · | · | · | 1 | · | · | 0 |
| 패치 적용 | 1 | 1 | · | · | · | · | · | 1 | 0 |
| (한국어 줄 속 영어) patch… | 4 | 3 | 1 | · | 1 | · | · | 1 | 한국어 뒤 괄호 1 |

예문:
- 「이런 문제점을 해결하기 위해 자동화된 방법으로 보안 취약점을 탐색하고, 패치하여 / 악의적인 공격자에게 공격 기회를 줄 수 있는 보안 취약점을 사전에 대응 할 수 있는 기술이 필요하다.」 — `ksci_hybrid_fuzzing_binary` (학술)
- 「제로데이 공격(zero-day attack, 보안 취약점이 패치되기 전 이를 악용해 공격하는 해킹 기법)을 파악하는 데에도 사용하는 것으로 알려져 있다.」 — `tta_term_fuzzing` (용어사전)

영어 병기: 권장 꼴이 나온 파일 16개 중 0개가 괄호 영어를 붙였다(붙인 곳이 없다).

### 4.32 coding agent

- **권장: 코딩 에이전트(coding agent)** — 판정 학술 밖
- 학술 0건. NIA AI 용어 해설 2026(「코딩 에이전트(Coding Agent)」)과 TTA·보도·블로그.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 코딩 에이전트 | 22 | 5 | · | 1 | 2 | 1 | · | 1 | 2 |
| AI 코딩 에이전트 | 1 | 1 | · | · | · | 1 | · | · | 0 |
| 코딩 어시스턴트 | 1 | 1 | · | · | · | 1 | · | · | 0 |
| 코딩 도구 | 1 | 1 | · | 1 | · | · | · | · | 0 |
| AI 에이전트 | 30 | 7 | · | · | 3 | 2 | · | 2 | 0 |
| (한국어 줄 속 영어) coding agent / code agent | 2 | 2 | · | · | 1 | · | · | 1 | 한국어 뒤 괄호 2 |

찾았으나 0건: 코드 에이전트, 소프트웨어 엔지니어링 에이전트, AI 코딩 도구, 코딩 비서

예문:
- 「에이전틱 엔지니어링은 코드를 쓰고 실행할 수 있는 코딩 에이전트에게 개발 작업의 상당 부분을 맡기고, 사람은 요구사항을 정하고 작업을 나누며 결과를 검증하는 개발 방식입니다.」 — `nia_ai_terms_2026_agentic_engineering_security` (기관)
- 「코딩 에이전트(Coding Agent)는 자연어로 받은 목표를 소프트웨어 작업으로 처리하는 AI 에이전트입니다.」 — `nia_ai_terms_2026_coding_agent` (기관)

영어 병기: 권장 꼴이 나온 파일 5개 중 2개가 괄호 영어를 붙였다(일부만 붙인다).

### 4.33 agentic

- **권장: 에이전틱(agentic) — 보도·기관만** — 판정 학술 밖
- NIA 「에이전틱 엔지니어링」, 지디넷 칼럼 「에이전틱 AI」. 학술 0건.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 에이전틱 | 13 | 2 | · | · | 1 | 1 | · | · | 0 |
| 에이전틱 AI | 2 | 1 | · | · | · | 1 | · | · | 0 |
| 에이전틱 엔지니어링 | 9 | 1 | · | · | 1 | · | · | · | 0 |
| 에이전트 기반 | 1 | 1 | · | · | · | · | · | 1 | 0 |
| 자율형 | 5 | 1 | · | · | · | 1 | · | · | 0 |
| (한국어 줄 속 영어) agentic | 1 | 1 | · | · | 1 | · | · | · | 한국어 뒤 괄호 1 |

찾았으나 0건: 에이전틱 코딩, 에이전트형, 에이전트적

예문:
- 「좁게는 에이전트가 결제까지 하는 에이전틱 커머스(Agentic Commerce)를 뜻하고, 넓게는 에이전트를 설치·운영·호스팅하는 서비스와 모델 사용량 시장까지 포함합니다.」 — `nia_ai_terms_2026_agentic_engineering_security` (기관)
- 「앤트로픽은 이 표준도 MCP처럼 에이전틱 AI 재단(AAIF)에 기증했다.」 — `news_zdnet_agentic_coding_2026` (보도)

영어 병기: 권장 꼴이 나온 파일 2개 중 0개가 괄호 영어를 붙였다(붙인 곳이 없다).

### 4.34 large language model

- **권장: 대규모 언어 모델(LLM)** — 판정 있음
- 「대형 언어 모델」 학술 셋, 「거대 언어 모델」 학술 하나. 약어 LLM 이 가장 많다(학술 11개 파일).

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 대규모 언어 모델 | 22 | 10 | 6 | 2 | · | · | 1 | 1 | 5 |
| 대형 언어 모델 | 14 | 6 | 3 | · | · | 1 | 2 | · | 3 |
| 거대 언어 모델 | 64 | 2 | 1 | · | · | · | 1 | · | 0 |
| LLM | 318 | 19 | 11 | · | 1 | 1 | 2 | 4 | 1 |
| (한국어 줄 속 영어) large language model | 4 | 4 | 1 | · | 1 | · | 1 | 1 | 한국어 뒤 괄호 2 |

찾았으나 0건: 초거대 언어 모델, 초거대 AI

예문:
- 「이 연구는 ChatGPT와 PaLM 2, 두 대규모 언어 모델의 소수 검증 능력을 심층적으로 조사한다.」 — `kci_llm_primality_testing_eval` (학술)
- 「본 논문에서는 이러한 문제를 해결하기 위해, 대규모 언어 모델을 활용한 스트립 바이너리의 메모리 보안 약점 탐지 프레임워크를 제안한다.」 — `kci_llm_stripped_binary_vuln` (학술)

영어 병기: 권장 꼴이 나온 파일 10개 중 5개가 괄호 영어를 붙였다(대개 붙인다).

### 4.35 hallucination

- **권장: 환각(hallucination)** — 판정 있음
- TTA 표제어는 「허위 생성」(동의어 환각).

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 환각 | 22 | 8 | 3 | 1 | 2 | · | 2 | · | 2 |
| 할루시네이션 | 1 | 1 | · | · | · | · | · | 1 | 0 |
| 환각 현상 | 3 | 3 | 1 | 1 | 1 | · | · | · | 0 |
| 허위 생성 | 2 | 1 | · | 1 | · | · | · | · | 0 |
| (한국어 줄 속 영어) hallucinat… | 7 | 6 | 2 | 1 | 1 | · | 1 | 1 | 한국어 뒤 괄호 3 |

예문:
- 「대형 언어 모델은 뛰어난 성능에도 불구하고, 사실과 다른 정보를 생성하는 환각 문제로 신뢰성에 한계를 보인다.」 — `kci_llm_hallucination_self_verification` (학술)
- 「허위 생성(hallucination, 환각)은 생성형 인공지능(AI) 모델에서 주로 발생한다.」 — `tta_term_hallucination` (용어사전)

영어 병기: 권장 꼴이 나온 파일 8개 중 2개가 괄호 영어를 붙였다(일부만 붙인다).

### 4.36 benchmark

- **권장: 벤치마크(benchmark)** — 판정 있음

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 벤치마크 | 13 | 6 | 3 | · | 1 | · | 1 | 1 | 0 |
| 평가 데이터셋 | 1 | 1 | 1 | · | · | · | · | · | 0 |
| (한국어 줄 속 영어) benchmark | 1 | 1 | 1 | · | · | · | · | · | 한국어 뒤 괄호 0 |

찾았으나 0건: 성능 평가 기준

예문:
- 「이는 실제 Bug 사례를 바탕으로 Regression fuzzing 평가를 위해 고안된 최초의 벤치마크로 후속 연구에 활용이 기대됨.」 — `scion_fuzzing_continuous_testing` (학술)
- 「코딩 에이전트의 실력을 재는 벤치마크(같은 문제를 풀게 해 점수를 비교하는 시험)로는 SWE-bench가 있습니다.」 — `nia_ai_terms_2026_coding_agent` (기관)

영어 병기: 권장 꼴이 나온 파일 6개 중 0개가 괄호 영어를 붙였다(붙인 곳이 없다).

### 4.37 autoformalization

- **권장: 자동 형식화(autoformalization) — 학술 1편** — 판정 적음(1편)
- 고등과학원 HORIZON 글 한 편(이시우 2026)뿐이다. 이 연재는 문장 교정에 Claude 를 썼다고 밝힌다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 자동 형식화 | 14 | 1 | 1 | · | · | · | · | · | 0 |
| 형식화 | 61 | 7 | 3 | · | 1 | 1 | 2 | · | 1 |
| 정형화 | 31 | 6 | 4 | · | 1 | 1 | · | · | 1 |
| (한국어 줄 속 영어) auto-formaliz… / formalization | 5 | 4 | 3 | · | · | · | 1 | · | 한국어 뒤 괄호 2 |

찾았으나 0건: 자동 정형화, 오토포멀라이제이션

예문:
- 「실제로 자동 형식화 AI들을 잘 이용해서 수학 연구를 좀 더 효율적으로 한 두 가지 예시를 소개하고자 합니다.」 — `kias_horizon_formalization_ai_2` (학술)

영어 병기: 권장 꼴이 나온 파일 1개 중 0개가 괄호 영어를 붙였다(붙인 곳이 없다).

### 4.38 vibe coding

- **권장: 바이브 코딩(vibe coding)** — 판정 학술 밖
- 학술 0건. TTA·NIA·위키·보도가 쓰고, 대부분 처음에 영어를 붙인다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 바이브 코딩 | 33 | 4 | · | 1 | 1 | 1 | 1 | · | 3 |
| (한국어 줄 속 영어) vibe coding | 17 | 4 | · | 1 | 1 | 1 | 1 | · | 한국어 뒤 괄호 16 |

예문:
- 「바이브 코딩이라는 표현에는 코드의 세부 구현보다 원하는 기능과 결과에 집중하고, 인공지능과의 반복적인 상호작용을 통해 개발을 진행한다는 의미가 포함되어 있다.」 — `tta_term_vibe_coding` (용어사전)
- 「바이브 코딩이 생성된 코드를 자세히 보지 않고 결과물의 작동 여부에 집중하는 방식이라면, 에이전틱 엔지니어링은 누군가 그 코드에 책임을 진다는 전제에서 출발합니다.」 — `nia_ai_terms_2026_agentic_engineering_security` (기관)

영어 병기: 권장 꼴이 나온 파일 4개 중 3개가 괄호 영어를 붙였다(대개 붙인다).

### 4.39 machine code

- **권장: 기계어(machine code)** — 판정 있음
- 「바이너리」는 실행 파일을 가리킬 때.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 기계어 | 49 | 5 | 3 | 1 | · | · | 1 | · | 1 |
| 기계 코드 | 2 | 1 | 1 | · | · | · | · | · | 0 |
| 머신 코드 | 1 | 1 | 1 | · | · | · | · | · | 0 |
| 바이너리 코드 | 2 | 1 | 1 | · | · | · | · | · | 0 |
| 바이너리 | 51 | 12 | 8 | · | 1 | · | 2 | 1 | 1 |
| (한국어 줄 속 영어) machine code / binary code | 1 | 1 | · | · | · | · | 1 | · | 한국어 뒤 괄호 0 |

찾았으나 0건: 기계어 코드, 이진 코드

예문:
- 「하지만 검증된 소스 프로그램을 기계어로 컴파일하는 과정에 오류가 없음을 보이지 않고서는 실행 프로그램에 오류가 없다고 확신할 수 없다.」 — `ksci_kiise_mag_compiler_translation_validation_2016` (학술)
- 「기계어(機械語, machine code)는 컴퓨터의 중앙 처리 장치(CPU)를 제어하는 데 사용되는 명령어 집합으로 구성된 컴퓨터 코드이다.」 — `wiki_machine_code` (위키)

영어 병기: 권장 꼴이 나온 파일 5개 중 1개가 괄호 영어를 붙였다(일부만 붙인다).

### 4.40 refinement proof

- **권장: 없음 — 영어 refinement 유지** — 판정 없음
- 「정제 증명」 0건. KCI CompCert 논문은 컴파일러 증명에 「시뮬레이션 기반 증명」을 쓴다(뜻이 다르므로 대신 쓰지는 않는다).

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 시뮬레이션 기반 증명 | 1 | 1 | 1 | · | · | · | · | · | 0 |
| (한국어 줄 속 영어) refinement (proof·relation) / simulation proof | 0 | 0 | · | · | · | · | · | · | 한국어 뒤 괄호 0 |

찾았으나 0건: 정제 증명, 상세화 증명, 세분화 증명, 시뮬레이션 증명, 정제 관계

### 4.41 memory safety

- **권장: 메모리 안전성(memory safety)** — 판정 있음
- 보도는 「메모리 안전」.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 메모리 안전성 | 17 | 3 | 3 | · | · | · | · | · | 1 |
| 메모리 안전 | 30 | 4 | 3 | · | · | 1 | · | · | 0 |
| 메모리 안정성 | 1 | 1 | · | · | · | 1 | · | · | 0 |
| 메모리 오류 | 3 | 2 | 1 | · | · | 1 | · | · | 0 |
| (한국어 줄 속 영어) memory safe… | 6 | 3 | 3 | · | · | · | · | · | 한국어 뒤 괄호 1 |

찾았으나 0건: 메모리 안전하지

예문:
- 「안전한 코드란 타입 안전성과 메모리 안전성을 확보해서 해킹 위험을 제거한 프로그램을 의미한다.」 — `ksci_kiise_mag_embedded_dsl_shallow_deep_embedding_2018` (학술)

영어 병기: 권장 꼴이 나온 파일 3개 중 1개가 괄호 영어를 붙였다(일부만 붙인다).

## 5. 리뷰에 더 필요한 용어

### 5.1 tool names

- **권장: Lean·Coq·Isabelle·CompCert 는 영어 그대로** — 판정 있음
- 학술은 Lean·Coq 을 영어로 쓴다. 보도·기관 일부가 「린(Lean)」. 위 표의 Lean 줄은 영어 낱말 Lean 이 나온 파일이다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Lean | 68 | 9 | 3 | · | 2 | 3 | 1 | · | 0 |
| 린(Lean) | 3 | 3 | · | · | 1 | 2 | · | · | 3 |
| Coq | 105 | 13 | 13 | · | · | · | · | · | 1 |
| Rocq | 1 | 1 | 1 | · | · | · | · | · | 0 |
| Isabelle | 8 | 5 | 5 | · | · | · | · | · | 0 |
| CompCert | 5 | 2 | 2 | · | · | · | · | · | 0 |
| seL4 | 1 | 1 | 1 | · | · | · | · | · | 0 |
| Dafny | 1 | 1 | 1 | · | · | · | · | · | 0 |
| mathlib | 6 | 2 | 1 | · | · | · | 1 | · | 0 |
| Mathlib | 2 | 2 | 1 | · | · | · | 1 | · | 0 |
| (한국어 줄 속 영어) lean 4 / coq / isabelle | 103 | 15 | 13 | · | · | 1 | 1 | · | 한국어 뒤 괄호 1 |

찾았으나 0건: 이자벨, 컴프서트

예문:
- 「대표적으로 Coq*, Agda**, Lean*** 등이 대표적이다」 — `kci_hoare_logic_curry_howard` (학술)
- 「HOL, Isabelle, Coq/Rocq, Agda, Metamath, Mizar 등 여러 형식 언어들이 있지만, 그 중에서도 요즘 수학자들에게 가장 친숙한 언어는 아마 Lean1 일 것입니다.」 — `kias_horizon_formalization_ai_2` (학술)

영어 병기: 권장 꼴이 나온 파일 9개 중 0개가 괄호 영어를 붙였다(붙인 곳이 없다).

### 5.2 checker / validator (proof or result checking)

- **권장: 검증기(verifier) / 검산기(validator)** — 판정 있음
- 「검산기」는 학술 셋으로 모두 서울대 허충길·이광근 쪽 글이다: 정보과학회지 2016(허충길, 번역 검증의 검산기), ROSAEC 발표 둘(2014, LLVM 최적화 단계의 검산기와 분석 결과 검산기 SparrowBerry). 증명을 다시 확인하는 도구는 같은 허충길 2016 이 「증명 확인기(Proof Checker)」로 부른다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 검산기 | 57 | 3 | 3 | · | · | · | · | · | 1 |
| 검산 | 126 | 4 | 4 | · | · | · | · | · | 0 |
| 증명 검사기 | 1 | 1 | · | · | · | 1 | · | · | 0 |
| 증명 확인기 | 1 | 1 | 1 | · | · | · | · | · | 1 |
| 검증기 | 29 | 11 | 8 | 2 | 1 | · | · | · | 2 |
| 검사기 | 7 | 4 | 1 | 1 | 1 | 1 | · | · | 0 |
| 독립 검증 | 1 | 1 | · | · | · | 1 | · | · | 0 |
| (한국어 줄 속 영어) checker / validator | 18 | 5 | 5 | · | · | · | · | · | 한국어 뒤 괄호 3 |

찾았으나 0건: 증명 검증기

예문:
- 「LLVM 컴파일러의 오류를 완벽하게 검출하기 위해 우리는 번역 검산기(Translation Validator)라는 도구를 개발한다.」 — `ksci_kiise_mag_compiler_translation_validation_2016` (학술)
- 「생성된 검증조건은 검증조건 / 검증기를 통해 검증된다.」 — `ksci_bytecode_vc_birs` (학술)

영어 병기: 권장 꼴이 나온 파일 14개 중 3개가 괄호 영어를 붙였다(일부만 붙인다).

### 5.3 program verification

- **권장: 프로그램 검증(program verification)** — 판정 있음

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 프로그램 검증 | 26 | 14 | 12 | 1 | · | · | 1 | · | 0 |
| 소프트웨어 검증 | 11 | 8 | 8 | · | · | · | · | · | 0 |
| 코드 검증 | 7 | 6 | 4 | · | · | 1 | 1 | · | 0 |
| 프로그램 증명 | 1 | 1 | 1 | · | · | · | · | · | 0 |
| (한국어 줄 속 영어) program verification / software verification | 2 | 2 | 1 | 1 | · | · | · | · | 한국어 뒤 괄호 0 |

예문:
- 「또한 우리가 정의한 모델을 프로그램 검증에 사용할 수 있도록 시뮬레이션 기반 증명 방법론을 새로 정의하고 적합성(Adequacy)을 증명했다.」 — `kci_intptr_memory_model_compcert` (학술)
- 「대표적인 소스 프로그램 검증 도구로 Astrée라는 정적 분석기가 있다.」 — `ksci_kiise_mag_compiler_translation_validation_2016` (학술)

영어 병기: 권장 꼴이 나온 파일 14개 중 0개가 괄호 영어를 붙였다(붙인 곳이 없다).

### 5.4 abstract interpretation

- **권장: 요약 해석(abstract interpretation)** — 판정 있음
- 학술 열하나 가운데 열이 서울대·ROSAEC 자료이거나 그 출신의 글(고려대 오학주 강의, KAIST 허기홍 발표)이고, 경북대 과제 보고서(ScienceON)도 쓴다. 「추상 해석」 0건.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 요약 해석·요약해석 | 30 | 12 | 11 | · | · | · | 1 | · | 4 |
| (한국어 줄 속 영어) abstract interpretation | 7 | 5 | 5 | · | · | · | · | · | 한국어 뒤 괄호 5 |

찾았으나 0건: 추상 해석·추상해석

예문:
- 「모델 검사를 통한 명령형 언어의 핵심부분에 대한 정보흐름의 안전성 분석등 타입이론과 요약해석에 기반한 프로그램 안전성 검증을 연구하였다.」 — `scion_program_safety_formal_proof` (학술)
- 「요약해석 이론의 틀속에서 쉽게 찾아졌다.」 — `univ_snu_rosaec_newsletter_2011` (학술)

영어 병기: 권장 꼴이 나온 파일 12개 중 4개가 괄호 영어를 붙였다(일부만 붙인다).

### 5.5 proof (general)

- **권장: 증명(proof)** — 판정 있음

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 증명 | 472 | 58 | 36 | 8 | 3 | 4 | 5 | 2 | 2 |
| (한국어 줄 속 영어) proof | 25 | 15 | 13 | 1 | · | · | · | 1 | 한국어 뒤 괄호 2 |

예문:
- 「증명을 위한 언어인 Coq은 구성 논리 체계를 가지고 있어 배중률이 증명되지 않는다.」 — `kci_coq_lem_proof_structure` (학술)
- 「컴퓨터 프로그램의 건전성 증명, 즉, 구현된 프로그램이 원하는 성질을 갖는다는 것을 확인해주는 수학적 증명의 중요성이 점점 커져 왔다.」 — `kci_hoare_logic_curry_howard` (학술)

영어 병기: 권장 꼴이 나온 파일 58개 중 2개가 괄호 영어를 붙였다(일부만 붙인다).

### 5.6 lemma

- **권장: 보조정리(lemma)** — 판정 적음
- 학술 1(ROSAEC 소식지 2011, 띄어 쓴 「보조 정리」)·위키 1.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 보조정리·보조 정리 | 3 | 2 | 1 | · | · | · | 1 | · | 0 |
| (한국어 줄 속 영어) lemma | 5 | 3 | 3 | · | · | · | · | · | 한국어 뒤 괄호 0 |

찾았으나 0건: 렘마, 補助定理

예문:
- 「이 논문 본문에는 나오지 않 / 지만 증명에서 가장 핵심적인 보조 정리가 하나 있는데, 이 명제를 찾는 것 / 이 가장 힘들었습니다.」 — `univ_snu_rosaec_newsletter_2011` (학술)
- 「"모든 논리적 공리는 항진"이라는 것과 "모든 논리적 추론규칙(보통 전건 긍정을 포함)은 타당성을 가진다"는 보조정리를 바탕으로 증명은 쉽게 끝난다.」 — `wiki_soundness` (위키)

영어 병기: 권장 꼴이 나온 파일 2개 중 0개가 괄호 영어를 붙였다(붙인 곳이 없다).

### 5.7 formalization

- **권장: 정형화(formalization) / 형식화(수학 형식화)** — 판정 있음(두 꼴)
- PL 논문(이계식, 신승철)은 「정형화」, 수학 형식화를 다룬 KIAS 글·위키·보도는 「형식화」.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 형식화 | 61 | 7 | 3 | · | 1 | 1 | 2 | · | 1 |
| 정형화 | 31 | 6 | 4 | · | 1 | 1 | · | · | 1 |
| (한국어 줄 속 영어) formalization | 4 | 4 | 3 | · | · | · | 1 | · | 한국어 뒤 괄호 2 |

예문:
- 「본 논문은 Symbolic LD의 의미구조를 자연 의미구조 기법으로 정의하고, 증명 보조기 Coq을 이용하여 정형화하였다.」 — `ksci_ld_semantics_coq` (학술)
- 「Lean으로 작성된 라이브러리 중 하나인 mathlib2 은 수학에서 사용하는 여러 개념들과 정리들을 Lean으로 형식화해서 모아놓은 일종의 디지털 도서관입니다.」 — `kias_horizon_formalization_ai_2` (학술)

영어 병기: 권장 꼴이 나온 파일 13개 중 2개가 괄호 영어를 붙였다(일부만 붙인다).

### 5.8 type system

- **권장: 타입 시스템(type system)** — 판정 있음
- ROSAEC 소식지·ROPAS 번역 용례는 「타입 체계」.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 타입 시스템 | 37 | 9 | 8 | · | · | · | · | 1 | 2 |
| 타입 체계 | 9 | 3 | 2 | 1 | · | · | · | · | 0 |
| 타입 검사 | 20 | 6 | 5 | · | · | · | · | 1 | 3 |
| 타입검증 | 2 | 1 | 1 | · | · | · | · | · | 1 |
| (한국어 줄 속 영어) type system / type check… | 22 | 10 | 8 | · | · | · | · | 2 | 한국어 뒤 괄호 6 |

찾았으나 0건: 형 체계, 유형 체계

예문:
- 「새로운 구문, 타입시스템, 런타임 시맨틱스, 코드 생성기 등을 설계하고 구현하는 것을 피할 수 있어 DSL 개발의 지름길로 여겨진다.」 — `ksci_kiise_mag_embedded_dsl_shallow_deep_embedding_2018` (학술)
- 「자바스크립트의 약한 타입 시스템이나 동적 특성 외에도 코드 문제를 즉시 확인해주는 컴파일러(compiler)의 부재는 더욱 코드 품질 관리를 어렵게 합니다.」 — `blog_samsungsds_js_static_analysis` (블로그)

영어 병기: 권장 꼴이 나온 파일 9개 중 2개가 괄호 영어를 붙였다(일부만 붙인다).

### 5.9 dependent type

- **권장: 의존 타입(dependent type) — 위키 1** — 판정 학술 밖(위키 1)
- Lean 위키 「의존 타입 이론」뿐.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 의존 타입 | 1 | 1 | · | · | · | · | 1 | · | 0 |
| (한국어 줄 속 영어) dependent type | 2 | 1 | 1 | · | · | · | · | · | 한국어 뒤 괄호 0 |

찾았으나 0건: 의존 유형, 의존형, 종속 타입

예문:
- 「Lean은 의존 타입 이론을 논리적 기반으로 사용하며, 사용자가 전술(영어: tactic)이나 자동화 도구로 구성한 증명은 작은 핵심 검사 프로그램인 커널(영어: kernel)이 확인한다.」 — `wiki_lean` (위키)

영어 병기: 권장 꼴이 나온 파일 1개 중 0개가 괄호 영어를 붙였다(붙인 곳이 없다).

### 5.10 assertion

- **권장: assertion(영어 유지). 한국어를 쓰면 단언(assertion)** — 판정 갈림(학술 1편씩) (근거 후보의 학술 파일 수로만 보면 「적음」)
- 학술 쓰임은 한 편씩 갈린다: 인하대 BIRS 논문은 「단언(assert)」(검증 조건을 만드는 기본경로의 끝점), 정보과학회지 2018(신승철)은 「조건식(assertion)」(Ivory 가 넣는 검사식)이고 같은 글에서 「조건식(precondition과 postcondition)」도 쓴다. 위키(호어 논리·루프 불변성)는 「표명(assertion)」. 「조건식」은 KCI 2020 호어 논리 논문에서 while 문의 조건 B 를, ROPAS 번역 용례에서 proposition·predicate 를 가리켜 뜻이 넓으므로, 한 낱말로 옮길 때는 「단언」을 쓰고 영어를 붙인다. 「표명」은 CC 평가 논문의 「보안목표명세서」 속 글자와 보도의 「신뢰를 표명했다」(일반 뜻)를 세지 않았다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 단언 | 1 | 1 | 1 | · | · | · | · | · | 1 |
| 표명(「목표명세서」 속 글자, 「표명했다」 뺌) | 10 | 2 | · | · | · | · | 2 | · | 2 |
| 조건식(assertion·precondition) 붙임 | 2 | 1 | 1 | · | · | · | · | · | 1 |
| (한국어 줄 속 영어) assertion | 3 | 3 | 1 | · | · | · | 2 | · | 한국어 뒤 괄호 3 |

찾았으나 0건: 어서션, 단언문, 단정문

예문:
- 「기본경로의 / 시작점은 함수 전조건(requires 절)이나 루프 불변자일 수 / 있고 기본경로의 끝점은 루프 불변자, 단언(assert), 또는 함 / 수 후조건(ensures 절)이 될 수 있다.」 — `ksci_bytecode_vc_birs` (학술)
- 「그 외에도 Ivory는 타입검사로 보장할 수 없는 두 가지 부류에 대하여 조건식(assertion)을 삽입하고 이에 대한 검증은 차후에 모델체커나 기호실행기를 이용할 수 있도록 하고 있다.」 — `ksci_kiise_mag_embedded_dsl_shallow_deep_embedding_2018` (학술)

영어 병기: 권장 꼴이 나온 파일 1개 중 1개가 괄호 영어를 붙였다(대개 붙인다).

### 5.11 false positive / negative

- **권장: 오탐(false positive) / 미탐(false negative)** — 판정 있음
- 정적 분석의 false alarm 은 서울대·ROSAEC 자료와 오학주 2016 이 「허위 경보」(「허위 경보율」)로 쓴다(학술 넷).

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 오탐 | 26 | 11 | 7 | · | 2 | · | · | 2 | 3 |
| 미탐 | 6 | 4 | 2 | · | 1 | · | · | 1 | 2 |
| 허위 경보·허위경보 | 12 | 4 | 4 | · | · | · | · | · | 1 |
| 긍정오류 | 1 | 1 | · | · | · | · | 1 | · | 0 |
| (한국어 줄 속 영어) false (positive·negative·alarm) | 13 | 7 | 5 | · | 1 | · | · | 1 | 한국어 뒤 괄호 9 |

찾았으나 0건: 거짓 양성, 거짓 음성, 오경보

예문:
- 「정확성(Precision): 낮은 오탐율을 의미한다.」 — `ksci_kiise_mag_high_performance_static_analysis_2016` (학술)
- 「정상 활동을 공격으로 잘못 잡는 오탐(False Positive)은 업무를 멈추고, 공격을 놓치는 미탐(False Negative)은 피해를 키웁니다.」 — `nia_ai_terms_2026_agentic_engineering_security` (기관)

영어 병기: 권장 꼴이 나온 파일 11개 중 3개가 괄호 영어를 붙였다(일부만 붙인다).

### 5.12 regression test

- **권장: 회귀 테스트(regression test)** — 판정 적음

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 회귀 테스트 | 4 | 4 | · | · | · | 2 | 1 | 1 | 1 |
| 회귀 테스팅 | 1 | 1 | 1 | · | · | · | · | · | 0 |
| (한국어 줄 속 영어) regression test… | 4 | 2 | 1 | · | · | · | 1 | · | 한국어 뒤 괄호 1 |

찾았으나 0건: 회귀 시험

예문:
- 「근 시일 내 AWS는 버그 탐지부터 회귀 테스트, 증명까지 아우르는 자동 추론 기법을 프로젝트 C2에 더한다는 계획이다.」 — `news_ddaily_aws_c2_lean_model_checking` (보도)
- 「TDD, 자동화된 회귀 테스트, 에이전트 결과물에 대한 평가 체계, 그리고 다른 AI 에이전트를 활용한 교차 리뷰로 검증 비용을 낮춰야 한다.」 — `news_zdnet_agentic_coding_2026` (보도)

영어 병기: 권장 꼴이 나온 파일 5개 중 1개가 괄호 영어를 붙였다(일부만 붙인다).

### 5.13 test case

- **권장: 테스트 케이스(test case)** — 판정 있음

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 테스트 케이스·테스트케이스 | 98 | 16 | 11 | · | 2 | · | 2 | 1 | 1 |
| (한국어 줄 속 영어) test case | 1 | 1 | · | · | · | · | 1 | · | 한국어 뒤 괄호 1 |

찾았으나 0건: 시험 사례, 테스트 사례

예문:
- 「이로 인하여 동적 다이어그램 중, 순서, 상태, 액티비티 다이어그램을 이용하여 테스트 케이스를 추출하고 테스트 하는 방법이 많이 쓰이고 있다.」 — `kci_mutation_test_dynamic_diagrams` (학술)
- 「그리고, 검증 시에 구현된 모델을 이용하여 시뮬레이션 및 테스팅에 유용하게 사용될 수 있는 테스트 케이스를 자동적으로 생성할 수 있는 새로운 방법을 제안한다.」 — `kci_smv_race_protocol_verification` (학술)

영어 병기: 권장 꼴이 나온 파일 16개 중 1개가 괄호 영어를 붙였다(일부만 붙인다).

### 5.14 vulnerability

- **권장: 취약점(vulnerability)** — 판정 있음
- KISA 가이드는 이름부터 「보안약점」(「소프트웨어 보안약점 진단가이드」)을 쓰고, 학술 2편도 같은 말을 쓴다(LLM 스트립 바이너리 논문 「메모리 보안 약점」, 신승철 2018 「보안약점이 발견되지 않았고」). 말뭉치에서 「보안약점」 옆에 영어 weakness 를 적은 곳은 없다(weakness 는 CWE 이름 안에만 있다).

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 취약점 | 561 | 38 | 19 | 2 | 6 | 4 | 3 | 4 | 3 |
| 취약성 | 29 | 11 | 7 | 1 | 2 | 1 | · | · | 0 |
| 보안 약점·보안약점 | 51 | 4 | 2 | · | 2 | · | · | · | 0 |
| (한국어 줄 속 영어) vulnerabilit… | 11 | 5 | 3 | 1 | · | · | · | 1 | 한국어 뒤 괄호 3 |

예문:
- 「DeFi 생태계 확산은 스마트 컨트랙트 접근 제어 취약점을 통한 대규모 금전 손실을 가속하고 있다.」 — `kci_defi_static_analysis` (학술)
- 「본 논문에서는 안드로이드 커널 모듈의 취약점을 탐지하기 위한 자동 유닛 테스트 생성 기법을 제안한다.」 — `ksci_android_kernel_unit_test_generation` (학술)

영어 병기: 권장 꼴이 나온 파일 38개 중 3개가 괄호 영어를 붙였다(일부만 붙인다).

### 5.15 bug

- **권장: 버그(bug) / 결함(defect) / 오류(error)** — 판정 있음

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 버그 | 158 | 27 | 13 | · | 4 | 3 | 4 | 3 | 1 |
| 오류 | 345 | 56 | 29 | 7 | 7 | 4 | 5 | 4 | 0 |
| 결함 | 119 | 27 | 16 | · | 4 | 5 | 1 | 1 | 0 |
| 결점 | 27 | 6 | 6 | · | · | · | · | · | 0 |
| (한국어 줄 속 영어) bug | 7 | 5 | 5 | · | · | · | · | · | 한국어 뒤 괄호 4 |

예문:
- 「마지막으로 메모리 보안 약점 유형별로 특화된 프롬프트를 생성하여 파인튜닝 없이 few-shot 추론 능력으로 취약한 버그 클래스 및 패턴을 분류한다.」 — `kci_llm_stripped_binary_vuln` (학술)
- 「본 논문은 심층 신경망에 기반한 버그 담당자 추천 시스템의 품질 좋은 테스트 데이터를 자동적으로 생성하는 방법을 제안하고 돌연변이 소프트웨어 테스팅을 활용하여 자동 생성된 데이터의 품질을 평가 및 분석한다.」 — `kci_mutation_testing_dnn_test_data` (학술)

영어 병기: 권장 꼴이 나온 파일 27개 중 1개가 괄호 영어를 붙였다(일부만 붙인다).

### 5.16 memory model

- **권장: 메모리 모델(memory model)** — 판정 있음

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 메모리 모델 | 39 | 3 | 3 | · | · | · | · | · | 0 |
| (한국어 줄 속 영어) memory model | 0 | 0 | · | · | · | · | · | · | 한국어 뒤 괄호 0 |

예문:
- 「정수-포인터 변환을 포함한 프로그램을 정형 검증하기 위해서는 정수-포인터 변환을 지원하는 수학적으로 정의된 메모리 모델과 검증에 사용할 증명 방법이 필요하다.」 — `kci_intptr_memory_model_compcert` (학술)
- 「멀티 스레드자바 소프트웨어는 스레드들 간에 메모리를 통한 상호작용을 자바 메모리 모델을 통해서 명세 한다.」 — `ksci_smt_java_memory_model` (학술)

영어 병기: 권장 꼴이 나온 파일 3개 중 0개가 괄호 영어를 붙였다(붙인 곳이 없다).

### 5.17 intermediate representation

- **권장: 중간 언어(intermediate language) / 중간 표현** — 판정 있음

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 중간 표현·중간표현 | 6 | 3 | 2 | · | · | · | · | 1 | 1 |
| 중간 언어 | 11 | 7 | 7 | · | · | · | · | · | 3 |
| (한국어 줄 속 영어) intermediate (representation·language) | 4 | 4 | 3 | · | · | · | · | 1 | 한국어 뒤 괄호 2 |

예문:
- 「이 검산기의 검증을 위해 LLVM 중간언어의 실행의미를 Coq에 정의한 VellVM [8]을 사용했다.」 — `ksci_kiise_mag_compiler_translation_validation_2016` (학술)

영어 병기: 권장 꼴이 나온 파일 7개 중 3개가 괄호 영어를 붙였다(일부만 붙인다).

### 5.18 test harness

- **권장: 하네스(harness)** — 판정 학술 밖(학술 1편은 「하니스」)
- 학술 글은 퍼징 하니스 논문(경희대 2026) 한 편뿐이고 「하니스」로 적는다(166회). 「하네스」는 NIA 용어 해설·보도 2편·카카오페이 블로그.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 하니스 | 166 | 1 | 1 | · | · | · | · | · | 0 |
| 테스트 하네스 | 2 | 1 | · | · | 1 | · | · | · | 1 |
| 하네스 | 53 | 4 | · | · | 1 | 2 | · | 1 | 1 |
| (한국어 줄 속 영어) harness… | 5 | 4 | · | · | 1 | 2 | · | 1 | 한국어 뒤 괄호 3 |

예문:
- 「하네스(Harness)는 원래 소프트웨어 시험에서 시험 대상 코드를 실행하고 결과를 확인하는 장치를 가리키던 말입니다.」 — `nia_ai_terms_2026_agentic_engineering_security` (기관)
- 「나이브한 코딩의 가드레일로 '하네스 엔지니어링(Harness Engineering)'과 '루프 엔지니어링(Loop Engineering)'을 제안한다.」 — `news_etnews_vibe_coding_column` (보도)

영어 병기: 권장 꼴이 나온 파일 4개 중 1개가 괄호 영어를 붙였다(일부만 붙인다).

### 5.19 coverage

- **권장: 커버리지(coverage)** — 판정 있음

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 커버리지 | 80 | 11 | 6 | · | 2 | · | 1 | 2 | 0 |
| 적용 범위 | 4 | 3 | · | · | 2 | 1 | · | · | 0 |
| (한국어 줄 속 영어) coverage | 4 | 4 | 3 | · | · | · | · | 1 | 한국어 뒤 괄호 0 |

찾았으나 0건: 포괄 범위

예문:
- 「제안 기술은 AFL, ANGR, Driller 도구와 비교 검증 하였으며 코드 커버리지는 / 약 6% 향상, 크래시 개수는 약 2.4배 증가, 크래시 발생율 약 11% 향상 효과를 볼 수 있었다.」 — `ksci_hybrid_fuzzing_binary` (학술)
- 「점진적인 퍼징 영향력은 효과적으로 탐색 시험의 접근을 자동화하는 휴리스틱(예를 들면 그레이박스 활용에서의 코드 커버리지 또는 블랙박스 활용에서의 모델화된 공격자 행동에서 피드백된다.」 — `wiki_fuzzing` (위키)

영어 병기: 권장 꼴이 나온 파일 11개 중 0개가 괄호 영어를 붙였다(붙인 곳이 없다).

### 5.20 prompt

- **권장: 프롬프트(prompt)** — 판정 있음

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 프롬프트 | 138 | 17 | 6 | 1 | 3 | 1 | 2 | 4 | 1 |
| (한국어 줄 속 영어) prompt | 8 | 3 | 1 | · | 1 | · | · | 1 | 한국어 뒤 괄호 4 |

예문:
- 「또한, 생성 프롬프트 내 나눗셈 연산에 오류가 발생하는지를 고려한다.」 — `kci_llm_primality_testing_eval` (학술)
- 「마지막으로 메모리 보안 약점 유형별로 특화된 프롬프트를 생성하여 파인튜닝 없이 few-shot 추론 능력으로 취약한 버그 클래스 및 패턴을 분류한다.」 — `kci_llm_stripped_binary_vuln` (학술)

영어 병기: 권장 꼴이 나온 파일 17개 중 1개가 괄호 영어를 붙였다(일부만 붙인다).

### 5.21 agent

- **권장: 에이전트(agent)** — 판정 적음

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 에이전트 | 217 | 14 | 2 | 1 | 3 | 4 | · | 4 | 2 |
| (한국어 줄 속 영어) agent | 71 | 6 | 1 | · | 1 | 1 | · | 3 | 한국어 뒤 괄호 2 |

예문:
- 「구글 딥마인드는 최근 Gemini Deep Think를 기반으로 한 수학 에이전트 Aletheia6를 이용한 연구 결과들을 발표했습니다.」 — `kias_horizon_formalization_ai_1` (학술)
- 「AI 에이전트 보안은 에이전트가 쓰는 지시, 도구, 계정, 데이터와 실행환경을 보호하고 허용되지 않은 행동을 막는 활동입니다.」 — `nia_ai_terms_2026_agentic_engineering_security` (기관)

영어 병기: 권장 꼴이 나온 파일 14개 중 2개가 괄호 영어를 붙였다(일부만 붙인다).

### 5.22 reasoning

- **권장: 추론(reasoning)** — 판정 있음
- 학술 17편 가운데 LLM 의 추론 뜻은 7편(「추론 능력」「단계적 추론」「추론-행동 반복」, KIAS HORIZON 「자동 추론 모델automated reasoning model」)이고, 나머지 10편은 논리·타입의 추론(「추론 규칙」「타입추론」「베이지안 추론」)이다. 두 뜻을 같은 말로 쓰므로 LLM 뜻임을 앞뒤 말로 드러낸다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 추론 | 83 | 28 | 17 | 1 | 2 | 3 | 3 | 2 | 1 |
| (한국어 줄 속 영어) reasoning / inference | 16 | 8 | 8 | · | · | · | · | · | 한국어 뒤 괄호 3 |

예문:
- 「이 결과는 단순한 질문에 기반한 언어 모델의 추론 능력 평가는 오해의 소지가 있으며, 심층 평가가 필요함을 시사한다.」 — `kci_llm_primality_testing_eval` (학술)
- 「기존의 환각 완화 연구는 모델이 내재적 지식에만 의존하거나 제한적 검증 절차에만 의존하여, 정보 부족 문제와 추론이 충분히 활용되지 않는 한계를 드러냈다.」 — `kci_llm_hallucination_self_verification` (학술)

영어 병기: 권장 꼴이 나온 파일 28개 중 1개가 괄호 영어를 붙였다(일부만 붙인다).

### 5.23 open source

- **권장: 오픈소스(open source)** — 판정 있음

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 오픈소스·오픈 소스 | 76 | 25 | 12 | · | 5 | 4 | 2 | 2 | 0 |
| (한국어 줄 속 영어) open source | 1 | 1 | · | · | 1 | · | · | · | 한국어 뒤 괄호 0 |

찾았으나 0건: 공개 소프트웨어

예문:
- 「Lean은 Microsoft Research에서 처음 개발되어 현재는 오픈소스로 운영되는 형식 검증 언어로, 수학자 친화적인 설계 덕분에 최근 수학 커뮤니티에서 빠르게 채택되고 있습니다.」 — `kias_horizon_formalization_ai_2` (학술)
- 「또한, 본 연구에서는 Regression fuzzing 기술 연구의 임상적 기반이 될 수 있는 Regression Bug Benchmark인 BugOSS를 구축하고 이를 오픈소스 프로젝트 형태로 공개하였음.」 — `scion_fuzzing_continuous_testing` (학술)

영어 병기: 권장 꼴이 나온 파일 25개 중 0개가 괄호 영어를 붙였다(붙인 곳이 없다).

### 5.24 certificate (proof cert)

- **권장: 증명 인증서(proof certificate) — 보도 1** — 판정 학술 밖(보도 1)
- 오픈AI 아스트라 보도의 「'린 4'(Lean 4) 기반 증명 인증서」 1건(같은 보도에 「린 인증서」도 있음). 나머지 「인증서」는 디지털 인증서 뜻이고, 「검증 인증서」 1건(KISA 가이드)은 「유효성 검증」 뒤에 「인증서에 대한」이 이어진 자리라 이 뜻이 아니다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 인증서(「인증 서비스·서버」 뺌) | 9 | 5 | 2 | · | 1 | 1 | · | 1 | 0 |
| 증명 인증서 | 1 | 1 | · | · | · | 1 | · | · | 0 |
| 검증 인증서 | 1 | 1 | · | · | 1 | · | · | · | 0 |
| (한국어 줄 속 영어) certificate | 2 | 1 | 1 | · | · | · | · | · | 한국어 뒤 괄호 0 |

찾았으나 0건: 증명서

예문:
- 「2일(이하 현지시간) 실리콘앵글 등 외신에 따르면, 오픈AI는 249쪽 분량의 원고와 모델이 생성한 추론 과정, '린 4'(Lean 4) 기반 증명 인증서를 깃허브에 아파치 2.0 라이선스로 공개했다.」 — `news_digitaltoday_lean_certificate_astra` (보도)

영어 병기: 권장 꼴이 나온 파일 1개 중 0개가 괄호 영어를 붙였다(붙인 곳이 없다).

### 5.25 simulation (compiler proof)

- **권장: 시뮬레이션(simulation) — 증명 뜻은 학술 1편** — 판정 적음
- 컴파일러 증명 뜻은 KCI CompCert 논문(김용현·허충길 2024)의 「시뮬레이션 기반 증명 방법론」「시뮬레이션을 통해서 CompCert의 최적화 검증 증명 중 두 개를 업데이트했다」뿐이다. 「시뮬레이션」이 나온 나머지 학술 7편은 증명과 관계없는 뜻이다(ATM 시뮬레이션 프로그램, SGX 시뮬레이션 모드, 자바 메모리 모델 시뮬레이션, 「테스트 혹은 시뮬레이션만으로는」, 비행 제어 시뮬레이션 등).

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 시뮬레이션 기반 증명 | 1 | 1 | 1 | · | · | · | · | · | 0 |
| 시뮬레이션 | 12 | 9 | 8 | · | · | · | · | 1 | 0 |
| (한국어 줄 속 영어) simulation | 1 | 1 | 1 | · | · | · | · | · | 한국어 뒤 괄호 0 |

예문:
- 「또한 우리가 정의한 모델을 프로그램 검증에 사용할 수 있도록 시뮬레이션 기반 증명 방법론을 새로 정의하고 적합성(Adequacy)을 증명했다.」 — `kci_intptr_memory_model_compcert` (학술)

영어 병기: 권장 꼴이 나온 파일 1개 중 0개가 괄호 영어를 붙였다(붙인 곳이 없다).

### 5.26 crash

- **권장: 크래시(crash)** — 판정 있음
- 퍼징·취약점 분석 논문 5편이 「크래시」를 쓴다(하이브리드 퍼징 논문은 「충돌(Crash)」도 씀). 「충돌」이 crash 뜻인 곳은 그 논문, TTA 퍼즈 시험 표제어, 위키백과 퍼징·패치 문서, 지디넷 보도다. 나머지 「충돌」은 비행체 충돌(collision)이나 라이선스·변경·아이디어 충돌(conflict) 뜻이다.

| 후보 | 출현 | 파일 | 학술 | 사전 | 기관 | 보도 | 위키 | 블로그 | 영어 병기 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 크래시 | 24 | 5 | 5 | · | · | · | · | · | 0 |
| 충돌 | 19 | 11 | 5 | 1 | 2 | 1 | 2 | · | 1 |
| 비정상 종료 | 2 | 1 | 1 | · | · | · | · | · | 0 |
| (한국어 줄 속 영어) crash… | 9 | 1 | 1 | · | · | · | · | · | 한국어 뒤 괄호 1 |

예문:
- 「제안 방법을 통해 아래아 한글, 곰 플레이어에서 크래시가 발생할 수 있는 입력값과 취약 코드 6개를 찾았다.」 — `ksci_smt_taint_vuln_analysis` (학술)

영어 병기: 권장 꼴이 나온 파일 5개 중 0개가 괄호 영어를 붙였다(붙인 곳이 없다).

## 6. 학술 한국어 쓰임이 없거나 갈린 개념 (영어를 그대로 두거나 괄호에 남김)

판정이 「없음」(어디에도 없음), 「학술 밖」(학술 0, 사전·기관·보도·위키·블로그에만 있음), 「갈림」(학술 글끼리 꼴이 다름)인 개념이다. 판정이 「적음」(학술 1~2개 파일)인 개념은 0절 표에서 본다.

| 개념 | 판정 | 권장 표기 |
|---|---|---|
| loop invariant | 갈림(학술 넷이 모두 다른 꼴) | 루프 불변식(loop invariant) |
| operational semantics | 갈림(합의 없음) | operational semantics(영어 유지). 한국어를 쓰면 실행 의미구조(operational semantics) |
| axiomatic semantics | 학술 밖 | axiomatic semantics(영어 유지). TTA 꼴은 공리적 의미론 |
| embedding (logic in prover) | 없음 | 없음 — 「논리를 Lean 안에 넣는다」 뜻의 한국어 쓰임 없음(가까운 쓰임은 깊은·얕은 임베딩) |
| partial correctness | 학술 밖 | 부분 정확성(partial correctness) — 학술 근거 없음, 영어를 괄호에 남김 |
| total correctness | 학술 밖 | 총 정확성(total correctness) — 학술 근거 없음, 영어를 괄호에 남김 |
| trusted computing base | 학술 밖(사전 1) | 신뢰 컴퓨팅 기반(trusted computing base, TCB) |
| relative completeness | 없음 | 없음 — 영어 relative completeness 유지 |
| differential testing | 없음 | 없음 — 영어 differential testing 유지 |
| tactic | 학술 밖(위키 1) | tactic(영어 유지). 위키 꼴은 전술(tactic) |
| proof script | 없음 | 없음 — 영어 proof script 유지 |
| interactive theorem proving | 없음 | 없음 — 영어 interactive theorem proving 유지 |
| conformance test | 학술 밖 | 적합성 시험(conformance testing) — 학술 근거 없음 |
| proof obligation | 없음 | 없음 — 영어 proof obligation 유지 |
| correctness proof | 학술 밖 | 정확성 증명(correctness proof) — 학술 근거 약함 |
| rely-guarantee | 없음 | 없음 — 영어 rely-guarantee 유지 |
| sequential consistency | 없음 | 없음 — 영어 sequential consistency 유지 |
| path traversal vulnerability | 학술 밖(기관·보도·블로그) | 경로 탐색(path traversal) 취약점 — 학술 근거 없음(보안 공지·보도·블로그 꼴) |
| path normalization | 없음 | 없음 — 영어 path normalization 유지 |
| coding agent | 학술 밖 | 코딩 에이전트(coding agent) |
| agentic | 학술 밖 | 에이전틱(agentic) — 보도·기관만 |
| vibe coding | 학술 밖 | 바이브 코딩(vibe coding) |
| refinement proof | 없음 | 없음 — 영어 refinement 유지 |
| dependent type | 학술 밖(위키 1) | 의존 타입(dependent type) — 위키 1 |
| assertion | 갈림(학술 1편씩) | assertion(영어 유지). 한국어를 쓰면 단언(assertion) |
| test harness | 학술 밖(학술 1편은 「하니스」) | 하네스(harness) |
| certificate (proof cert) | 학술 밖(보도 1) | 증명 인증서(proof certificate) — 보도 1 |

## 7. 이 분야 한국어 글의 문체 (파일 수로 셈)

### 7.1 문장 끝

파일마다 가장 많이 쓴 문장 끝을 골라 장르별로 셌다(한 파일 = 한 표).

| 장르 | ~다 | ~(습)니다 | ~요 | ~함·음·됨·임(마침표 없음) | ~함·음·됨·임.(마침표 있음) | 셀 수 없음 | 파일 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 학술 | 66 | 4 | 2 | 8 | 0 | 0 | 80 |
| 용어사전 | 20 | 0 | 0 | 1 | 0 | 6 | 27 |
| 기관 | 3 | 2 | 0 | 2 | 0 | 3 | 10 |
| 보도 | 9 | 0 | 0 | 0 | 0 | 0 | 9 |
| 위키 | 12 | 0 | 0 | 0 | 0 | 0 | 12 |
| 블로그 | 2 | 5 | 1 | 0 | 0 | 0 | 8 |
| 합계 | 112 | 11 | 3 | 11 | 0 | 9 | 146 |

- 논문 초록·본문, 강의 노트, 보도, 사전 풀이, 위키백과는 거의 다 「~다」로 끝난다.
- 「~(습)니다」가 가장 많은 파일 11개: 기술 블로그 5, KIAS HORIZON 2, NIA 용어 해설 2, 발표 슬라이드 2.
- 「~요」가 가장 많은 파일 3개: 기술 블로그 1, 발표 슬라이드 1, 강의 노트·자료 1.
- 마침표 없는 「~함·음」이 가장 많은 파일 11개: 발표 슬라이드 7, SPRi 보고서·브리프 2, ScienceON 보고서 요약 1, TTA 표제어 1.
- 셀 수 없는 9개(TTA 표제어 6, KISA 가이드·공지 2, SPRi 보고서·브리프 1)는 「~권고」「~계획」「~와 대조.」처럼 명사로 끝나는 줄이 대부분이라 다섯 꼴 어디에도 들지 않았다.

### 7.2 논문·글을 소개하는 말

| 말 | 출현 | 파일 | 학술 | 용어사전 | 기관 | 보도 | 위키 | 블로그 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 본 논문은 | 12 | 11 | 11 | · | · | · | · | · |
| 본 논문에서는 | 52 | 26 | 26 | · | · | · | · | · |
| 본 논문에서(는 없이) | 18 | 9 | 9 | · | · | · | · | · |
| 이 논문은 | 28 | 8 | 7 | · | · | · | 1 | · |
| 이 논문에서는 | 16 | 4 | 4 | · | · | · | · | · |
| 본 연구는 | 30 | 12 | 12 | · | · | · | · | · |
| 본 연구에서는 | 54 | 18 | 17 | · | 1 | · | · | · |
| 본 연구에서(는 없이) | 23 | 9 | 8 | · | 1 | · | · | · |
| 이 연구는 | 3 | 3 | 3 | · | · | · | · | · |
| 본고는·본고에서(는) | 13 | 4 | 2 | · | 2 | · | · | · |
| 이 글에서는·이 글은 | 7 | 6 | 3 | · | · | · | · | 3 |
| 우리는 | 38 | 12 | 12 | · | · | · | · | · |

- 학술 초록은 「본 논문에서는 … 제안한다」「본 연구에서는」이 가장 흔하다. 「본고」는 ETRI 동향·CC 평가 논문·SPRi 보고서 같은 해설·동향 글에서 쓴다. 「우리는」은 KCI CompCert 논문(김용현·허충길)처럼 제안 내용을 말하는 논문에도 나온다.

### 7.3 영어를 적는 방식

| 방식 | 출현 | 파일 | 학술 | 용어사전 | 기관 | 보도 | 위키 | 블로그 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 한글(English) | 856 | 98 | 52 | 8 | 10 | 9 | 12 | 7 |
| 한글(영어: English) — 위키 꼴 | 12 | 6 | · | · | · | · | 6 | · |
| English(한글) | 69 | 30 | 19 | · | 2 | 1 | 2 | 6 |
| 한글English 괄호 없이 붙임 | 105 | 5 | 5 | · | · | · | · | · |
| 한글(약어) | 136 | 42 | 15 | 2 | 6 | 9 | 5 | 5 |
| 한글(English, 약어) | 11 | 6 | 3 | 1 | · | · | 1 | 1 |

- 가장 흔한 꼴은 「한글(English)」이고, 처음 나올 때 한 번 붙이는 것이 보통이다(각 항목의 「영어 병기」 줄).
- 「안전sound」「실행 의미구조operational semantics」처럼 괄호 없이 붙이는 꼴은 서울대 이광근 슬라이드와 KIAS HORIZON 에만 있다. 이광근의 2024 발표 「PL분야의 글로벌 실력과 쉬운전문용어」는 「괄호안에 항상 원문과 기존용어를 포함」하라고 적는다.
- Lean·Coq·CompCert·CVE 같은 도구·약어 이름은 학술 글이 영어 그대로 쓴다. 「린」(Lean)은 보도 3편·SPRi·위키백과에만 있다. SMT solver 도 학술 글 대부분이 영어 그대로 쓰고, 한국어로 옮긴 두 논문은 꼴이 서로 다르다(3.10).

## 부록. 파일 목록 (장르별, 파일 이름 | 2행 제목)

[PDF] 는 PDF 에서 글을 얻은 파일, [PDF·OCR] 는 그 가운데 스캔본을 OCR 로 읽은 파일이다(1.4).

### 학술 (80)

- `kci_coq_lem_proof_structure` — Coq에서 배중률을 사용한 정리의 증명 구조에 대한 탐구, 박지희·류석영(KAIST 전산학부), 정보과학회 컴퓨팅의 실제 논문지 30(4), 2024
- `kci_defi_static_analysis` — DeFi 스마트 컨트랙트 접근 제어 취약점 탐지를 위한 지능형 정적 분석 프레임워크의 설계 및 평가, 조효빈·김남령·이일구, 정보보호학회논문지 35(6), 2025
- `kci_dnn_layered_abstraction` — 심층 신경망의 효과적인 정형 검증을 위한 계층별 요약 기법, 연주은·채승현·배경민(포항공과대학교), 정보과학회논문지 49(11), 2022
- `kci_fbd_plc_formal_verification` — 함수 블록 다이어그램으로 구현된 PLC 프로그램에 대한 정형 검증 기법, 지은경(한국과학기술원)·전승재(삼성전자)·차성덕(고려대학교), 정보과학회 컴퓨팅의 실제 논문지 15(3), 2009
- `kci_feature_model_z_spec` — 휘처 모델의 Z 정형 명세와 검사 기법, 송치양 외, 한국컴퓨터정보학회논문지 18(1), 2013
- `kci_first_race_access_history` — 공유메모리 프로그램의 최초경합 탐지를 위한 접근역사 분석, 강문혜 외, 정보과학회논문지: 시스템 및 이론 31(1), 2004
- `kci_fmprojector_os_verification` — FMProjector: 표준 인터페이스를 준수하는 운영체제를 위한 정형 검증 프레임워크, 이동아·유준범(건국대학교), 정보과학회논문지 46(8), 2019
- `kci_hoare_logic_curry_howard` — 호어 논리와 커리-하워드 대응관계 사이의 연관성 분석, 이계식(한경대학교)·김화정(한남대학교), 한국지식정보기술학회 논문지 15(2), 2020 (KCI 원문 보기)
- `kci_intptr_memory_model_compcert` — C와 유사한 언어에서 정수-포인터 변환 지원을 위한 메모리 모델 설계: 이중 비결정성을 사용하여, 김용현·허충길(서울대학교), 정보과학회논문지 51(7), 2024
- `kci_java_unit_test_code_bugs` — Java 프로그램 단위 테스트 코드에서 발생하는 결함의 분류와 패턴 정의, 최한솔·홍신, 정보과학회논문지 46(4), 2019
- `kci_llm_hallucination_self_verification` — 자기 검증과 외부 지식 활용의 통합을 통한 대형 언어 모델에서의 환각 현상 완화, 박예린·조준수(부산대학교), 정보과학회논문지 53(1), 2026
- `kci_llm_primality_testing_eval` — 대규모 언어 모델의 소수 검증 능력 심층 평가: ChatGPT와 PaLM 2를 중심으로, 정현우·박건우 외, 정보과학회논문지 51(8), 2024
- `kci_llm_stripped_binary_vuln` — 스트립 바이너리에서 보안 취약점 탐지를 위한 LLM 기반 프레임워크, 최영호·조금환 외, 정보보호학회논문지 36(1), 2026
- `kci_mutation_test_dynamic_diagrams` — 뮤테이션 테스트를 이용한 동적 다이어그램에 근거한 테스트 케이스의 효율 비교, 이혁수(휴맥스)·최은만(동국대학교), 정보처리학회논문지D 16(4), 2009
- `kci_mutation_testing_dnn_test_data` — 돌연변이 소프트웨어 테스팅 기반의 심층 신경망 테스트 데이터 평가, 이민수·이찬근, 정보과학회 컴퓨팅의 실제 논문지 26(3), 2020
- `kci_openmp_data_race_tool` — OpenMP 디렉티브 프로그램을 위한 자료경합 검증도구, 김영주·전용기(경상대학교), 정보과학회논문지: 시스템 및 이론 34(9), 2007
- `kci_smart_contract_property_model_testing` — 속성 기반 및 모델 기반 테스트를 통한 테스트 단계별 스마트 컨트랙트 및 DApp 신뢰성 향상, 민경식·이정원·이병정, 정보과학회논문지 46(8), 2019
- `kci_smv_race_protocol_verification` — SMV를 이용한 RACE 프로토콜의 정형 검증 및 테스팅, 남원홍·최진영·한우종, 전자공학회논문지-CI 39(5), 2002
- `kias_horizon_formalization_ai_1` — 수학, 인공지능, 그리고 형식화 [1]: 수학을 위한 인공지능, 이시우(UC Berkeley 박사과정), 고등과학원 HORIZON, 2026 (시리즈 두 글의 문법 첨삭·교정에 Claude 사용 고지)
- `kias_horizon_formalization_ai_2` — 수학, 인공지능, 그리고 형식화 [2]: 증명의 형식화와 인공지능, 이시우(UC Berkeley 박사과정), 고등과학원 HORIZON, 2026 (글 끝에 '문법 첨삭·교정에 Claude 사용' 고지)
- `ksci_android_kernel_unit_test_generation` — 안드로이드 커널 모듈 취약점 탐지를 위한 자동화된 유닛 테스트 생성 기법, 김윤호·김문주(KAIST 전산학부), 정보과학회논문지 44(2), 2017 [초록]
- `ksci_arg_model_checking_block_encoding` — 추상 도달가능성 그래프 기반 소프트웨어 모델체킹에서의 탐색전략 고려방법, 이낙원·백종문(KAIST), 정보과학회논문지 44(10), 2017
- `ksci_bytecode_vc_birs` [PDF] — 자바 바이트코드 검증을 위해 기본경로를 통한 BIRS 코드로부터 검증조건 생성, 김제민·김선태·박준석·유원희, 한국컴퓨터정보학회논문지 17(8), 2012
- `ksci_cc_high_assurance_evaluation` [PDF] — 공통평가기준 v3.1 기반 고등급 평가방법론, 노병규·유희준, 한국인터넷정보학회지 9(3), 2008
- `ksci_codegen_llm_feedback` [PDF] — 자동화된 피드백을 통한 코드 생성 LLM 성능 향상 전략, 유미선·백윤흥(서울대학교), ACK 2024 학술발표대회 논문집 31(2), 2024
- `ksci_confidential_computing_tee_frameworks` [PDF] — 신뢰 실행 환경 어플리케이션 개발을 위한 상용 컨피덴셜 컴퓨팅 프레임워크 동향 및 비교 분석, 김성민(성신여자대학교), 정보보호학회논문지 31(4), 2021
- `ksci_coq_metatheory_binders` — 프로그래밍 언어 메타이론의 정형화 및 변수 묶기, 이계식(산업기술총합연구소 정보보안연구센터), 정보과학회논문지: 소프트웨어 및 응용 35(12), 2008 [초록]
- `ksci_directed_differential_fuzzing_cpu` [PDF] — CPU 버그 탐지를 위한 Directed Differential Fuzzing 방법 연구, 곽영준·문현곤(울산과학기술원), ACK 2024 학술발표대회 논문집 31(2), 2024
- `ksci_drone_scheduler_zeves_verification` [PDF] — 고신뢰 드론 시스템을 위한 스케줄링 측면에서의 서비스 거부 공격 완화 방안 연구, 곽지원·강수영·김승주(고려대학교), 정보보호학회논문지 29(4), 2019
- `ksci_file_fuzzing_sw_vuln` [PDF] — 파일 퍼징을 이용한 SW 취약점 분석, 김상수·강동수(국방대학교), 한국컴퓨터정보학회 하계학술대회 논문집 25(2), 2017
- `ksci_genai_sdlc` [PDF] — 소프트웨어 수명 주기의 각 단계에 생성형 AI를 접목한 소프트웨어 개발 방안, 진예진·김기두·유동영·김영철(홍익대학교·TTA), 한국정보처리학회 학술대회논문집, 2025
- `ksci_hybrid_fuzzing_binary` [PDF] — 바이너리 취약점의 자동 탐색을 위한 동적분석 정보 기반 하이브리드 퍼징 연구, 김태은·전지수·정용훈·전문석(숭실대학교·한국인터넷진흥원), 한국산학기술학회논문지 20(6), 2019
- `ksci_java_bytecode_sparc_interpreter` — 재목적 코드 생성 기법을 이용한 자바 Bytecode에서 SPARC 코드로의 번역, 오세만·정찬성(동국대학교), 한국정보과학회논문지: 컴퓨팅의 실제 및 레터 6(3), 2000
- `ksci_kiise_mag_cloud_untrusted_server_2010` [PDF·OCR] — 클라우드 컴퓨팅에서 신뢰하지 않는 서버 데이터의 안전한 접근, 김진형·김윤정·박춘식(서울여자대학교), 정보과학회지 28(12) 특집원고, 2010 [스캔본이라 Windows OCR 로 읽은 뒤 쪽 그림과 대조해 고침. 일부만 옮김: 제목, 1절, 2.1절, 2.5절, 4절 첫머리와 표 2]
- `ksci_kiise_mag_compiler_translation_validation_2016` [PDF·OCR] — 실용적인 컴파일러 무결점 검증 기술, 허충길(서울대학교), 정보과학회지 34(3) 특집원고, 2016 [스캔본이라 Windows OCR 로 읽은 뒤 쪽 그림과 대조해 고침. 그림 속 글자·참고문헌·약력은 뺌]
- `ksci_kiise_mag_embedded_dsl_shallow_deep_embedding_2018` [PDF·OCR] — Embedded DSL을 이용한 해킹불가 프로그램 생성 기술, 신승철(코드마인드), 정보과학회지 36(3) 특집원고, 2018 [스캔본이라 Windows OCR 로 읽은 뒤 쪽 그림과 대조해 고침. 코드·화면 그림, 그림 7 타입 규칙, 참고문헌·약력은 뺌]
- `ksci_kiise_mag_high_performance_static_analysis_2016` [PDF·OCR] — 고성능 정적 프로그램 분석 기법, 오학주(고려대학교), 정보과학회지 34(3) 특집원고, 2016 [스캔본이라 Windows OCR 로 읽은 뒤 쪽 그림과 대조해 고침. 그림 속 글자·각주 주소·참고문헌·약력은 뺌]
- `ksci_kiise_spec_based_slicing_wp_2002` [PDF·OCR] — 명세 기반 프로그램 슬라이싱 기법과 응용, 정인상(한성대학교)·윤광식(매크로임팩트)·이완권(전주대학교)·권용래(한국과학기술원), 정보과학회논문지: 소프트웨어 및 응용 29(8), 2002 [스캔본이라 Windows OCR 로 읽은 뒤 쪽 그림과 대조해 고침. 일부만 옮김: 제목, 요약, 1절 끝 두 문단, 2절 앞부분, 3.2절의 규칙 설명 두 문단, 3.3절 첫 문단, 7절의 한 문단. 수식·그림·참고문헌은 뺌]
- `ksci_ld_semantics_coq` — 증명보조기 Coq을 이용한 래더 다이어그램 의미구조의 정형화, 신승철(한국기술교육대학교), 정보과학회논문지: 소프트웨어 및 응용 37(1), 2010 [초록]
- `ksci_llm_sqli_fuzzing` [PDF] — LLM을 활용한 SQL Injection 퍼징 연구, 김승현·이상진(고려대학교), 정보보호학회논문지 35(2), 2025
- `ksci_llm_vs_human_code_quality` [PDF] — 대형 언어 모델들(LLM)과 인간 코드의 품질 비교 분석, 박성호 외(홍익대학교), 한국정보처리학회 학술대회논문집, 2026
- `ksci_lts_bounded_model_checker` — 병행성 분석을 위한 액션 기반의 LTS 바운드 모델 체커, 박사천·권기현(경기대학교), 정보과학회논문지: 소프트웨어 및 응용 35(9), 2008 [초록]
- `ksci_mcp_fuzzing_harness_llm` [PDF] — AI 기반 퍼징 하니스 자동 생성을 위한 MCP 활용 기법, 김민서·윤상범·정진우·김사연·장대희(경희대학교·LIG넥스원), 정보보호학회논문지 36(4), 2026
- `ksci_monad_assembly_interpreter` — 모나드를 이용한 어셈블리 언어 인터프리터 개발, 변석우(경성대학교), 한국정보과학회논문지: 소프트웨어 및 응용 37(5), 2010
- `ksci_rust_c_safe_interaction` [PDF] — Rust와 C/C++간 안전한 상호작용에 관한 연구의 맹점과 개선 모델 연구, 노태현·이호준(성균관대학교), 정보보호학회논문지 33(2), 2023
- `ksci_rust_crypto_lib_validation` [PDF] — RUST 기반 암호라이브러리 취약성 검증 방법론: 오픈소스 도구와 상용 도구 비교 분석, 양광직·이근우·한상윤·박진형(ETRI 부설연구소), 정보보호학회논문지 35(4), 2025
- `ksci_sat_sudoku_encoding` — SAT 처리기를 위한 수도쿠 퍼즐의 최적화된 인코딩, 권기현(경기대학교), 한국정보과학회논문지: 소프트웨어 및 응용 34(7), 2007
- `ksci_secure_codegen_rag` [PDF] — 검색증강생성 기반 거대 언어 모델의 시큐어 코드 생성 기법, 김명혁·이상진(고려대학교), 정보보호학회논문지 35(3), 2025
- `ksci_smt_java_memory_model` — SMT 해결기를 이용한 자바 메모리 모델 시뮬레이션, 이태훈·권기현(경기대학교), 한국정보과학회논문지: 컴퓨팅의 실제 및 레터 15(1), 2009
- `ksci_smt_taint_vuln_analysis` — 동적오염분석과 SMT 해석기를 이용한 소프트웨어 보안 취약점 분석 연구, 김성호·박용수(한양대학교), 정보과학회 컴퓨팅의 실제 논문지 21(3), 2015
- `ksci_vc_visualization_gml` [PDF] — GML파일을 이용한 검증조건의 시각화, 허혜림·김제민·박준석·유원희(인하대학교), 한국컴퓨터정보학회논문지 17(7), 2012
- `scion_cps_code_level_formal_verification` — CPS 소프트웨어의 코드 수준 자동 정형 검증(최종보고서), 배경민(포항공과대학교), 국가R&D연구보고서·한국연구재단, 2023
- `scion_fuzzing_continuous_testing` — 지속적 테스팅(Continuous Testing)을 위한 퍼징(Fuzzing)기반 테스트 케이스 생성 기술 개발(최종보고서), 홍신(한동대학교), 국가R&D연구보고서, 2023
- `scion_heisenbug_multithread_verification` — 멀티쓰레드 프로그램의 하이젠버그에 대한 정형 검증(최종보고서), 남원홍(건국대학교), 국가R&D연구보고서, 2017
- `scion_program_safety_formal_proof` — 프로그램의 안전성을 위한 정형 증명 기술(최종보고서), 정주희 외(경북대학교), 국가R&D연구보고서, 2003
- `univ_kaist_pl_meets_ml_talk` [PDF] — 프로그래밍 언어와 기계 학습의 만남(제2회 KAIST PL 워크샵 발표 자료), 허기홍(KAIST 전산학부 프로그래밍 시스템 연구실), 2022
- `univ_korea_cose212_program_analysis` [PDF] — COSE 212 프로그래밍 언어 Lecture 10a: Introduction to Program Analysis(강의 슬라이드), 오학주(고려대학교), 2022
- `univ_rosaec_concurrency_memory_model_talk_2014` [PDF] — 동시성 메모리 모델, 강지훈(서울대학교 컴퓨터공학부 소프트웨어 원리 연구실), 제11회 ROSAEC 센터 워크샵 발표 슬라이드, 2014
- `univ_rosaec_concurrent_program_verifier_talk_2013` [PDF] — 동시 실행 프로그램 정적 검증기 설계, 정승철(한양대학교 프로그램 분석검증 연구실), 제9회 ROSAEC 센터 워크샵 발표 슬라이드, 2013
- `univ_rosaec_framac_talk_2011` [PDF] — Frama-C 프로그램 검증 시스템 소개, 박종현(POSTECH 프로그래밍언어 연구실), ROSAEC 2011 동계 워크샵(통영) 발표 슬라이드, 2011
- `univ_rosaec_gmeta_formal_proof_talk_2012` [PDF] — GMeta의 평가와 보다 쉬운 정형증명에 대한 연구, 이계식(한경대학교), 제7회 ROSAEC 센터 워크샵 발표 슬라이드, 2012
- `univ_rosaec_js_semantics_mechanized_talk_2013` [PDF] — JavaScript 의미구조의 기계적 검증, 배성경(KAIST 프로그래밍언어 연구실 PLRG), 제9회 ROSAEC 센터 워크샵 발표 슬라이드, 2013
- `univ_rosaec_korea_formal_methods_lab_talk_2011` [PDF] — 정형기법 연구실 연구 진행 상황, 최진영(고려대학교 정형기법 연구실), 제6회 ROSAEC 센터 워크샵 발표 슬라이드, 2011
- `univ_rosaec_llvm_validated_checker_talk_2014` [PDF] — LLVM 컴파일러의 최적화 단계에 대한 검증된 검산기, 최준원·조성근·강지훈·허충길·이광근(서울대학교), 제10회 ROSAEC 센터 워크샵 발표 슬라이드, 2014
- `univ_rosaec_separation_logic_prover_talk_2014` [PDF] — 분리논리 자동증명기 구현, 박성우(POSTECH), 제11회 소프트웨어무결점연구센터 여름 워크샵 발표 슬라이드, 2014
- `univ_rosaec_sparrowberry_validator_talk_2014` [PDF] — 우리 분석기 Sparrow, 이제는 믿을 수 있어요!(분석 결과 검산기 SparrowBerry), 강지훈·조성근·최준원·허충길·이광근(서울대학교 프로그래밍 연구실), 제10회 ROSAEC 센터 워크샵(파주) 발표 슬라이드, 2014
- `univ_snu_pl_theory_slides_0_0_logic` [PDF] — SNU 프로그래밍언어 특강(4190.510) 슬라이드 0.0(귀납 정의·논리식·증명규칙), 이광근(서울대학교), 2025
- `univ_snu_pl_theory_slides_0_1_semantics` [PDF] — SNU 프로그래밍언어 특강(4190.510) 슬라이드 0.1+1.0(집합·CPO·의미구조), 이광근(서울대학교), 2025
- `univ_snu_pl_theory_slides_2_2_static_semantics_soundness` [PDF] — SNU 프로그래밍언어 특강(4190.510) 슬라이드 2.2(안전한 실행전의미, 타입규칙의 안전성 증명), 이광근(서울대학교), 2025
- `univ_snu_program_analysis_course` — 4541.664A Program Analysis: Theories and Practices 강의 페이지, 이광근(서울대학교 컴퓨터공학부 프로그래밍 연구실), 2026
- `univ_snu_program_analysis_note1_induction_soundness` [PDF] — SNU 4541.664A Program Analysis 강의노트 1(귀납 정의·증명, 기계의 안전성·완전성), 이광근(서울대학교), 2026
- `univ_snu_program_analysis_note3_operational` [PDF] — SNU 4541.664A Program Analysis 강의노트 3(과정을 드러내는 의미구조), 이광근(서울대학교), 2026
- `univ_snu_program_analysis_note8_1_interpreter_style` [PDF] — SNU 4541.664A Program Analysis 강의노트 8-1(요약해석 틀: 의미를 실행기 함수로), 이광근(서울대학교), 2026
- `univ_snu_program_analysis_tb5_type_based_soundness` [PDF] — SNU 4541.664A Program Analysis 강의노트 tb-5(타입 스타일의 프로그램 분석, 추론 규칙의 안전성 증명), 이광근(서울대학교), 2026
- `univ_snu_ropas_maso_bugfinding_2002` [PDF] — [PDF에 제목 없음] 마이크로소프트웨어 기고문(프로그램 오류를 자동으로 찾아내는 기술), 이광근(ROPAS 프로그래밍 연구실), 2002
- `univ_snu_ropas_pcc_android_talk` [PDF] — PCC 기반 안드로이드 앱 신뢰성 검증 시스템 개발 과제 완료 보고(발표 자료), 김진영·윤용호·이광근(서울대학교 컴퓨터공학부 프로그래밍연구실), 2011(12/15 삼성전자 발표)
- `univ_snu_rosaec_newsletter_2011` [PDF] — 소프트웨어무결점 연구센터(ROSAEC) 뉴스레터 No.2, 서울대학교 소프트웨어무결점 연구센터(한국연구재단 선도연구센터, 서울대·KAIST·포스텍 등 참여 연구자 글 모음), 2011
- `univ_snu_rosaec_newsletter_2012` [PDF] — 소프트웨어무결점 연구센터(ROSAEC) 뉴스레터 No.3, 서울대학교 소프트웨어무결점 연구센터(한국연구재단 선도연구센터, 참여 연구자 글 모음), 2012
- `univ_snu_sigpl_history_easyword_talk` [PDF] — PL분야의 글로벌 실력과 쉬운전문용어, 이광근(서울대학교 컴퓨터공학부), 한국 프로그래밍언어 역사워크샵(여수) 발표 슬라이드, 2024
- `univ_snu_sw_static_analysis_overview` [PDF] — SW 정적분석(강의 개요 슬라이드), 이광근(서울대학교 컴퓨터공학부), 2026

### 용어사전 (27)

- `dict_ropas_term_translation_examples` — 번역 용례(프로그래밍 언어 및 프로그래밍 시스템 분야 영어 전공 단어의 한글 번역 예), 서울대 프로그래밍 연구실(ROPAS), 연도 미표기(웹 아카이브 2025-06-25 사본, 원 주소 https://ropas.snu.ac.kr/lib/term/)
- `tta_term_conformance_testing` — 적합성 시험(conformance testing), TTA 정보통신용어사전(출처: 단체표준 TTAS.KO-09.0019/R1 적합성 시험 용어), 한국정보통신기술협회, 연도 미표기(2026-12-17 열람)
- `tta_term_cve` — 공통 보안 취약성 및 노출(CVE), TTA 정보통신용어사전, 한국정보통신기술협회, 연도 미표기(2026-12-17 열람)
- `tta_term_denotational_semantics` — 표시적 의미론(denotational semantics), TTA 정보통신용어사전, 한국정보통신기술협회, 연도 미표기(2026-12-17 열람)
- `tta_term_directory_traversal` — 디렉터리 접근 공격(Directory Traversal), TTA 정보통신용어사전, 한국정보통신기술협회, 연도 미표기(2026-12-17 열람)
- `tta_term_encoding` — 부호화(coding, encoding), TTA 정보통신용어사전, 한국정보통신기술협회, 연도 미표기(2026-12-17 열람)
- `tta_term_formal_methods` — 정형기법(Formal Methods), TTA 정보통신용어사전, 한국정보통신기술협회, 연도 미표기(2026-12-17 열람)
- `tta_term_formal_semantics` — 형식 의미론(formal semantics), TTA 정보통신용어사전, 한국정보통신기술협회, 연도 미표기(2026-12-16 열람)
- `tta_term_formal_specification` — 형식 명세서(formal specification), TTA 정보통신용어사전(출처: 단체표준 TTAS.KO-11.0019 소프트웨어 프로세스와 품질 - 용어), 한국정보통신기술협회, 연도 미표기(2026-12-17 열람)
- `tta_term_formal_verification` — 정형 검증(Formal Verification), TTA 정보통신용어사전(출처: 단체표준 TTAK.KO-11.0141/R1), 한국정보통신기술협회, 연도 미표기(2026-12-17 열람)
- `tta_term_fuzzing` — 퍼즈 시험(Fuzzing, 동의어 퍼징), TTA 정보통신용어사전, 한국정보통신기술협회, 연도 미표기(2026-12-16 열람)
- `tta_term_hallucination` — 허위 생성(hallucination, 동의어 환각), TTA 정보통신용어사전, 한국정보통신기술협회, 연도 미표기(2026-12-16 열람)
- `tta_term_interpreter` — 인터프리터(interpreter), TTA 정보통신용어사전, 한국정보통신기술협회, 연도 미표기(2026-12-17 열람)
- `tta_term_interpreter_haeseokgi` — 해석기(interpreter), TTA 정보통신용어사전(출처: 단체표준 TTAS.KO-11.0019 소프트웨어 프로세스와 품질 - 용어), 한국정보통신기술협회, 연도 미표기(2026-12-17 열람)
- `tta_term_model_checking` — 모델 검사(Model Checking), TTA 정보통신용어사전(출처: 단체표준 TTAK.KO-11.0117), 한국정보통신기술협회, 연도 미표기(2026-12-17 열람)
- `tta_term_operational_semantics` — 운용 의미론(operational semantics), TTA 정보통신용어사전, 한국정보통신기술협회, 연도 미표기(2026-12-17 열람)
- `tta_term_partial_correctness` — 부분적 정당성(partial correctness), TTA 정보통신용어사전(출처: 단체표준 TTAS.KO-11.0019 소프트웨어 프로세스와 품질 - 용어), 한국정보통신기술협회, 연도 미표기(2026-12-17 열람)
- `tta_term_program_verification` — 프로그램 검증(program verification), TTA 정보통신용어사전, 한국정보통신기술협회, 연도 미표기(2026-12-17 열람)
- `tta_term_proof_of_correctness` — 정확성 증명(proof of correctness), TTA 정보통신용어사전(출처: 단체표준 TTAS.KO-11.0019 소프트웨어 프로세스와 품질 - 용어), 한국정보통신기술협회, 연도 미표기(2026-12-17 열람)
- `tta_term_race_condition` — 경쟁 상태(race condition), TTA 정보통신용어사전, 한국정보통신기술협회, 연도 미표기(2026-12-17 열람)
- `tta_term_static_analysis` — 정적 분석(static analysis), TTA 정보통신용어사전, 한국정보통신기술협회, 연도 미표기(2026-12-17 열람)
- `tta_term_symbolic_execution` — 기호 실행(symbolic execution), TTA 정보통신용어사전, 한국정보통신기술협회, 연도 미표기(2026-12-17 열람)
- `tta_term_theorem_proving` — 정리 증명법(theorem proving), TTA 정보통신용어사전, 한국정보통신기술협회, 연도 미표기(2026-12-17 열람)
- `tta_term_total_correctness` — 총 정확도(total correctness), TTA 정보통신용어사전(출처: 단체표준 TTAS.KO-11.0019 소프트웨어 프로세스와 품질 - 용어), 한국정보통신기술협회, 연도 미표기(2026-12-17 열람)
- `tta_term_trusted_computing_base` — 신뢰 컴퓨팅 기반(Trusted Computing Base, TCB), TTA 정보통신용어사전, 한국정보통신기술협회, 연도 미표기(2026-12-17 열람)
- `tta_term_unit_test` — 단위 시험(unit test), TTA 정보통신용어사전, 한국정보통신기술협회, 연도 미표기(2026-12-17 열람)
- `tta_term_vibe_coding` — 바이브 코딩(vibe coding), TTA 정보통신용어사전, 한국정보통신기술협회, 연도 미표기(2026-12-16 열람)

### 기관 (10)

- `boho_advisory_exploited_vulns_path_traversal` — 최근 해킹 공격에 활용되는 취약점 보안 업데이트 권고, 한국인터넷진흥원(KISA) 보호나라&KrCERT/CC 취약점분석팀, 2023
- `etri_device_driver_tools_formal_verification` [PDF] — 디바이스 드라이버 개발 도구 동향, 임채덕·김태호·김정시·마유승·권우일·최용훈(한국전자통신연구원, 전자통신동향분석 21권 1호), 2006
- `etri_static_analysis_code_quality` — SW 개발 R&D 프로젝트에서 소스 코드 품질을 위한 정적분석, 박정현·박영식·정효택(한국전자통신연구원, 전자통신동향분석 32권 1호), 2017
- `kisa_sw_weakness_guide_path_manipulation` [PDF] — 소프트웨어 보안약점 진단가이드(제4장 제1절 3. 경로 조작 및 자원 삽입), 행정안전부·한국인터넷진흥원(KISA), 2021
- `kisa_sw_weakness_guide_removal_criteria` [PDF] — 소프트웨어 보안약점 진단가이드(부록 제2절 구현단계 보안약점 제거 기준 49개), 행정안전부·한국인터넷진흥원(KISA), 2021
- `nia_ai_terms_2026_agentic_engineering_security` — AI 동향과 이슈로 살펴보는 AI 시대에 꼭 알아야 할 핵심 용어 2026(2장 093 AI 에이전트 보안~101 AI 대 AI 방어), 한국지능정보사회진흥원(NIA), 2026
- `nia_ai_terms_2026_coding_agent` — AI 동향과 이슈로 살펴보는 AI 시대에 꼭 알아야 할 핵심 용어 2026(078 코딩 에이전트), 한국지능정보사회진흥원(NIA), 2026
- `spri_ai_brief_2610_agent_reward_hacking_lean_proof` — SPRi AI Brief 2026년 10월호(오픈AI, 허깅페이스 침해 원인으로 훈련 과정 중 보상 해킹 지목; 오픈AI, 에이전트 활용해 밀레니엄 난제 '나비에-스토크스' 증명 발표), 소프트웨어정책연구소, 2026
- `spri_ai_brief_2611_php_vuln_ai_math_proofs` — SPRi AI Brief 2026년 11월호(PHP 취약점 발견과 대응에 AI 모델 활용 ~ 오픈AI, AI 작성 수학 논문 700여 편 동시 공개), 소프트웨어정책연구소, 2026
- `spri_genai_developer_work_impact` [PDF] — 생성형 AI에 의한 소프트웨어 개발자 업무 영향 분석, 진회승·윤보성·신승윤(소프트웨어정책연구소 이슈리포트 IS-179, 월간 SW중심사회 2024.11 Vol.125 수록), 2024

### 보도 (9)

- `news_bloter_php_memory_rce` — PHP 메모리 오류 악용해 서버 침투…SK쉴더스, 패치·재시작 권고, 강준혁 기자·블로터, 2026
- `news_byline_llm_security_agents` — LLM 3대 기업, 보안 에이전트 고도화…개발부터 취약점 잡는다, 곽중희 기자·바이라인네트워크, 2025
- `news_ddaily_aws_c2_lean_model_checking` — [AWS 리인벤트 2026] AWS도 썼다…AI가 쓴 코드, 검증은 에이전트·빈틈은 수학으로, 박재현 기자·디지털데일리, 2026
- `news_ddaily_ot_path_traversal_kev` — 슈퍼마켓 냉동설비 제어기 '무방비'…단포스 CVSS 9.8 취약점, 패치 아직 없어, 이상일 기자·디지털데일리, 2026
- `news_digitaltoday_lean_certificate_astra` — 이번엔 진짜…오픈AI '아스트라' 10년 넘게 못 풀던 수학 난제 10개 풀어, 유승아 인턴기자·디지털투데이, 2026
- `news_digitaltoday_lean_formal_proof_riemann` — 160년 수학 최대 난제 풀렸나…앤트로픽 연구자, 클로드와 '리만 가설' 증명 주장, 홍진주 기자·디지털투데이, 2026
- `news_etnews_vibe_coding_column` — [ET단상] '바이브 코딩'의 환상, 박승래(인사이트온 대표)·전자신문 칼럼, 2026
- `news_zdnet_agentic_coding_2026` — [박준성의 SW] 2026년 에이전트 코딩 결산과 2027년 과제, 박준성(한국SW기술진흥협회 회장)·지디넷코리아 칼럼, 2026
- `news_zdnet_android_rust_memory_safety` — 구글이 안드로이드OS를 러스트로 짜는 이유, 김우용 기자·지디넷코리아, 2023

### 위키 (12)

- `wiki_denotational_semantics` — 표시적 의미론, 한국어 위키백과(위키백과 기여자), 2026년 12월 열람 [짧은 문서, 영어판 첫머리를 옮긴 글로 보임]
- `wiki_fuzzing` — 퍼징, 한국어 위키백과(위키백과 기여자), 2026년 12월 열람
- `wiki_hoare_logic` — 호어 논리, 한국어 위키백과(위키백과 기여자), 2026년 12월 열람
- `wiki_lean` — Lean, 한국어 위키백과(위키백과 기여자), 2026년 12월 열람
- `wiki_llm` — 대형 언어 모델, 한국어 위키백과(위키백과 기여자), 2026년 12월 열람
- `wiki_loop_invariant` — 루프 불변성, 한국어 위키백과(위키백과 기여자), 2026년 12월 열람
- `wiki_machine_code` — 기계어, 한국어 위키백과(위키백과 기여자), 2026년 12월 열람
- `wiki_software_update_patch` — 소프트웨어 업데이트(패치 (컴퓨팅)), 한국어 위키백과(위키백과 기여자), 2026년 12월 열람
- `wiki_soundness` — 건전성, 한국어 위키백과(위키백과 기여자), 2026년 12월 열람
- `wiki_static_program_analysis` — 정적 프로그램 분석, 한국어 위키백과(위키백과 기여자), 2026년 12월 열람
- `wiki_unit_test` — 유닛 테스트, 한국어 위키백과(위키백과 기여자), 2026년 12월 열람
- `wiki_vibe_coding` — 바이브 코딩, 한국어 위키백과(위키백과 기여자), 2026년 12월 열람

### 블로그 (8)

- `blog_ahnlab_vuln_trends_path_traversal` — 2026년 3분기 취약점 동향보고서, AhnLab ASEC 블로그, 2026
- `blog_js970_pl_axiomatic_semantics_notes` — 프로그래밍언어론 2023-04-11 수업정리(Axiomatic Semantics), JS970(개인 블로그, 대학 수업 필기), 2023
- `blog_kakaopay_fe_agent_harness` — AI Agent, 넌 누구냐 2 - 네이티브 개발자를 위한 FE 하네스를 만들고, 레거시가 되기까지, 홀트(오프라인결제클라이언트 팀)·카카오페이 기술 블로그, 2026
- `blog_lycorp_coding_agent_guardrail_testing` — 코딩 에이전트를 활용한 취약점 수집·생성 자동화로 가드레일 모델 고도화, 배수만·LY Corporation Tech Blog, 2026(게시일 미표기, 추정)
- `blog_lycorp_defcon_ctf_ai_vuln_verification` — DEF CON CTF 2026 본선 참가기, 김종환·양성조·임홍렬·LY Corporation Tech Blog, 2026(게시일 미표기, 대회 2026년 8월 이후)
- `blog_samsungsds_js_static_analysis` — 정적 분석으로 자바스크립트 코드의 오류와 코드 스멜(Code Smell) 찾기 ① - 정적 분석 도구와 자바스크립트 코드 결함, 김강호(에스코어)·삼성SDS 인사이트, 2018
- `blog_toss_llm_vulnerability_analysis` — LLM을 이용한 서비스 취약점 분석 자동화 #1, 표상영(토스 Security Researcher)·토스 테크 블로그, 2025
- `blog_woowahan_ai_test_automation` — AI와 함께하는 테스트 자동화: 플러그인 개발기, 강규한·우아한형제들 기술블로그, 2025
