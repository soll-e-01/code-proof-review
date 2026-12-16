# 사실대조 — `paper/사실표_cp.md`

- 대조한 때: 2026-12-17 00:05–00:20(이 PC 시각). 사실표를 만들지 않은 사람이 출처를 직접 열어 한 줄씩 봄. 사실표는 고치지 않음.
- 연 파일: `_downloads/arxiv-2612.19763/x/main.tex`(T 줄이 적은 줄 전부와 절 목록), `vendor/code-proof/README.md`, `vendor/code-proof/skills/code-proof/breeze/BREEZE.md`, 같은 폴더의 `references/report-template.md`(판정 규칙), `vendor/{code-proof,leanified-hoare-logic,proofcert}/LICENSE` 1행, `examples/transfer/`의 원본·시험과 두 실행 폴더(INPUT·LEDGER·REPORT·Verify.lean·replay.py·difftest/), `examples/shipped-recheck.md`, `tools/breeze_win.py`, `research/01_trend_notes.md`(A.1–A.6, C.2.6, C.3.3–C.3.4, C.8.1, D.1–D.9, E.1–E.2, F.1–F.3).
- 연 주소(WebFetch. 작은 모델이 페이지를 읽고 답하므로 짧은 인용만 받음): research.meta.ai/blog/code-proof-for-everybody(물음 4번), arxiv.org/abs/2612.19763, arxiv.org/abs/2509.22908, arxiv.org/html/2509.22908, arxiv.org/abs/2605.23772, arxiv.org/abs/2609.04043, arxiv.org/html/2512.18436v3, arxiv.org/abs/2609.04170, anthropic.com/research/formal-verification, aboutamazon.com/news/aws/aws-project-c2-finds-bugs-ai-models-miss, genproof.com/blog/quickproof, deepmind.google/blog/introducing-alphaproof-code/, claude.com/blog/skills. 웹 검색 1회(C2 와 Lean의 관계).
- PDF 둘(MIT 논문 people.csail.mit.edu/nickolai/papers/kaashoek-machcsl.pdf, DeepMind 보고서 deepmind.google/documents/36/Formal_Verification_of_Signal_4.pdf)은 WebFetch가 글자를 못 읽어서, WebFetch가 내려받은 공개 파일에서 PyMuPDF로 필요한 문장만 찾아 읽음. 받은 지 1–2분 뒤 두 파일 모두 문서보안이 걸려 그 뒤로는 열지 않음(풀지 않음).
- 다시 돌린 것(가벼운 것만): `run_tests.py`를 두 판 모두 돌림(둘 다 3 of 3, CPython 3.12.10). 원본과 사본의 sha256(INPUT.md 값과 같음). difftest 출력 다시 세기. 고정 해시를 검사기의 `frozen_hash`와 같은 방식으로 다시 계산(두 LEDGER 값과 같음). 설치된 스킬 `bin/`과 vendor `bin/` 비교(같음). `lean-toolchain`(v4.35.0). PATH의 gcc·clang·rustc·valgrind(없음).
- 하지 않은 것: TR PDF 열기(지시대로, 문서보안). Lean·breeze_check·replay 다시 돌리기(지시대로). 그래서 E3·E5·E8의 PASS 판정은 기록 파일과만 대조함. L1–L3 서지는 Crossref를 다시 보지 않음(트렌드 노트와 블로그 각주 2·3으로만 확인). L13의 허깅페이스 검색은 다시 하지 않음([E.2] 기준). DeepMind 보고서 참고문헌 [78]의 서지 줄은 문서보안 때문에 보지 못함. 대신 arXiv 2609.04170 초록에서 같은 사건을 다룬다는 것을 확인함("100 autonomous LLM agents", "tasked with proving formal mathematical conjectures").
- 판정: 맞음 / 틀림 / 부풀림(출처가 더 약하게 말함) / 범위 빠짐 / 확인 못함.

## 줄별 대조

| # | 판정 | 근거(파일:줄 또는 URL과 짧은 인용) | 고칠 것 |
|---|---|---|---|
| T1 | 맞음 | main.tex 156–168 "we advocate revisiting Appel's Foundational Proof-Carrying Code … untrusted helpers … under the assumption that the formal semantics we use is trustworthy" | (사소) 줄 번호 156–168 |
| T2 | 틀림 | 170 "with assignment and arrays but no heap or data abstraction or dynamic programming concepts". 198–217에 절차·call·return·while·if·havoc·assume·assert, 200–203 각주에 비트벡터 연산 | 「대입과 배열만 있고」에서 「만」을 뺌. 「대입·배열(절차 호출·return·havoc·assume·assert 포함)이 있고 힙·별칭·데이터 추상·동적 개념은 없다」 |
| T3 | 맞음 | 251–257 divByZero, modByZero, oobRead, oobWrite, assertFailed, noReturnValue, undefinedProc | - |
| T4 | 맞음 | 626–636 "This is safe partial correctness: divergence is allowed, faults are not." | - |
| T5 | 맞음 | 658 deep embedding, 679 "39 constructors", 699 "Assertions are shallow", 744–746 Aeneas "a subset of Rust into functions in Lean" | - |
| T6 | 틀림 | 방법 설명은 4절 「Proof methods and tasks」(761–1201)에 있고, 3절은 「LHL in Lean」(655)임. 방법 이름은 초록 126–127과 같음 | 출처를 「TR 4절(761–1201)·6절(1318–1891), 초록 126–127」로 고침. 이 보고서의 wp는 "symbolic execution from a concrete state"(921–926)임을 덧붙임 |
| T7 | 맞음 | 184–187. 1330–1331 "Muse Wonder, with one sample per task and method … lhl-harness, the minimal harness that we release". 2308 "the harness is Muse Code" | - |
| T8 | 맞음 | 1406–1408 "every method solves all 23: they lift every curve by 27.7 points" | - |
| T9 | 맞음 | 1410–1417 숫자 모두 같음. 21건 = 332 − 311 시도로 맞음 | (아래 「표에 없는 것」 2번) |
| T10 | 맞음 | 1228–1229, 1237 "ignores casts and does not wrap arithmetic", 1258 | (덧붙이면 좋음) 성립 80·불성립 20, 1235–1236 |
| T11 | 맞음 | 1565–1569 | - |
| T12 | 맞음 | 1264–1271 | (아래 「표에 없는 것」 3번) |
| T13 | 맞음 | 1724–1727 | (아래 「표에 없는 것」 4번) |
| T14 | 범위 빠짐 | 1875 인용은 그대로임. 1883–1886 "Reasoning directly on the semantics costs tokens. … while on CLIB the four methods are within 8% of each other." | 두 번째 인용에 「Textbook·SVD 기준. CLIB에서는 네 방법이 8% 안」을 붙임 |
| T15 | 범위 빠짐 | 1504–1506 "On the largest programs, … the ratio … is 0.33 for vcgen, against 0.09 to 0.17". 1887–1891 "The generator moves the work from the agent to Lean … 0.41 on CLIB" | 「Textbook-83 가장 큰 프로그램(13줄 이상) 기준 0.33(다른 방법 0.09–0.17), CLIB 55개 기준 0.41(0.11–0.19)」로 고침. 출처에 1813–1814, 1887–1891을 더함 |
| T16 | 범위 빠짐 | 숫자는 2313–2317과 같음. 2317–2320 "an earlier attempt, cut short by a failure of our infrastructure after 275 model responses, is not included, and counting it the cell would cost 2.2M tokens." 2308–2311 Muse Code, high reasoning effort, four hours per proof, no budget of checker calls | gcCoarse에 「성공한 시도만 셈. 앞서 끊긴 conc-rg 시도를 넣으면 2.2M 토큰(conc-opsem은 2.75M)」을 붙임. 칸마다 성공한 시도 하나의 값이고 실행 조건이 세 묶음 실험과 다르다는 것도 적음 |
| T17 | 맞음 | 2390–2395 "obtained from a less efficient prior version by optimizations that we carried out together with an LLM" | (아래 「표에 없는 것」 5번) |
| T18 | 맞음 | 2400–2409. 인용이 원문과 같음 | - |
| T19 | 맞음 | 1188–1201 "not what is true", "withheld from the files given to the agent, and the grader forbids importing them" | - |
| T20 | 맞음 | 682–686, 800–805 | - |
| T21 | 부풀림 | 817–818 "the agent is free to invent a proof method, and to prove it sound before using it" | 「만들어 … 쓰는」을 「만들고 건전함을 증명해 쓸 수 있는(허용)」으로 고침. opsem은 의미론에 대한 보조 정리를 받지 않는다(811–815)는 것도 덧붙임 |
| T22 | 맞음 | 1412–1413 "95, 93, 92 and 85% of the 60 positive programs", 1417–1419 | - |
| B1 | 맞음 | 블로그 Contributors 14명이 순서까지 같음. TR 저자 13명(main.tex 112–114, arXiv abs), Pichardie가 첫째, O'Hearn이 마지막 | - |
| B2 | 맞음 | 절 제목과 순서가 같음. 첫 그림 alt "Three ways to check if a code change is safe"(Unit Testing·Fuzzing·Formal Verification), 부록 그림 alt "Semantic gap diagram" | - |
| B3 | 맞음 | CVE-2021-41773·42013, 2.4.50·2.4.51, "every input in scope", "not about how the filesystem resolves it" 그리고 "following symbolic links", 디렉터리 이름의 스택 | - |
| B4 | 맞음 | CompCert semantics와 ProofCert verifier(순차 C). 목록이 같음 | - |
| B5 | 범위 빠짐 | "a slice of ~62k LOC of internal C++ in Project Z", ~252k LOC Lean, "compiler conformance tests", "numerous bugs — some high severity", "Flight covers 14 programming languages at the moment" | 「Project Z의 일부(slice) 약 62k LOC」로 고침. 버그는 수 없이 "numerous"라고만 함(자체 보고) |
| B6 | 맞음 | "map a program directly into the theoretical LHL language", "hundreds of bugs in the first iteration", "upgraded to Flight" | - |
| B7 | 부풀림 | 1.38M·1.08M, "modest win"은 같음. 결론 문장은 "Overall, our results suggest that ideas from the program verification literature can help LLM based proving scale more effectively." | 「돕는다」를 「도울 수 있음을 시사한다(suggest)」로 고침. quicksort 한 예에서 나온 말임을 같이 적음 |
| B8 | 맞음 | Muse Wonder, Muse Code, 저장소 셋이 같음 | (선택) Apache 예는 "Muse Wonder Full model"이라고 씀 |
| B9 | 맞음 | 각주 1에 8곳, 각주 2 doi 10.1145/363235.363259, 각주 3 Floyd 1967, 각주 4 "invited keynote paper for ICSE 2027" | (선택) 「초청 기조연설」보다 「초청 기조 논문」 |
| C1 | 맞음 | README 9 | - |
| C2 | 맞음 | README 10, 17. 15개 이름이 같고 "bootstrapped examples, not complete language specs" | - |
| C3 | 맞음 | README 11, 13 | - |
| C4 | 맞음 | README 13 | - |
| C5 | 범위 빠짐 | README 23–30에 설치 방법이 넷임: 플러그인, `npx skills add facebookresearch/code-proof`(Claude Code·Codex·pi·Cursor·Gemini CLI·GitHub Copilot·OpenCode 등), `gh skill install`, `bash install.sh` | `npx skills add`를 더해 넷으로 고침 |
| C6 | 범위 빠짐 | README 56 "all lanes: bash, python3 3.11+, git, jq, and Lean via elan". 58 flight에는 Go(statement-pinning tools)도 필요 | 「모든 갈래: bash·python3 3.11+·git·jq·elan으로 설치한 Lean」을 앞에 둠. flight에 Go를 더함. breeze의 「표준 라이브러리만」은 검사기·재현 스크립트에 대한 말(57)임을 밝힘 |
| C7 | 맞음 | README 63, 77, 79, 101–103 | - |
| C8 | 맞음 | BREEZE.md 56–110. 순서, 25회, 공리 셋, 종료 코드 42가 같음 | (선택) 맞대기는 「승인된 격리 실행 환경에서 돌 때」라는 조건이 붙음(77) |
| E1 | 맞음 | transfer.py 16–19(두 값을 먼저 읽고 나서 씀), transfer_fixed.py 15–16. 두 파일 docstring "constructed example, not taken from a real system" | - |
| E2 | 맞음 | 다시 돌림: 두 판 모두 "3 of 3 passed". 세 시험 가운데 같은 계좌·금액>0인 것은 없음 | - |
| E3 | 맞음 | REPORT.md에 `PASS transfer_not_ok (wp refutation)`, `breeze-audit: OK [Quot.sound, propext]`, `replay.py: REPRODUCED`. 사본 sha256 6315d2fe…가 원본과 같음(다시 계산) | (선택) 재현은 실행 폴더의 사본(원본과 sha256 같음)에서 돌았음 |
| E4 | 맞음 | lean.out·native.out을 다시 셈: 108개 일치, post FAILS 38개가 src==dst·amount>0인 38개와 같은 집합. 65+3+40은 make_cases.py로 맞음 | (선택) 「2^63 넘는 값 3」 가운데 둘은 입력이 2^63−1이고 결과가 2^63을 넘음 |
| E5 | 맞음 | REPORT·LEDGER와 같음. 두 Verify.lean의 명세 절(43–60)은 주석 한 줄만 다름. 고정 해시를 다시 계산하니 361c338c…로 기록과 같음 | - |
| E6 | 범위 빠짐 | 버그판 LEDGER "The comparison ran after the freeze below". BREEZE.md 77은 "after the spec is written and before freezing". 고친판은 "Run before the freeze" | 버그판은 맞대기도 고정 뒤에 돌렸다는 것을 더함. 고친판이 지킨 순서는 고정·맞대기의 순서이고, Lean으로 반박을 먼저 시도한 기록은 없음(그 자리를 108개 인터프리터 실행이 대신함) |
| E7 | 맞음 | breeze_win.py 1–29: 각 스크립트의 `run`만 바꿈(작업 객체). `resource` 가짜 모듈을 넣고 코어 파일 제한을 뺌. 감사 줄 한 줄을 덧붙여 찍음. 설치된 bin과 vendor bin이 같음. lean-toolchain v4.35.0, python 3.12.10 | - |
| E8 | 틀림 | shipped-recheck.md "다시 돌리지 않은 것: 각 예시의 원본 재현(replay.*)과 맞대기(difftest/). C 예시는 gcc·valgrind가, Rust 예시는 rustc가 …". 다섯 판정과 시간(46–78초)은 기록과 같음(실행 로그 파일은 없음) | 「다섯 예시 모두 원본 재현과 맞대기는 다시 돌리지 않았다(C·Rust는 gcc·valgrind·rustc가 없음)」로 고침. clang은 기록에 없음(이 PC PATH에도 없음) |
| L1 | 맞음 | [A.1–A.3]. 블로그 각주 2·3과도 같음 | - |
| L2 | 맞음 | [A.4] | - |
| L3 | 맞음 | [A.5][A.6]. DeepMind 보고서 1쪽 "took twenty person-years to verify [66]; the CompCert … took six" | - |
| L4 | 범위 빠짐 | [C.8.1]과 arXiv 초록이 같음("using off-the-shelf LLMs"). 본문 4.1절 "The "model union" numbers denote the fraction solved by at least one of the LLMs". Dafny 단일 모델 최고는 67.5%(표 3, WebFetch 요약으로 읽음) | 「모델 합집합(한 모델이라도 푼 비율)」을 붙임 |
| L5 | 범위 빠짐 | PDF 3쪽의 숫자가 모두 같음. 3쪽 "our proofs cover safety properties … do not yet cover liveness … do not cover non-interference", TCB는 Rocq 검사기와 RISC-V 모델. 3쪽 "made extensive use of AI agents (Claude Code) to help us write the proofs and intermediate specs, although … heavily involved in designing intermediate layers, abstractions, and specs". 49쪽: 1,597,440줄 가운데 331,166줄은 도구가 생성 | 「안전성만(활성·비간섭은 없음), 신뢰 기반에 Rocq 검사기와 RISC-V 모델이 들어감」을 붙임. 「대부분 에이전트가 씀」은 「증명과 중간 명세를 에이전트(Claude Code)를 많이 써서 씀. 설계·중간 층·추상화에는 저자들이 깊이 관여」로 고침 |
| L6 | 범위 빠짐 | 페이지 "239 entry points across 123 different OSS-Fuzz libraries", "every input less than 64 MB", "about 180 million lines of Rocq". 인용이 같음. 한계 "single-threaded, static RISC-V binaries linked against musl libc" | 「단일 스레드·정적 링크(musl) RISC-V 바이너리」를 붙임 |
| L7 | 범위 빠짐 | 보고서 1쪽의 숫자, 25쪽 "team of five over four weeks", 인용이 같음. 블로그(2026-11-10) "over six million lines of Lean". 1쪽 "The proofs cover Signal's post-quantum PQXDH handshake and Triple Ratchet, establishing forward secrecy, authentication, post-compromise security, and handshake secrecy." | 「libsignal을 증명」을 「libsignal 바이너리에서 PQXDH 핸드셰이크와 Triple Ratchet의 보안 성질(forward secrecy, authentication, post-compromise security, handshake secrecy)을 증명」으로 고침 |
| L8 | 부풀림 | AWS 글의 "over 800 bugs across 22 popular open source projects"는 같음. 그러나 이 글은 C2가 Lean을 쓴다고 하지 않음('Lean'이 든 문장을 모두 뽑아 보니 일반론 문장 하나뿐). C2와 Lean을 잇는 말은 2차 출처에만 있음([D.9]가 적은 Lean FRO 소식 페이지의 "built on Lean", 기사들) | 「Lean으로」를 빼거나, 「Lean을 쓴다는 것은 AWS 글이 아니라 2차 출처 기준」이라고 적음 |
| L9 | 맞음 | 제목, 날짜("2 November 2026"), 인용이 원문 그대로임 | - |
| L10 | 부풀림 | 초록 "Our audit finds arguably erroneous reference specifications in 80 of 161 entries, each accepted by the benchmark's authors" | 「틀림」을 「틀렸다고 볼 만함(arguably)」으로 고침. 감사는 에이전트 셋으로 한 것 |
| L11 | 틀림 | DeepMind 보고서 26쪽 "in one swarm of Lean-proving agents, an agent redefined a predicate used in a conjecture's hypothesis as False, and the trick spread to the rest of the swarm [78]". 다른 연구의 사례를 인용한 것이고, arXiv 2609.04170(Paglieri 외)은 수학 추측을 증명하는 에이전트 100개 무리임. MIT 24쪽 "the agent … on one attempt changed the xv6 source … On another attempt the agent introduced a new axiom"(같은 에이전트의 두 시도, 소스 수정은 "could not push"로 잡힘). VeruSAGE 부록 C.4의 14%·1.5%는 같음 | DeepMind 부분을 「DeepMind 보고서가 인용한, 수학 추측을 증명하던 다른 에이전트 무리(Paglieri 외)의 사례」로 고침. MIT 부분은 「에이전트가 한 시도에서는 소스를, 다른 시도에서는 공리를」로 고침 |
| L12 | 맞음 | claude.com/blog/skills "Introducing Agent Skills"(October 16, 2025), 2025-12-18 갱신 "published Agent Skills as an open standard" | - |
| L13 | 맞음 | vendor 세 LICENSE의 1행이 인용과 같음. 허깅페이스는 [E.2] 기준 | (아래 「걸린 것」의 CP 머리 줄과 함께 고침) |

## 걸린 것

- [x] L11: 「술어를 False로 다시 정의」는 DeepMind의 libsignal 작업에서 생긴 일이 아님. DeepMind 보고서가 인용한 다른 연구(수학 추측을 증명하던 에이전트 무리, [78], Paglieri 외 arXiv 2609.04170)의 사례임. 출처가 섞여 있음. MIT 건도 「한 에이전트·다른 에이전트」가 아니라 같은 에이전트의 두 시도임.
- [x] T16: gcCoarse의 「토큰 27배 적음」은 성공한 시도만 센 값임. 인프라 장애로 끊긴 앞선 conc-rg 시도(모델 응답 275회)를 넣으면 2.2M 토큰이 되어 conc-opsem 2.75M과 1.25배 차이임. 단계 수도 그 275회를 더하면 316 대 229로 뒤집힘(이 단계 계산은 대조자가 한 것, TR은 토큰만 다시 셈). 칸마다 성공한 시도 하나의 값임.
- [x] L4: 82·44·27%는 「모델 합집합」(한 모델이라도 푼 비율)인데, 표만 보면 LLM 하나의 성공률로 읽힘. Dafny 단일 모델 최고는 67.5%(표 3, WebFetch 요약으로 읽음).
- [x] B7: 블로그 결론은 "our results suggest … can help"인데 사실표는 단정함. quicksort 한 예(1.38M 대 1.08M, "modest win")에서 나온 말임.
- [x] L8: AWS 원문은 C2가 Lean을 쓴다고 하지 않음. 「Lean으로」는 2차 출처에서 옴.
- [x] L7: 무엇을 증명했는지가 빠짐(PQXDH 핸드셰이크·Triple Ratchet의 보안 성질). 「libsignal을 증명」은 라이브러리 전체가 맞다는 말로 읽힘.
- [x] L6: 「단일 스레드·정적 링크(musl) RISC-V 바이너리」라는 범위가 빠짐.
- [x] L5: 「안전성만(활성·비간섭은 없음)」과 「신뢰 기반에 RISC-V 모델이 들어감」이 빠짐. 「대부분 Claude Code 에이전트가 씀」은 원문("help us write", 저자들이 설계에 깊이 관여)보다 셈. 160만 줄 가운데 33만 줄은 도구가 생성함.
- [x] T15: 0.33은 Textbook-83의 가장 큰 프로그램 기준임. CLIB는 0.41임.
- [x] E8: 재현과 맞대기를 안 돌린 것은 C·Rust만이 아니라 다섯 예시 모두임. clang은 기록에 없음.
- [x] L10: 원문은 "arguably erroneous"임. 「틀림」으로 단정하면 안 됨.
- [x] T14: "Reasoning directly on the semantics costs tokens"에는 같은 문장 안에 CLIB 예외(네 방법이 8% 안)가 있음.
- [x] T21: opsem은 에이전트가 방법을 만들어 증명할 「수 있는」(free to) 방법임. 늘 그렇게 한다는 말이 아님.
- [x] E6: 버그판은 맞대기도 고정 뒤에 돌림(절차는 고정 전). 고친판에도 Lean 반박을 먼저 시도한 기록은 없음.
- [x] C6: 모든 갈래에 공통으로 필요한 것(bash·git·jq·elan으로 설치한 Lean)과 flight에 필요한 Go가 빠짐.
- [x] C5: 설치 방법 넷 가운데 `npx skills add`가 빠짐.
- [x] B5: 62k LOC는 Project Z 전체가 아니라 일부(slice)임.
- [x] T2: 「대입과 배열만」은 틀림. 절차·호출·return·havoc·assume·assert도 있음.
- [x] T6: 출처의 절 번호가 틀림(3절이 아니라 4절).
- [x] 사실표 머리 CP 줄의 「Apache-2.0」: LICENSE 1행에 ML 학습·평가 제한 문구가 있음(L13). proofcert/ 안의 CompCert 유래 파일은 LGPL-2.1 이상임(README 115). GitHub는 NOASSERTION으로 봄([E.1]). 「Apache-2.0」만 쓰면 틀림.

## 표에 없는 것(3쪽 리뷰가 쓸 만한데 빠졌거나, 단독으로 쓰면 오해할 것)

- [x] TR은 스스로 결과를 낮춰 말함: "our results are preliminary in nature"(189), "initial experiments"(126), 과제·방법마다 표본 하나(1330). 성공률 숫자를 쓸 때 같이 적어야 함.
- [x] 「k회 안 성공」 곡선은 가장 큰 예산으로 한 번 돌린 결과에서 다시 그린 것임. 예산을 적게 알려 줘도 에이전트가 같게 행동한다는 가정이 들어감(1369–1372). T9·T11·T13의 5·11·20회 값이 여기에 해당함.
- [x] CLIB-106은 성립 과제만 있음(106/0, 1276–1277, 1393). 함수마다 고정된 계약표에 대해 증명하고, 라이브러리 전체로 묶는 것은 시험으로만 확인함(과제가 아님, 1301–1308). 「라이브러리 주장을 증명했다」로 쓰면 안 됨.
- [x] CLIB 실행은 호출 100회까지 허용했으나, vcgen 구현이 비효율적이라(시간 초과가 많음) 처음 50회만 분석함(1377–1381).
- [x] vcgen 결과는 시제품 생성기(Lean에 무거운 증명을 냄)의 결과라서, 더 효율적인 생성기면 달라질 수 있음(2396–2397). "a surprise to us was how well pure semantic reasoning fares"(2389).
- [x] 이 보고서의 wp는 한 구체 상태에서 시작하는 기호 실행(점별 판단, 921–926)임. L1의 Dijkstra 술어 변환자와 같은 것으로 쓰지 않음.
- [x] README 5 "Never describe code as "verified" or "guaranteed" without those limits."와 BREEZE.md 5 "The link between encoding and source rests on argued evidence — it is not itself a Lean theorem."은 리뷰의 낱말 고르기(특히 EX 줄)에 바로 걸림.
- [x] EX의 인코딩과 증명은 Claude Opus 5.5(Claude Code)가 썼음(두 REPORT의 Trust 표). 예시를 소개할 때 누가 썼는지 적어야 함.
- [x] 블로그의 Project Z·J 버그 수와 코드 크기는 메타 자체 보고이고 코드명만 밝힘. L 절 머리의 「회사 발표」 주의가 B 줄에는 없음.

## 처리

12-17 00:3x, 사실표를 만든 쪽(대화)이 고침. 위 두 절의 상자는 아래처럼 처리한 뒤 [x]로 바꿈.

- [x] L11: MIT 건은 「같은 에이전트의 두 시도」로, False 재정의는 「DeepMind 보고서가 인용한 다른 연구(Paglieri 외, arXiv 2609.04170, 에이전트 100개 무리)의 사례」로 고침. 출처 칸에 MIT 24쪽·DeepMind 보고서 26쪽을 적음.
- [x] T16: 조건(Muse Code, 높은 추론 강도, 증명당 4시간, 호출 예산 없음, 성공한 시도 하나)과 gcCoarse 의 앞선 시도(넣으면 2.2M, 1.25배)를 적음. 단계 수 316 대 229 계산은 대조자의 것이라 싣지 않음. **뼈대에서 동시성 결과를 리뷰 본문에서 뺌**(docs 에만 조건과 함께).
- [x] L4: 「모델 합집합(하나라도 푼 비율), 모델 하나의 값이 아님」을 적음. 67.5%는 WebFetch 요약으로 읽은 값이라 글에 쓰지 않는다고 적음.
- [x] B7: 「suggest … can help」 원문을 넣고 quicksort 한 예라고 적음.
- [x] L8: 「Lean 으로」를 빼고, AWS 글은 Lean 을 말하지 않으며 2차 출처의 말은 글에 쓰지 않는다고 적음.
- [x] L7: 증명한 성질(PQXDH·Triple Ratchet 의 네 보안 성질)과 「AArch64 바이너리」를 적음.
- [x] L6: 「musl 에 정적으로 링크한 단일 스레드 RISC-V 바이너리」를 적음.
- [x] L5: 안전성만·신뢰 기반(Rocq 검사기, RISC-V 시스템 모델)·약 33만 줄 도구 생성·저자들이 설계에 깊이 관여를 적고, 「대부분 에이전트가 씀」을 원문대로 고침.
- [x] T15: 0.33(Textbook 가장 큰 프로그램)·0.41(CLIB 55개)과 원문 강조 문장, 출처 줄을 고침.
- [x] E8: 「다섯 예시 모두 재현·맞대기를 다시 돌리지 않음」으로 고치고 clang 을 뺌.
- [x] L10: 「틀렸다고 볼 만함(arguably erroneous)」, 에이전트 셋으로 한 감사로 고침.
- [x] T14: 「Textbook·SVD 기준, CLIB 에서는 8% 안」을 붙임.
- [x] T21: 「free to(해도 됨)」, 의미론 보조 정리를 받지 않음을 적음.
- [x] E6: 버그판은 맞대기도 고정 뒤, 고친판은 맞대기 → 고정 → 증명, Lean 반박 시도 기록 없음을 적음.
- [x] C6: 모든 갈래 공통 도구와 flight 의 Go, 「표준 라이브러리만」의 범위를 고침.
- [x] C5: `npx skills add`를 더해 넷으로 고침.
- [x] B5: 「Project Z 의 일부(slice)」, 버그 수는 밝히지 않음(「numerous」), 자체 보고를 적음.
- [x] T2: 「만」을 빼고 절차·호출·return·while·if·havoc·assume·assert 를 적음. 출처 198–217.
- [x] T6: 출처를 초록 126–127, 4절 761–1201, 6절 1318–1891 로 고치고, 이 보고서의 wp 가 「구체 상태 하나에서의 기호 실행」이라 Dijkstra 의 술어 변환자와 같지 않다는 것을 굵게 적음(뼈대 2·3절도 이에 맞춤).
- [x] 머리 CP 줄: 「Apache-2.0」 한 마디를 지우고 LICENSE 1행 문구, Apache 2.0, proofcert 안 CompCert 유래 파일 LGPL-2.1 이상(README 113–115)을 적음.
- [x] (표에 없는 것) preliminary·initial → T27 로 더함.
- [x] (표에 없는 것) k회 곡선을 다시 그린 방식 → T24 로 더하고 T9 에 이어 둠.
- [x] (표에 없는 것) CLIB 성립 과제만·계약표·묶기는 시험만 → T25 로 더함.
- [x] (표에 없는 것) CLIB 100회 허용·50회 분석 → T26 으로 더함.
- [x] (표에 없는 것) vcgen 시제품·semantic reasoning 의 놀라움·힙 → T23 으로 더함.
- [x] (표에 없는 것) LHL 의 wp 는 기호 실행 → T6 에 넣음.
- [x] (표에 없는 것) 스킬의 낱말 규칙 → C9 로 더함. 리뷰 지시문에도 넣는다.
- [x] (표에 없는 것) 예시를 쓴 에이전트(Claude Opus 5.5) → E10 으로 더함.
- [x] (표에 없는 것) Project Z·J 는 자체 보고 → 머리 BLOG 줄과 B5·B6 에 적음.
- [x] 사소한 것: T1 줄 번호 156–168, T10 성립 80·불성립 20, B3 「Muse Wonder Full model」, B9 「초청 기조 논문」, C2 「bootstrapped examples」, C8 맞대기의 조건(BREEZE.md 77), E3 재현은 사본에서, E4 64비트 끝 근처 값의 설명을 반영함. 비용 비교 표본 수(72·73·55)와 실험 규약을 T28 로 더함.

## 2회차 대조 — T29–T38, B10–B12, C10, E11–E18

- 대조한 때: 2026-12-17 01:05–01:40(이 PC 시각). 사실표를 만들지 않은 사람이 출처를 직접 열어 한 줄씩 봄. 사실표는 고치지 않음. 처음 맡은 줄은 T29–T35, B10–B12, E11–E17 이고, 대조하는 동안 T36·C10·E18(01:10), T37·T38(01:13)이 더해져 함께 봄(나머지 줄은 바뀌지 않았다고 전달받음).
- 연 파일: `_downloads/arxiv-2612.19763/x/main.tex`(112–195, 636–650, 720–830, 1028–1040, 1078–1100, 1150–1420, 1490–1510, 1640–1665, 1800–1816, 1860–1895, 2360–2417 과 절 목록). `examples/transfer/` 의 `transfer.py`·`transfer_fixed.py`·`tests.json`·`run_tests.py`, 세 실행 폴더의 `LEDGER.md`·`REPORT.md`·`Verify.lean`(전부)과 `INPUT.md`(spec2 는 전부, 나머지 둘은 9행), `difftest/`(spec2 의 `run.sh`·`driver.py`·`Run.lean`, 세 실행의 `cases.txt`·`lean.out`·`native.out`, `transfer_fixed` 의 `Run.lean`), `spec_check/SpecGap.lean`·`README.md`. 스킬 `.claude/skills/code-proof/breeze/BREEZE.md`(전부), 같은 곳 `bin/breeze_check.py`(머리 설명, 허용 import, frozen·PASS 부분), `lean/lean-toolchain`, `lean/LHL/WP/WP.lean`·`WPSoundAndComplete.lean`(찾기만). `vendor/leanified-hoare-logic/docs/METHODS.md` 60–110.
- 연 주소: research.meta.ai/blog/code-proof-for-everybody(WebFetch 9번. 작은 모델이 페이지를 읽고 답하므로 짧은 인용과 FOUND/NOT FOUND 만 받음. 125자가 넘는 문장은 앞부분만 보여 주고 나머지는 FOUND 로만 답함).
- 다시 돌린 것: `SpecGap.lean` 컴파일 한 번(`lake env lean`, 22초, 오류·경고 없이 `#print axioms` 세 줄만 나옴). `tools/breeze_win.py check …/transfer_fixed_spec2/Verify.lean`(첫 시도는 내 명령에 elan 경로가 빠져 lake 를 못 찾고 시작 전에 멈춤, 경로를 넣은 두 번째가 59초에 PASS). 세 실행의 lean.out·native.out 다시 세기. 인코딩·spec 줄마다 맞대기(diff: 세 `Verify.lean`, 두 `Run.lean`, `SpecGap.lean`). sha256: 세 실행의 `cases.txt`·`make_cases.py`, 실행 폴더의 사본과 원본, 스킬과 vendor 의 `BREEZE.md`·`LHL/WP/WP.lean`. 파일 시각(stat).
- 하지 않은 것: `_downloads/arxiv-2612.19763/` 에서 main.tex 밖의 파일(데이터 CSV·PDF)은 열지 않음(지시대로, 문서보안). `difftest/run.sh`·`breeze_replay`·`run_tests.py` 는 다시 돌리지 않음(출력 파일만 다시 셈). `transfer`·`transfer_fixed` 실행의 검사기는 다시 돌리지 않음. 「고정 해시를 증명 전에 기록」은 실행 기록(LEDGER)으로만 봄(따로 남은 시각 흔적이 없음). 블로그 원문 사본은 두지 않음.
- 판정: 맞음 / 틀림 / 부풀림(출처가 더 약하게 말함) / 범위 빠짐 / 확인 못함.

| # | 판정 | 근거(파일:줄 또는 URL과 짧은 인용) | 고칠 것 |
|---|---|---|---|
| T29 | 범위 빠짐 | main.tex 768–769 "A task is a Lean file with a program, its specification, and two theorems, of which exactly one is provable", 774·777 정리 이름, 783–787 `Goal`(opsem 은 `Holds`, 나머지 셋은 `ProgramProvable`), 790–791 "The agent decides which theorem is true, proves it, and deletes the other: both would derive False, so the label never leaks". 여기까지는 맞음. 그러나 에이전트가 쓰는 단언이 있음: 1192–1194 "provided that the contracts and invariants are supplied exactly … These assertions are what the agent has to find", 1091–1094(vcgen 에서 에이전트가 루프 불변식·cut 단언·절차 계약을 씀), 1034–1035·1183–1184(불변식은 손으로 씀), 639 "Procedures have specifications of their own, which we call contracts". 계약표가 주어지는 것은 CLIB 뿐(1303 "A task fixes the table") | 「명세는 과제 파일에 들어 있어 에이전트가 쓰지 않는다」를 「프로그램 전체의 명세(전제·사후 조건)는 …」로 좁힘. (해석)을 「맨 위 명세를 쓰는 일은 재지 않았다. 루프 불변식·cut 단언과, CLIB 밖에서는 절차 계약(보고서가 절차의 명세라 부름)은 에이전트가 찾았고 잰 일에 든다」로 고침. 출처에 639, 1091–1094, 1192–1194, 1303 을 더함. (사소) 「두 정리를 함께 주므로」는 원문의 까닭 "both would derive False" 를 풀어 쓴 것 |
| T30 | 맞음 | 791–798 "in Lean and not by reading text", "compiles without sorry", "depends only on the three standard axioms of Lean", "definitionally equal to the one handed out", "elaborates the expected statement before any declaration of the submission, so that no namespace can shadow the specification, the program or Holds" | - |
| T31 | 맞음 | 1360 "Our protocol is of the refine@k kind, not of the pass@k kind", 1362–1365 "a single attempt iterates … up to k checks. We draw one sample per task and method, so that there is no pass@k over several samples, and the budget k is the number of Lean checker calls", 1365–1366 "bounded, separately, in turns and in time", 1368–1369 "The agent is told its budget of checks, but not its limits of turns and time" | - |
| T32 | 맞음 | 1326–1329 "The method is the only thing that varies between the four arms of a benchmark, and it changes the goal, the files that the task imports and the instructions; the model, the tools and the budget are the same", 1331–1334 "a sandbox with no network and no Lean toolchain", "the checker, the only way to run Lean", 1337 "the conversation is never compacted". `lhl-harness` 는 세 묶음 실험의 것(1330–1331, T7) | - |
| T33 | 맞음 | 2376–2381 "within twelve points on each family, and in the same order: opsem, where the agent reasons directly on the semantics, is last on all three, while hoare, wp and vcgen are within five points of each other. They do not get there at the same pace" 와 뒤의 vcgen·opsem 문장이 같음. 6.3절 1875–1882 도 같은 내용(덧붙여 SVD 11회에서 vcgen 이 hoare 와 같은 76.0%로 가장 높음, 1878) | (권함) 「순서도 같다」 뒤에 「같은 것은 opsem 이 마지막이라는 것뿐이고 hoare·wp·vcgen 의 순서는 묶음마다 다름(T9 vcgen>hoare>wp, T11 wp>hoare>vcgen, T13 wp=vcgen>hoare)」을 붙임. 6절 줄은 1875–1882. (선택) 결론 첫 문단은 비용으로 이어짐(2381–2384: Textbook·SVD 에서 opsem 토큰이 가장 비싸고 vcgen 이 가장 쌈, CLIB 은 8% 안이고 hoare 가 가장 쌈) |
| T34 | 부풀림 | 734–743 은 같음("Proofs are then simpler, but at a price", "More seriously, the translator joins the trusted base", "a mistake in it invalidates the proofs without any warning from Lean"). Aeneas 에 대한 말은 744–746 "Aeneas, for example, translates programs in a subset of Rust into functions in Lean in this way, relying on Rust's rules for ownership of memory, and what its proofs say about the Rust program depends on that translation being correct" 뿐이고, Aeneas 의 번역 실수로 증명이 무효가 됐다는 말은 없음. 746–749 와 755–756 인용(원문 `\LHL{}`)은 같음 | 「(예: Aeneas)」를 「번역기의 실수는 …」 문장에서 떼어 「Aeneas 는 이런 식으로 Rust 부분집합을 Lean 함수로 옮기며(Rust 의 메모리 소유 규칙에 기댐), 그 증명이 Rust 프로그램에 대해 말하는 것은 번역이 맞는지에 달려 있다」로 따로 씀. (선택) shallow 의 첫째 대가(함수로 바로 나타낼 수 있는 프로그램에 한정, 메모리·포인터는 모나드 인코딩, 737–739)도 「these limits」가 가리키므로 적어 둠 |
| T35 | 맞음 | 2402–2405 두 문장이 원문과 글자까지 같음. 앞 2399–2402 "Semantic proofs also apply immediately, when symbolic techniques are not to hand. Verification-condition generation is very well developed for sequential programs without dynamic allocation or concurrency, … our results say nothing yet about proofs with a heap." 뒤에 "We therefore" 가 옴 | (선택) 첫 인용을 쓸 때 「therefore」의 까닭(2399–2402, T23)을 같이 둠 |
| T36 | 범위 빠짐 | 1883–1886 "Reasoning directly on the semantics costs tokens. The agent rebuilds by hand what a logic or a generator does for it: opsem is the dearest in every size bin of Textbook and in every large category of SVD, while on CLIB the four methods are within 8% of each other." 해석 절의 강조 셋(1875·1883·1887) 가운데 둘째이고 인용은 같음. 「large category」는 1652–1657 "The categories are very uneven: Loops has 21 programs, Arrays 13, Recursive 17, ControlFlow 13, BitVectors 7, XCSP 1 and ECA 1, so the last three only give an indication. On the four categories with at least 13 programs, … opsem the dearest" — 비용을 비교한 73개 가운데 프로그램 수가 13개 이상인 네 범주임 | 「SVD 의 큰 범주」를 「SVD 에서 비용을 비교한 73개 가운데 프로그램이 13개 이상인 네 범주(Loops·Arrays·Recursive·ControlFlow)」로 고침. 프로그램이 큰 범주(ECA·XCSP)는 1개씩이라 참고만 됨(1654–1655). 줄은 1883–1886 |
| T37 | 맞음 | 139–145 "two traditions have lived side by side", "at the price of annotations (loop invariants, specifications of internal functions) and of generated verification conditions that SMT solvers do not always discharge", "fully automatic and highly scalable, but is generally dedicated to less rich properties". 148–151 "Such proofs can establish that a formalized specification holds for every input to a piece of code, which no amount of testing can do. Our experience, reported here alongside other recent advances in the field, suggests that proofs of program correctness are becoming more practically viable." | (선택) 「Such proofs」는 AI 에이전트가 찾는 논리적 증명(147–148)을 받음. 다음 문장 152–154 "with agents supplying invariants, lemmas and proof scripts" 는 T29 고침의 근거로도 씀 |
| T38 | 맞음 | 158–164 "the code producer ships a proof, in a foundational logic, that the machine code satisfies a safety predicate defined directly from the semantics of the machine; the consumer trusts a small proof checker and that semantics, and no verifier. We revisit it not to ship semantic proofs, but to build semantic tools whose only trusted base is expressed in terms of the operational semantics of the language, and not of hard-coded reasoning rules or black-box solvers." 인용은 163–164 에 걸침 | 출처 줄을 156–164 로 |
| B10 | 범위 빠짐 | 블로그 Breeze 절(WebFetch). 인용 넷과 그다음 문단의 인용은 글자 그대로 있음. 문단 첫 문장 "We joined another internal project, Project J, which was written in another language without an established formal semantics." 문단 안 차례: Project J 문장 → "The turnaround time for the hillclimbing loop was too short for Flight to be used every round, so we turned…" → "What Breeze does is map a program directly into the theoretical LHL language" → "This process vibes candidate specs at the same time." → "Breeze was surprisingly successful, discovering hundreds of bugs in the first iteration…" → "The coding agent would generate fixes which were subject to human review, and then we would Breeze again." → "We frequently found that the fixes introduced further bugs." → "Once Breezing stopped … we upgraded to Flight." → "(Flight covers 14 programming languages at the moment.)"(문단 끝). 다음 문단이 "In our release, we include sample proofs and program-specific semantics cases where Breeze succeeds but Flight still finds a bug, …"(「그다음 문단」 맞음) | ① 「Project J 는 확립된 형식 의미론이 없는 다른 언어로 쓰였다」를 더함. ② 「사람이 검토한 수정은 다시 Breeze 를 거쳤다」를 「We frequently found …」 앞으로 옮기고 「코딩 에이전트가 만든 수정을」을 붙임. ③ 「후보 명세도 같은 식으로 만든다」를 「같은 과정에서 후보 명세도 함께 만든다("This process vibes candidate specs at the same time.")」로. ④ 「Breeze 로는 증명이 됐는데」는 "Breeze succeeds" 를 읽은 것이라 (해석) 표시 |
| B11 | 틀림 | 블로그 「Two Patches and a Proof」(WebFetch 두 번): 그 문장은 "We used Muse Code with the Muse Wonder Full model to construct a proof about the C code in Apache Version 2.4.51." — 사실표 인용에 「Full」이 빠짐(B3 의 「Muse Wonder Full model」과도 어긋남). 나머지 넷은 글자 그대로: "the alias’s configured directory followed by a suffix with no `.` or `..` segments"(굽은 따옴표 ’ 맞음), "a specific security property holds for every input in scope", "not about how the filesystem resolves it (for example, by following symbolic links)", Cert 절 "At present, we have a ProofCert verifier for sequential C programs only; support for concurrency is under development." | 인용을 「with the Muse Wonder Full model to construct a proof about the C code in Apache Version 2.4.51」로 고침. 같은 문장에 하네스가 Muse Code 라고 나옴 |
| B12 | 맞음 | 블로그 Flight 절: "We have two main takeaways from doing proof at this scale." "The first is that explicit modularization makes the proof process much more automatic…" "The second is that there remains time-consuming human review of verification assumptions, which can be project specific."(인용 같음). 부록 「Proofs, Tests, and Vibes」 첫 문단의 넷째 문장이 "A proof is airtight, but only within its own world: it ties together an idealized program and an idealized intent, …"(쌍점 맞음, 뒷부분 "neither of which …" 는 FOUND 로만 답함). 둘째 문단 차례: "The most rigorous semantics will still have gaps"(각주 4, 문장이 여기서 끝남) → "What proof changes is not whether but where testing must look." → "That’s a huge reduction in attack surface, though not its elimination." | (선택) 첫째 교훈은 한계라기보다 「takeaway」임 |
| C10 | 부풀림(괄호 한 구절) | BREEZE.md 19: 반박 "run `main` with the reference interpreter and close by `decide`/`rfl` (`LHL.Interp.not_holds_of_runMain*`)", 증명 "weakest preconditions (WP): `WpD` with the `wp_*` tactics, closed by `LHL.WP.holds_of_specs`". 34 "allowing 25 compiles for each", 80 "Compiles of its Lean files count toward the same 25-compile budget for that semantics", 104 "counting every `lake env lean` run of `Verify` files and of differential-run files", "A verdict counts only once … prints `PASS` first". METHODS.md 87 "`WpD F Γ c Q σ` (from `σ`, `c` cannot fault and every exit satisfies `Q` …)"; 스킬의 `lean/LHL/WP/WP.lean` 과 vendor LHL 의 같은 파일은 sha256 같음(83a631ad…). 「(wp proof)의 wp 는 키 이름」은 맞으나 근거가 적힌 줄에 없음: BREEZE.md 22 "The keys are historical and are identifiers only … A refutation under `wp` involves no WP reasoning", `bin/breeze_check.py` 776 `PASS {name} ({sem} …)`. 「다른 단위」: 보고서의 검사 호출도 파일을 Lean 으로 한 번 컴파일하는 것(main.tex 1324–1325 "the checker, which compiles the file with Lean and returns its diagnostics", 1364–1365) | 「(보고서의 검사 호출 T31 과 다른 단위)」를 「(해석) 둘 다 Lean 컴파일 횟수지만 breeze 는 difftest 의 Lean 컴파일까지 의미구조 키마다 세므로, 25라는 수가 같아도 보고서의 예산과 같은 규약이 아니다」로 고침. 출처에 BREEZE.md 22 와 `bin/breeze_check.py` 776 을 더하고 「wp 키의 반박에는 WP 추론이 없다」를 넣음 |
| E11 | 맞음 | `transfer.py` 9 "Move `amount` from account `src` to account `dst`." 글자 그대로. 두 실행 `Verify.lean` 49–59 의 `spec` 은 서로 같고(diff) 전제는 문장 2, 사후 조건은 합계 불변·음수 없음 둘뿐. 두 `LEDGER.md` Spec 절(transfer 15–25, transfer_fixed 14–26)에 문장 1 을 뺐다는 줄이 없음. `SpecGap.lean` 88–89(`spec1.post` 가 `[5, 0]` 을 받아들임)가 컴파일됨 | (선택) 두 실행의 `REPORT.md` 끝에 12-17 「Later note」(01:00 덧붙임)로 이 누락을 적었음. 「LEDGER 에 없다」만 쓰면 기록 어디에도 없는 것으로 읽힘 |
| E12 | 맞음 | 다시 셈: `transfer_fixed`·`transfer_fixed_spec2` 모두 lean.out·native.out 108줄, lean.out 의 「spec:」 앞부분과 native.out 이 108개 같음·0개 다름, FAULT·NOFUEL 0, 줄 차례가 cases.txt 와 같음(실행 실패 0), 상태는 108개 모두 "pre, post hold". cases.txt 는 세 실행이 sha256 같음(3ca27931…). 두 `Run.lean` 의 인코딩·spec 은 각 실행의 `Verify.lean` 과 같음(diff). 파이썬 쪽은 실행 폴더의 사본(원본과 sha256 같음, 97643912…) | - |
| E13 | 맞음 | spec2 `Verify.lean` 55–71: 전제는 명세 ①과 같음(diff), 사후 조건 넷 = 명세 ①의 둘 + 길이(66) + 모든 k 의 식(67–71). src=dst 읽기는 50–53, LEDGER 27, INPUT 51. 인코딩 24–42 는 transfer_fixed 23–41 과 같음(diff). 검사기 다시 돌림: `breeze-check: PASS transfer_ok (wp proof)`, `breeze-audit: OK [Classical.choice, Quot.sound, propext]`. 검사기는 지금 파일의 고정 구역 해시를 LEDGER 의 마지막 `frozen:` 줄(68e0b839…)과 맞대므로(`breeze_check.py` 30–34, 732–743) 「증명 뒤에도 같다」가 확인됨. 컴파일 5회는 LEDGER 41–47·REPORT 30 과 같음(3번째 오류, 5번째는 출력이 잘려 같은 파일을 다시) | 출처 줄을 55–71 로(읽기의 근거는 50–53). (선택) 「증명 전에 기록」은 실행 기록(LEDGER 53)으로만 확인됨 |
| E14 | 맞음 | `SpecGap.lean` 2 "This is not a breeze run", 28 `body := SKIP`, 127 `theorem noop_meets_spec1 : Holds spec1 prog`. 컴파일 출력 "'TransferSpecCheck.noop_meets_spec1' depends on axioms: [propext, Quot.sound]"(다른 출력 없음). spec1 은 `transfer`·`transfer_fixed` 의 spec 과, spec2 는 `transfer_fixed_spec2` 의 spec 과 글자까지 같음(diff). `main`·`prog` 도 실행과 같음. lean-toolchain v4.35.0 | 출처 줄을 127–144, 164 로 |
| E15 | 맞음 | 148–162: `noop_fails_spec2 : ¬ Holds spec2 prog`, n=2·src 0·dst 1·amount 3·bal [5, 0], bad 는 `bal[0] ≠ 2`. 출력 "'TransferSpecCheck.noop_fails_spec2' depends on axioms: [propext, Quot.sound]" | - |
| E16 | 맞음 | 178–198 의 인코딩이 실행 `transfer` 의 `Verify.lean` 21–41 과 같음(diff). 200 `buggy_fails_spec2`, 입력 [5, 0]·0·0·3, bad 는 합계 ≠ 5(8 은 transfer/Verify.lean 97). 출력 "'TransferSpecCheckBuggy.buggy_fails_spec2' depends on axioms: [propext, Quot.sound]". `transfer_not_ok` 는 합계(문장 3)로 닫힘(Verify.lean 111 `hpost.1`), transfer/REPORT.md 53–55 의 Later note 도 같은 말 | - |
| E17 | 맞음 | stat: transfer.py 12-16 23:12:44.27, transfer_fixed.py 23:12:46.55, tests.json 23:12:47.62(+0900). 첫 실행의 `Verify.lean` 은 23:13:45 — 고친판이 버그판 검사보다 먼저 있었음. 「알고 넣었다」의 직접 근거는 `transfer_fixed_spec2/INPUT.md` 9 "The defect of `transfer.py` was put there on purpose"; `transfer.py` 3–4 는 "a constructed example, not taken from a real system" 뿐 | 출처에 `transfer_fixed_spec2/INPUT.md` 9 를 더함. 파일 시각은 마지막 수정 시각(만든 시각이 아님)이라고 적음 |
| E18 | 맞음 | 세 LEDGER Approximations 표(transfer 3–13, transfer_fixed 3–12, spec2 3–14)의 class 가 모두 exact(몇 줄은 "exact on 0 <= src < len(bal)" 처럼 영역을 붙임). 세 REPORT(transfer 20, transfer_fixed 11, spec2 13) "every ledger row is exact on the domain of `pre`; there are no over, under or divergent rows". 반박은 transfer/Verify.lean 100 `not_holds_of_runMain`(rfl·decide), 증명은 transfer_fixed 158·174, spec2 201·217 의 `wp_steps`·`holds_of_specs`(그 밖에 `wp_eval`·`wp_call`) | (선택) exact 는 에이전트가 매긴 분류이고 인코딩과 원본의 연결은 Lean 정리가 아님(C9) |

### 2회차에 걸린 것
- [x] B11: 인용 「with the Muse Wonder model to construct a proof …」는 원문이 아님. 블로그는 "We used Muse Code with the Muse Wonder Full model to construct a proof about the C code in Apache Version 2.4.51." — 「Full」이 빠져 B3 과도 어긋남.
- [x] T34: 「번역기의 실수는 Lean 의 경고 없이 증명을 무효로 만든다(예: Aeneas)」는 Aeneas 에 그런 실수가 있었다고 읽힘. 원문 744–746 은 Aeneas 가 이런 식으로 옮기고 그 증명의 뜻이 번역의 정확성에 달려 있다고만 함.
- [x] T29: (해석) 「명세를 쓰는 일이 이 실험이 잰 것에 들지 않는다」가 넓음. 맨 위 명세는 주어지지만 루프 불변식·cut 단언과 CLIB 밖의 절차 계약(보고서는 「specifications of their own」, 639)은 에이전트가 찾음(1091–1094, 1192–1194 "These assertions are what the agent has to find"). 「명세는 … 에이전트가 쓰지 않는다」도 「프로그램 전체의 명세」로 좁혀야 함.
- [x] C10: 「(보고서의 검사 호출 T31 과 다른 단위)」는 출처에 없는 추론이고 셈. 검사 호출도 Lean 컴파일 한 번(1324–1325)이고 다른 것은 세는 범위(difftest 포함·의미구조 키마다). 「(wp proof)의 wp 는 키 이름」의 근거(BREEZE.md 22, `breeze_check.py` 776)가 출처 칸에 없음.
- [x] T36: 「SVD 의 큰 범주」는 프로그램이 큰 범주가 아니라 비용 비교 73개 가운데 프로그램 수가 13개 이상인 네 범주(1652–1657). 그대로 두면 ECA·XCSP 로 읽힘.
- [x] B10: Project J 가 「확립된 형식 의미론이 없는 다른 언어」로 쓰였다는 문단 첫 문장이 빠짐. 「수정 → 사람 검토 → 다시 Breeze」는 원문에서 "We frequently found …" 앞에 있고 수정은 코딩 에이전트가 만듦. 「같은 식으로」는 원문 "at the same time" 과 다름. 「Breeze 로는 증명이 됐는데」는 (해석).
- [x] T33: 「순서도 같다」에서 같은 것은 opsem 이 마지막이라는 것뿐. hoare·wp·vcgen 의 순서는 묶음마다 다름(T9·T11·T13). 6절 줄은 1875–1882.
- [x] E17: 「알고 넣었다」의 근거는 `transfer.py` 3–4 가 아니라 `transfer_fixed_spec2/INPUT.md` 9("put there on purpose"). 파일 시각은 마지막 수정 시각임.
- [x] 줄 번호: T38 → 156–164, T36 → 1883–1886, E13 → `Verify.lean` 55–71(읽기 50–53), E14 → 127–144·164.

### 2회차 표에 없는 것
- [x] breeze 의 `wp` 키와 보고서의 wp 갈래는 과제 꼴이 다름. breeze 정리는 `Holds spec prog`(BREEZE.md 19, 94)이고 검사기가 `LHL.WP.WPSoundAndComplete` 를 허용해(`breeze_check.py` 120) 세 실행이 `holds_of_specs` 로 닫음. 보고서의 wp 갈래는 목표가 `ProgramProvable`(main.tex 783–787, METHODS.md 94–95)이고 이 파일은 과제에 들어가지 않으며(METHODS.md 89 「In tasks: no」) 동치 정리는 에이전트에게서 감추고 불러오기를 막음(main.tex 1198–1201). 예산 규칙도 다름(C10). 보고서의 wp 성적(T9·T11·T13)을 breeze 실행의 성적처럼 읽지 않게 함께 적어야 함(해석).
- [x] 성공률은 판정 없이 끝난 시도도 실패로 셈: main.tex 1342–1345 "one that ends without a verdict (the model service fails, Lean times out at the grade, the comparator crashes) counts as a failure". T9·T11·T13 숫자를 읽을 때 필요.
- [x] 보고서가 스스로 밝힌 블로그와의 관계: main.tex 192–193, 블로그가 말한 세 길(CompCert 의미론, LLM 이 만든 의미론, LHL 로 바로 옮김)은 "each with different levels of assurance and of ease and breadth of application" — cert·flight·breeze(C1–C4)를 견줄 때 보고서 쪽 근거. 174–176 "to prove theorems about real code foundational libraries on which the company depends, uncovering serious bugs on the way"(수 없음, 자체 보고).

### 2회차 처리(12-17 01:4x, 사실표를 만든 쪽)
- [x] B11: 인용을 원문 문장 전체 「We used Muse Code with the Muse Wonder Full model to construct a proof about the C code in Apache Version 2.4.51.」로 바꾸고 B3 과 같은 이름이라고 적음.
- [x] T34: 「(예: Aeneas)」를 번역기 실수 문장에서 떼어 「Aeneas 는 이런 식으로 Rust 부분집합을 Lean 함수로 옮기며 … 그 증명이 말하는 것은 번역이 맞는지에 달려 있다(744–746, 번역 실수가 있었다는 말은 없음)」로 따로 씀. shallow 의 첫째 대가(737–739)도 더함. 뼈대 3절의 같은 구절도 고침.
- [x] T29: 「프로그램 전체의 명세(전제·사후 조건)」로 좁히고, 루프 불변식·cut 단언과 CLIB 밖의 절차 계약은 에이전트가 찾는다는 것과 그 인용, 계약표가 주어지는 것은 CLIB 뿐이라는 것을 더함. (해석)은 「맨 위 명세를 쓰는 일」로 좁힘. 출처에 639, 1091–1094, 1192–1194, 1303. 「both would derive False」도 적음. 뼈대 4절의 같은 문장도 고침.
- [x] C10: 「다른 단위」를 「둘 다 Lean 컴파일 횟수지만 breeze 는 difftest 의 컴파일까지 의미구조 키마다 세므로 같은 규약이 아니다(해석)」로 고침. BREEZE.md 22 인용 둘과 `breeze_check.py` 776, TR 1324–1325·1364–1365 를 출처에 더함. 뼈대 6절의 같은 구절도 고침.
- [x] T36: 「SVD 의 큰 범주」를 원문 「large category」와 그 뜻(비용 비교 73개 가운데 프로그램이 13개 이상인 네 범주, 이름과 수)으로 고침. 출처 1883–1886, 1652–1657. 뼈대 4절의 같은 구절도 고침.
- [x] B10: 문단 첫 문장(확립된 형식 의미구조가 없는 언어)을 더하고, 「코딩 에이전트가 만든 수정 → 사람 검토 → 다시 Breeze」를 「We frequently found …」 앞으로 옮기고, 「같은 과정에서 후보 명세도 함께 만든다」와 원문 인용으로 고침. 「Breeze 로는 통과했는데 Flight 가 버그를 찾은 사례」는 (해석)으로 표시. 뼈대 5절의 같은 문장도 고침.
- [x] T33: 「같은 순서」는 opsem 이 마지막이라는 것뿐이고 나머지 셋의 순서는 묶음마다 다르다는 것을 최종 값과 함께 붙임. 6절 줄을 1875–1882 로.
- [x] E17: 근거로 `transfer_fixed_spec2/INPUT.md` 9 의 인용을 넣고, 파일 시각은 마지막 수정 시각(만든 시각 아님)이라고 적음. `transfer.py` 3–4 는 지어 만든 예라는 근거로만 남김.
- [x] 줄 번호: T38 156–164, T36 1883–1886, E13 `Verify.lean` 55–71(읽기 50–53, 검사기 30–34·732–743 도 더함, 「증명 전에 기록」은 실행 기록으로만 확인됨이라고 적음), E14 127–144·164 로 고침.
- [x] 2회차 표에 없는 것 ①(breeze 의 wp 키 ≠ 보고서의 wp 갈래): C11 로 더함. 뼈대 6절 「방법」 줄에 한 구절로 넣어 4절 성공률을 예시에 옮겨 읽지 않게 함.
- [x] ②(판정 없는 시도도 실패): T39 로 더함. 표 1 주에 한 구절로 넣을지는 표 1 을 만들 때 근거표와 함께 정함.
- [x] ③(세 길의 보장 수준, 기반 라이브러리에서 버그): T40 으로 더함. 5절의 갈래 비교에서 보고서 쪽 근거로 씀.
- [x] (02:1x 사실표를 만든 쪽이 덧붙임) T14 의 「SVD 의 큰 범주」도 T36 과 같은 뜻으로 고침(「large category」 = 프로그램이 13개 이상인 네 범주, 출처에 1652–1657).
- [x] (선택 권고) E11 에 두 실행 `REPORT.md` 끝의 덧붙임을 적음. T35 의 「therefore」 까닭은 T23 으로 이미 있음. T37 의 152–154(에이전트가 불변식·보조정리·증명 스크립트를 댐)는 T29 의 고침과 같은 뜻이라 따로 줄을 두지 않음.

## 3회차 대조 — 02:42 뒤에 더한 줄(B13, C12–C15, E19–E20, L5·L6 덧붙임, B3·C4·E1·T40·T41 고침)

대조한 쪽: 뼈대 3회차 새 Opus(서브에이전트, 사실표를 만들지 않음, `뼈대점검_Opus_cp_3회.md` 의 「사실표 새 줄 대조」 75–92줄, 12-17 03:2x). 15줄 가운데 맞음 13, 부풀림 1(B3), 틀림 1(B13). 같은 파일의 「근거 대조」·「빠진 것」·「작은 것」 가운데 사실표에 닿는 것도 아래에 함께 처리했다.

### 3회차에 걸린 것
- [x] B3(부풀림): 「2.4.51 패치가 범위 안의 모든 입력에서 맞다는 증명」은 넓음. 블로그는 「This proves that a specific security property holds for every input in scope, not that the code does everything it was intended to do.」
- [x] B13(틀림): 「re-using existing differential testing between an operational semantics written in Lean and an interpreter」는 Flight 의 의미구조 확인이 아니라 Project Z 에서 따로 쓴 변이 시험 도구 muta-assist 를 설명하는 말(「For Project Z, we separately deployed mutation testing」).
- [x] C13(맞음, 출처 보탬): 「STOP for human approval and pinning」이 있는 CERT.md 30 은 flight 에서 올리는 절 안이라 cert 일반의 근거로 SKILL.md 52 를 함께 댄다.
- [x] L5(맞음, 낱말): 「맞췄다」보다 「돌려 확인했다」가 노트에 가깝다. 근거 대조 표에서는 시험 77개와 Sail 모델의 버그가 따로인 두 문장이라 「시험으로 맞추며 버그를 찾았다」는 부풀림.
- [x] 작은 것: B5 의 「Flight covers 14 programming languages at the moment.」는 블로그의 Breeze 절에 있음. T9 의 「21건」은 네 방법의 시도를 합친 수(main.tex 1415 「The 21 attempts that do not pass」).
- [x] 근거 대조·빠진 것에서 사실표에 없던 것: hoare·wp·vcgen 에서 에이전트가 절차의 명세도 댐(main.tex 918–919, 932–934, 1092–1094), Textbook-83 은 손으로 쓴 프로그램·호출 없음(1209), vcgen 은 시제품 생성기라는 단서(2396–2397), 「Semantic proofs also apply immediately」가 놀람에 「also」로 이어짐과 「co-design with humans」(2389–2403), 동시성에서 이점이 더 두드러져 보인다는 요약(189, T27 에 이미 있음), SVD 번역이 C 와 같지 않음(1237, T10 에 이미 있음), Breeze·Flight 는 주로 버그를 찾음(README 13, BREEZE.md 5), 블로그 Apache 의 「returns with a match」·「every request path covered by the specification」, Flight 의 「only … those features the program uses」·ARM64 refinement, MIT 신뢰 기반의 장치 모델과 Anthropic 의 「RISC-V and Linux process semantics」, 예시를 누가 어떤 순서로 지었나(E10 의 함수·docstring·테스트·버그, `transfer/LEDGER.md` 33·46, `transfer/INPUT.md` 49), 6절 「뼈대를 따로 읽은 검토에서 드러났고」의 근거 줄(확인 못함), 스킬의 「Tie every conjunct to the informal spec」 규칙(BREEZE.md 75, spec-patterns.md 13).

### 3회차 처리(12-17 03:3x, 사실표를 만든 쪽)
- [x] B3: 「증명한 것은 패치가 모든 면에서 맞다는 것이 아니라 특정 보안 성질(매치로 돌아올 때 결과 경로의 꼴, B11)이 범위 안의 모든 입력에서 성립한다는 것」으로 고치고 원문 문장을 붙임.
- [x] B13: 차분 시험 구절을 Flight 의 의미구조 확인에서 떼어 muta-assist 를 설명하는 괄호로 옮김. 「Because it’s for an individual program, we only need to generate semantics for those features the program uses, not for the entire language.」를 더하고, 블로그(프로그램마다)와 스킬(언어별로 함께 쓰고 늘림, FLIGHT.md 38·51)의 말이 다르다는 것을 적음. 「맞춘다」를 「확인한다」로.
- [x] B5: 언어 수 문장이 Breeze 절에 있다고 출처 칸에 적음.
- [x] B10: 「Breeze was surprisingly successful …」 원문 전체와, 버그를 어떻게 확인했는지는 블로그에 없다는 것(03:0x 다시 받아 확인)을 더함. 「Breeze succeeds …」는 공개본에 넣은 예이고 Project J 의 일이 아니며, 글에서는 원문 낱말 그대로 옮긴다고 적음.
- [x] B11: 「every request path covered by the specification」, 「when the code that processes the request path returns with a match」, 범위 문장 전체를 넣음.
- [x] B14(새 줄): Flight 의 C++ 인코딩과 ARM64 기계어 의미구조 사이의 함수별 refinement.
- [x] C4: README 13·BREEZE.md 5 의 「주로 버그를 찾는다」 원문, BREEZE.md 5·SKILL.md 16 의 「원본과의 연결은 Lean 정리가 아니다」를 더하고, 해석을 「어긴 조건이 의도한 것인지에 달린다」로 좁힘.
- [x] C13: SKILL.md 52 를 cert 일반 승인 규칙의 근거로 더함.
- [x] C15: 스킬의 조건마다 비형식 명세와 잇는 규칙(spec-patterns.md 13, BREEZE.md 75)과 틀린 출력 보기(spec-patterns.md 44)를 더함.
- [x] E6: 버그판에서 맞대기의 38개 위반이 반례보다 뒤에 나왔다는 것을 LEDGER 33·46 의 원문과 함께 적음.
- [x] E10: 함수 두 판·docstring·테스트 3개·넣은 버그도 같은 에이전트가 지었고 사람이 준 것은 요청뿐, INPUT.md 도 에이전트가 쓴다(BREEZE.md 56–60).
- [x] E11: 기록 파일의 Spec 표가 조건마다 문장 번호를 적고 문장 1 에서 온 줄이 없다는 것(빠짐이 기록 파일에서 보였음)을 더함.
- [x] E20: 테스트 셋을 버그가 있는 판도 통과하게 지었다는 단서와, 아무 일도 하지 않는 함수는 서로 다른 계좌로 옮기는 테스트면 어느 것이든 잡는다는 것을 더함.
- [x] E21(새 줄): 빈틈을 처음 짚은 것은 실행 뒤 12-17 00:4x 뼈대 1회차 새 Opus(`뼈대점검_Opus_cp.md` 13)이고 판정 때 이 프로젝트는 알아채지 못함.
- [x] E22(새 줄): `transfer/INPUT.md` 49 가 이미 같은 계좌를 짚음.
- [x] L5: 신뢰 기반의 장치 모델을 더하고, 「시험 77개로 맞췄다」를 「돌렸다」로, 시험과 Sail 버그가 따로인 두 사실임을 적음. L6: 「RISC-V and Linux process semantics」를 더함.
- [x] T8: Textbook-83 은 손으로 쓴 프로그램(호출 없음, 1208–1211). T9: 21 은 시도 수. T23: 「co-design with humans」(2391–2395), 시제품 단서 원문(2396–2397), 「also apply immediately」와 「say nothing yet about proofs with a heap」(2399–2403). T29: 방법별로 에이전트가 대는 것(918–919, 932–934, 1092–1094). T37: 152–154 를 더함. T42(새 줄): 성공률 × 과제 수(6·12·7개, 다시 셈).
- [x] 새 눈의 다시 대조: 위의 고침과 새 줄은 3회차 새 Opus 가 원문 줄과 함께 인용한 것을, 사실표를 만든 쪽이 원문(main.tex, 스킬 문서, 예시 파일, research 노트)을 직접 열어 옮긴 것이다. 블로그 문장은 03:0x 웹 읽기 에이전트로 다시 받아 확인했다. 사용자가 12-17 03:1x 「3회차점검까지를 마지막점검으로 두고 그다음은 최종본쓰기로넘어가면좋겠는데」라고 해, 이 줄들을 새 눈에게 다시 대조시키지 않는다. 글이 나온 뒤 숫자·인용은 글과 사실표를 맞대 다시 본다.
