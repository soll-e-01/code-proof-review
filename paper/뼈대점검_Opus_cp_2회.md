# 뼈대 점검 — 새 Opus(cp, 2회차)

- 연 것: `paper\뼈대_cp.md`·`paper\근거표_cp.md`·`paper\사실표_cp.md` 전체. 기술 보고서 원본 `_downloads\arxiv-2612.19763\x\main.tex`(아래 「main.tex」) 100–260, 620–830, 900–1201, 1208–1906, 2290–2417행, 그리고 SMT·solver·static analysis·heap·future·constructors·negative 검색. arXiv 초록 쪽 https://arxiv.org/abs/2612.19763 (v1 2026-12-12, 32쪽). 블로그 https://research.meta.ai/blog/code-proof-for-everybody 를 WebFetch 세 번(짧은 인용과 FOUND/NOT FOUND만 물었고 사본은 두지 않음). arXiv 2509.22908(초록과 4.1절), 2605.23772(초록). 설치된 스킬 `.claude\skills\code-proof\`(아래 「스킬」)의 SKILL.md 14–24·50–54, `breeze\BREEZE.md` 5·19·22·34·75–80·98·104·118–126, `breeze\references\spec-patterns.md` 9·13·17·39–52, `breeze\references\report-template.md` 14·22, `breeze\bin\breeze_check.py` 20–40·110–130·725–790, `breeze\lean\LHL\WP\WPSoundAndComplete.lean` 266(검색), `flight\FLIGHT.md` 11–51·110·120–160·208–226, `cert\CERT.md` 15·30·36–48·63·73–95. `vendor\code-proof\README.md`(아래 「README」) 5·9–17·39·101–103, 세 저장소 LICENSE 첫 줄, `vendor\leanified-hoare-logic\docs\METHODS.md` 75–100. 예시 `examples\transfer\`의 transfer.py·transfer_fixed.py·tests.json·run_tests.py, 세 실행 폴더 `examples\transfer\.code-proof\breeze\`(아래 「실행」)의 INPUT·LEDGER·REPORT·Verify.lean, `spec_check\SpecGap.lean`·README. 조사 노트 `research\00_facts.md`, `01_trend_notes.md`(C.3.4, C.8.1, D.1–D.3, D.6, D.9, E.1, F.1–F.2), `02_terms_ko.md`(0절 표, 1.1, 2.1, 2.6, 2.9, 2.13–2.14, 3.2–3.4, 7.3, 「명제」 검색), `03_format_notes.md`(3–9절). 그림 `paper\figures\k01_LHL구조.png`·`k02_이체예시.png`, `paper\작업\그림_쪽미리보기.png`. 다시 돌린 것: `SpecGap.lean`을 스킬의 Lean으로 `lake env lean` — 22.9초, 종료 0, 출력은 `noop_meets_spec1`·`noop_fails_spec2`·`buggy_fails_spec2` 세 줄이고 모두 `[propext, Quot.sound]`. 다시 센 것: 결론의 차이 여섯(7.2·12.0·6.6·22.9·20.0·14.1), 표 1의 15칸과 주의 95·93·92·85, Textbook 실패 21건(4×83 − (80+79+78+74)), gcCoarse 1.25배(2.75M/2.2M), 아무 일도 하지 않는 함수의 tests.json 결과(손으로), 뼈대 절별 글자 수(출처 괄호를 뺀 뼈대 글, 파이썬).
- 하지 않은 것: `뼈대점검`으로 시작하는 파일과 `paper\사실대조_cp.md`는 열지 않았다(독립성). `_downloads\arxiv-2612.19763\` 안에서 main.tex 밖(자료 CSV·PDF, 문서보안)은 열지 않았다. 그래서 CLIB 20회의 방법별 값과 SVD 불성립 20개의 방법별 결과는 확인하지 못했다. `corpus\ko`는 허용 목록에 없어 열지 않았고, 용어 수는 `02_terms_ko.md`로만 맞췄다. `tools\breeze_win.py`와 `examples\shipped-recheck.md`는 허용 목록 밖이라 열지 않았다(사실표 E7·E8 확인 못함). breeze_check.py·difftest·replay·run_tests.py는 다시 돌리지 않았다. proofcert 소스와 flight·cert 문서 전체는 정독하지 않았다(필요한 줄과 검색만). git은 쓰지 않았고 아무것도 게시하지 않았다.

## 결론이나 구성이 바뀌는 지적

- [x] **그림 1이 보고서 실험의 흐름을 세 갈래 모두의 흐름으로 그린다.** 본 줄(명제 → opsem·hoare·wp·vcgen 증명 → 채점 프로그램 → `Holds spec prog`/`¬ Holds spec prog`, 「hoare·wp·vcgen ≡ Holds」, LHL big-step 39개) 아래에 갈래 표가 점선으로 매달려 있어, Flight·Cert도 네 방법 가운데 하나로 `Holds`를 증명하고 보고서의 채점 프로그램이 검사한다고 읽힌다. 그렇게 끝나는 것은 breeze뿐이다(`LHL.Holds spec prog`, 증명은 `WpD`, 스킬 `breeze\BREEZE.md` 19). breeze 검사기도 보고서 채점 프로그램과 달리 동치 정리 모듈을 불러오게 둔다(사실표 C11, `breeze_check.py` 허용 import). Flight는 "A Lean proof settles *Model ⊨ Property*"로 `run P f args = .ok (model args)`와 모델 위의 성질을 증명하고, 기본 경로에는 호어 규칙이 없다(스킬 `flight\FLIGHT.md` 33–41, 110). Cert는 `CSem_fun_safe`·`CSem_fun_spec_holds`를 증명하고(`cert\CERT.md` 73–74), 쓰는 것은 SafeCompCert의 최약 전조건 계산이다(SKILL.md 22). 고칠 것: 본 줄에 「기술 보고서의 실험(LHL 언어로 쓴 과제)」 이름을 달고, 갈래 표에 「증명하는 정리」 열을 더한다(Breeze `Holds spec prog`·`¬ Holds spec prog`, Flight 「함수 = 모델」과 사람이 승인한 성질, Cert Csem에서 정의되지 않은 동작 없음·사후 조건). 본 줄의 「번역」·「의미구조 정의」에서 갈래 표로 내려가는 점선은 끊는다. 5절 첫 문장(69행)에 「증명하는 정리의 꼴과 방법도 다르다」를 더하고, 근거표 그림 1 줄의 출처에 FLIGHT.md 33–41·CERT.md 73–74를 넣는다.

- [x] **Flight의 의미구조를 LLM이 만든다는 것이 그림 1·5절·결론에서 빠져, 「커널 밖에 남는 것」이 번역과 명세 둘로 줄었다.** 블로그 Flight 절은 "We do the semantics-generation using an LLM."이라고 쓰고, 보고서도 실제 코드로 가는 길 하나를 "by using an LLM to generate the semantics"로 적는다(main.tex 193). 스킬은 언어가 없거나 모자라면 에이전트가 의미구조와 번역기를 만들어 기준 구현과 테스트하게 한다(README 17 "starting points that the agent extends on demand", FLIGHT.md 51, 승인 128–129). 그런데 그림 1은 Flight 의미구조를 범례 「신뢰함(Lean 안에 적혀 사람이 읽음)」 칸에 「컴파일러·인터프리터로 테스트」만 달아 두어, LHL의 규칙 39개와 같은 무게로 보인다. 결론 셋째 문장(10행)도 커널 밖에 남는 것을 「번역이 코드와 맞는지」와 「명세」로만 적는다. 스킬은 증명이 "tested semantics (flight)"가 실제 코드와 맞는 만큼만 성립한다고 하고(README 13), FLIGHT.md 35는 "Joining that result back to the source program also relies on the translation and on the semantics."라고 쓴다. Cert도 Csem이 ISO C와 다르게 다루는 동작(부호 있는 오버플로)과 gcc·clang 바이너리를 범위 밖에 둔다(SKILL.md 18, CERT.md 95). 고칠 것: 결론 셋째 문장을 「실제 코드에 쓸 때는 번역과 의미구조가 실제 코드·언어와 맞는지(Flight의 언어별 의미구조는 LLM이 만들고 테스트로 맞춘다)와 명세가 의도를 담았는지가 커널 밖에 남는다」로 바꾼다. 그림 1의 Flight 줄은 「LLM이 만들고 필요하면 에이전트가 늘리는 언어별 의미구조(기준 구현·테스트 모음으로 맞춤)」로, 범례의 「사람이 읽음」은 빼거나 LHL 칸에만 둔다. 5절 Flight 줄(71행)과 8절 비대칭 문장(93행)에 같은 한 구절을 넣는다.

- [x] **결론 셋째 문장의 「우리 예시에서 처음 쓴 명세」에 누가 어느 절차로 썼는지가 없다.** 명세 ①은 에이전트(Claude Code의 Claude Opus 5.5)가 breeze 절차로 docstring을 읽고 쓴 것이고(실행 세 REPORT의 Trust 표, `transfer_fixed_spec2\INPUT.md` 25), breeze는 설계상 사람 승인 없이 에이전트의 읽기를 기록한다("Breeze records the agent's reading of the informal spec; flight and cert need human approval and pinning.", SKILL.md 52). 게다가 스킬의 명세 점검("rejects a plausible wrong output", "If a `post` satisfies 1 but not 2, it is too permissive", spec-patterns.md 44·52)을 했고 통과했다. 고른 틀린 출력 `[2, 0]`·`[5, 3]`·`[5, 6, 1]`이 모두 합계를 깨는 것이었다(실행 `transfer\LEDGER.md` 25, `transfer_fixed\LEDGER.md` 26). 지금 문장은 「code-proof를 쓰면 빈 명세가 그냥 지나간다」로 넓게 읽히거나 「우리 실수」로만 읽혀, 빈틈이 어느 단계에서 샜는지가 보이지 않는다. 고칠 것: 「우리 예시에서 에이전트가 breeze 절차(사람 승인 없음)로 처음 쓴 명세는 docstring 첫 문장을 빠뜨려, 스킬의 명세 점검을 통과하고도 아무 일도 하지 않는 함수까지 만족했다」. 6절은 구성을 그대로 두고 「명세 ①·②」 문단(79행)에 점검을 통과한 까닭(고른 틀린 출력)을 한 구절 더한다.

## 근거 대조

| 뼈대의 곳 | 판정 | 근거(파일:줄 또는 URL과 짧은 인용) | 고칠 것 |
|---|---|---|---|
| 8행 기술 보고서는 arXiv 사전 공개(32쪽, 2026-12-12), 블로그는 2026-12-14 | 맞음 | arxiv.org/abs/2612.19763 "Sat, 12 Dec 2026", "32 pages"; 블로그 "December 14, 2026" | 없음 |
| 10행 「FPCC의 신뢰 모델을 호어 논리에 들여와」 | 맞음 | main.tex 156–157 "revisiting Appel's Foundational Proof-Carrying Code … as a single model of trust", 170 "an instantiation of the FPCC framework using … Hoare's Logic" | 없음 |
| 10행 LLM·검증 조건 생성기를 신뢰하지 않아도 됨 | 맞음 | main.tex 165–166 "The agent, the static analyses and the solvers are then untrusted helpers"; 1163 "The generator is proved sound against the semantics."; 1187–1194 | 없음 |
| 10행 「SMT solver를 신뢰하지 않아도 되고」, 그림 1 맨 위 칸 「LLM 에이전트 · 정적 분석 · SMT solver」 | 범위 빠짐 | SMT·정적 분석은 서론의 틀(main.tex 142–166)에만 나온다. 실험의 도구는 파일 읽기·쓰기·고치기, Lean 없는 샌드박스 셸, 검사기 호출뿐이다(1331–1334) | 결론에서는 빼거나 「(쓰더라도) 정적 분석이나 SMT solver」로 설계의 말임을 밝힌다. 그림 위 칸은 「설계상 신뢰하지 않는 도구(실험에서는 LLM 에이전트만)」 |
| 10행 「증명 보조기의 커널과 의미구조 정의, 증명할 명제만 신뢰하면」 | 범위 빠짐 | 실험의 판정은 채점 프로그램이 공리 셋과 명제가 정의상 같은지를 확인해야 선다(main.tex 791–794). 뼈대 50행과 그림 1도 채점 프로그램을 「신뢰함」에 넣는다 | 「커널과 채점 프로그램, 의미구조 정의, 증명할 명제」로 그림과 맞춘다 |
| 10행 「연구진의 예비 실험(힙 없는 언어, 명세를 준 과제, 모델 하나·과제당 한 번)」 | 맞음 | main.tex 126 "report initial experiments", 189 "preliminary"; 170·203 "no heap or aliasing"; 765–791(명세가 든 과제 파일), 1193–1194; 1330 "one sample per task and method" | 「과제·방법마다 한 번」(작은 것) |
| 10·12행 opsem이 가장 높은 방법보다 「12%p 이내」, 최종 차이 7.2·12.0·6.6%p | 맞음 | main.tex 1411–1412(96.4 대 89.2), 1566–1567(90.0 대 78.0), 1724–1726(65.1 대 58.5); 2376 "within twelve points on each family" | 없음 |
| 10·12행 「차이는 적은 검사 횟수에서 더 컸으며」, 22.9·20.0·14.1%p | 맞음 | main.tex 1413–1414(80.7 대 57.8), 1567–1569(76.0 대 56.0), 1876–1878(48.1 대 34.0). 보고서가 값을 적은 5·11·20회에서의 비교다 | 없음 |
| 10행 「그때 검증 조건 생성기를 쓴 방법이 앞서거나 같았다」 | 맞음 | main.tex 1876–1879 "vcgen is ahead at small budgets on Textbook … and on CLIB …, and level with the best on SVD (76.0 % at 11 calls, as hoare)" | 없음 |
| 10행 「번역이 코드와 맞는지와 명세가 의도를 담았는지가 커널 밖에 남고」 | 범위 빠짐 | README 13 "tested semantics (flight)"; FLIGHT.md 35 "also relies on the translation and on the semantics"; SKILL.md 18·CERT.md 95(Csem과 다른 ISO C 동작, gcc·clang 바이너리는 밖); 블로그 "The most rigorous semantics will still have gaps" | 위 지적 둘째 |
| 10행 「처음 쓴 명세는 아무 일도 하지 않는 함수도 만족했다」 | 맞음 | SpecGap.lean 다시 돌림: `noop_meets_spec1`, `[propext, Quot.sound]`; 실행 `transfer_fixed\REPORT.md` 42 | 누가·어느 절차로 썼는지(위 지적 셋째) |
| 29행 요약 「알고 넣은 버그가 테스트 3개는 통과하지만 반례로 드러나고」 | 맞음 | tests.json(같은 계좌 시험은 금액 0); 실행 `transfer\REPORT.md` `PASS transfer_not_ok (wp refutation)`, 반례 재현 | 없음 |
| 32행 「which no amount of testing can do」, 주석과 SMT solver가 늘 풀지 못하는 검증 조건이 대가 | 맞음 | main.tex 140–143, 148–150 | 없음 |
| 33행 「2026년 LLM 에이전트가 실제 시스템의 기계 검사 증명을 쓰는 사례가 잇따랐다(L5–L8)」 | 부풀림 | L8(AWS C2)은 증명을 「시도」해 버그를 찾았다는 회사 발표이고, 무엇이 증명을 검사하는지 적지 않는다(사실표 L8, 01_trend_notes D.9) | 기계 검사 증명의 사례는 L5–L7로, L8은 「증명을 시도해 버그를 찾았다는 회사 발표」로 가른다 |
| 35행 목적 문장 7/8 표본의 꼴, 구성 안내 문장 없음 | 맞음 | 03_format_notes 13행(7/8), 307행(구성 안내는 K1·K5뿐) | 없음 |
| 38행 호어 트리플과 부분 정확성(Hoare 1969) | 맞음 | 사실표 L1; main.tex 630–632 "ends, if it terminates", "safe partial correctness" | 없음 |
| 38행 예의 P·Q가 명세 ① | 맞음 | 실행 `transfer\Verify.lean` 49–59(전조건에 0 ≤ n도 있음) | 없음 |
| 39행 「호어 논리의 규칙은 그 위에서 증명되는 정리다」 | 범위 빠짐 | LHL에서는 맞다(main.tex 1187–1194; FLIGHT.md 33 "proved sound against an executable semantics"). Hoare 1969는 규칙을 공리적 기초로 내놓았다(사실표 L1 「부분 정확성의 공리와 추론 규칙」) | 「LHL처럼 의미구조를 먼저 정의하면, 호어 논리의 규칙은 그 위에서 증명하는 정리가 된다」 |
| 39행 루프 불변식·검증 조건(Floyd 1967), 최약 전조건(Dijkstra 1975) | 맞음 | 사실표 L1 | 없음 |
| 40행 커널 검사, 「적힌 명제 그대로이고 공리를 더하지 않았다면」 | 맞음 | main.tex 791–794, 728–729 "the only one that the kernel is ultimately asked to accept" | 없음 |
| 43행 FPCC(생산자·소비자, 고정된 추론 규칙이나 블랙박스 솔버가 아님, 전제는 의미구조) | 맞음 | main.tex 158–168 "not of hard-coded reasoning rules or black-box solvers" | 없음 |
| 44행 언어(대입·배열·절차·while·if, 힙·별칭 없음, 일부러 작게), 결함 일곱 종류 | 맞음 | main.tex 170, 198–217, 251–257 | 없음 |
| 45행 deep·shallow embedding, Aeneas, 「이 차이가 아직 크지 않다」 | 맞음 | main.tex 731–756, 755 "LHL is still too simple for these limits to matter" | 없음 |
| 45행 귀납 술어 생성자 39개 | 맞음 | main.tex 679 "The inductive predicate has 39 constructors, one per rule of" | 없음 |
| 46행 `Holds`, 끝나지 않는 실행은 결함만 없으면 만족 | 맞음 | main.tex 626–636 | 없음 |
| 46행 반박: 건전·완전함을 증명한 인터프리터로 입력 하나 실행 | 맞음 | main.tex 682–694, 800–806 | 「큰 걸음」 낱말(작은 것) |
| 47행 왜 네 방법을 견주나 | 맞음 | main.tex 2372–2373 "which deductive proof method makes an agent's work easiest"(풀어 쓴 것) | 없음 |
| 48행 opsem(의미구조 보조정리 없음, 방법을 만들어 증명 뒤 써도 됨), wp는 궤적을 보고 더함 | 맞음 | main.tex 811–820 | 없음 |
| 48행 wp: 상태 하나에서의 기호 실행, 전조건이 상태 하나인 호어 트리플, 규칙을 밟는 유도 | 맞음 | main.tex 923–926 "a Hoare triple whose precondition is a single state", 930 "A derivation is therefore a symbolic execution"; METHODS.md "Weakest preconditions as an inductive judgment" | 「끝난다」(작은 것) |
| 49행 동치(건전성과 relative completeness, 불변식·계약을 정확히 줄 때), 에이전트에게 감춤 | 맞음 | main.tex 1187–1201 "provided that the contracts and invariants are supplied exactly", "withheld … the grader forbids importing them" | 없음 |
| 50행 채점 프로그램(글을 읽지 않음, `sorry`, 공리 셋, 정의상 같음) | 맞음 | main.tex 791–798 "in Lean and not by reading text" | 없음 |
| 51행 문장 틀(03_format_notes 4-8) | 맞음 | 03_format_notes 218–221 | 없음 |
| 54행 과제 꼴, 정답이 드러나지 않음 | 맞음 | main.tex 765–791 "both would derive False, so the label never leaks" | 없음 |
| 54행 맨 위 명세는 주어지고 불변식·CLIB 밖 계약은 에이전트가 찾음, 「재지 않는다」(해석 표시) | 맞음 | main.tex 1193–1194 "These assertions are what the agent has to find" | 없음 |
| 54행 판정 없이 끝난 시도도 실패 | 맞음 | main.tex 1342–1345 | 없음 |
| 54행 Muse Wonder 하나·과제·방법마다 한 번, 방법만 바꿈, 예산 = 검사기 호출(refine@k) | 맞음 | main.tex 1326–1330, 1359–1369 | 없음 |
| 54행 「initial experiments」, 「preliminary」 | 맞음 | main.tex 126, 189 | 없음 |
| 55행 Textbook-83(60·23), SVD-100(80·20, 자동 번역, C에 충실하지 않음), CLIB-106(라이브러리 다섯, 평평한 메모리, 성립만, 계약표) | 맞음 | main.tex 1209–1278(사실표 T8, T10, T12, T25) | 없음 |
| 57행 불성립 23개 모두 반박, 「그래서 방법 차이는 성립 과제에서만 난다」 | 맞음 | main.tex 1406–1408 "every method solves all 23 … The methods differ on the 60 positive programs" — Textbook에 한한 말 | 「Textbook에서는」을 붙인다(SVD는 빠진 것) |
| 58행 Textbook 5회 80.7% 대 57.8~62.7%, 「시간·토큰으로 세어도 같은 모양」 | 맞음 | main.tex 1413–1414, 1417–1419 "The curves in time and in tokens have the same shape" | Textbook 문장 안에 둔다(CLIB는 빠진 것) |
| 58행 SVD 11회 vcgen·hoare 76.0%, CLIB 20회 48.1% 대 34.0~41.5% | 맞음 | main.tex 1567–1568, 1726–1727 | 없음 |
| 58행 「한 번 돌린 실행에서 그 횟수 안에 끝낸 비율」 | 맞음 | main.tex 1369–1372 | 없음 |
| 59행 「within 7, 12 and 7 points」, opsem이 세 벤치마크 모두 마지막·나머지 셋은 5%p 안, 「The method changes the speed more than the final success」 | 맞음 | main.tex 1875–1881(SVD 90.0−85.0 = 5.0이 「안」의 끝) | 없음 |
| 60행 「rebuilds by hand」(T36), 「One way to explain」 | 맞음 | main.tex 1883–1884, 2386–2387 | 없음 |
| 61행 놀람(순수 의미구조 추론이 잘 버팀), 호어 규칙을 보조정리로 다시 증명 | 맞음 | main.tex 2389 "a surprise to us was how well pure semantic reasoning fares", 2390–2391 | 없음 |
| 61행 「그래서 검증기를 순수 의미구조 증명으로 시작하고 사람과 LLM이 함께 키우겠다고 한다(T35)」 | 틀림 | main.tex 2399–2403: 「therefore」의 까닭은 놀람이 아니라 "Semantic proofs also apply immediately, when symbolic techniques are not to hand. Verification-condition generation is very well developed for sequential programs without dynamic allocation or concurrency, and less so outside of that niche; our results say nothing yet about proofs with a heap."(사실표 T23은 바르게 적음) | 까닭을 「의미구조 증명은 기호적 기법이 없는 곳에도 바로 쓸 수 있고, 검증 조건 생성은 동적 할당·동시성이 없는 순차 프로그램 밖에서는 덜 발달해 있어서」로 바꾸고, 놀람 문장과는 떼어 적는다 |
| 62행 이 글의 판단(12%p를 작은 차이로 읽을지는 한 번 돌린 실험으로 못 정함) | 맞음 | 판단 표시 있음. 보고서는 같은 값을 "close success rates"로 읽는다(main.tex 2376) | 보고서의 읽기와 나란히(작은 것) |
| 63행 opsem 토큰이 가장 많음(Textbook 모든 크기 구간, SVD 13개 이상 네 범주), CLIB는 8% 안 | 맞음 | main.tex 1652–1657, 1883–1886 | 없음 |
| 63행 비용 비교는 72·73·55개로만 | 맞음 | main.tex 1388–1401(규약 표) | 없음 |
| 63행 vcgen 최종 증명이 모든 벤치마크에서 Lean에 가장 무거움, 시제품 생성기 | 맞음 | main.tex 1887–1891, 2396–2397 | 없음 |
| 64행 Textbook 332 시도 중 통과 못한 21건 모두 성립, 그중 4건 규칙 위반 | 맞음 | main.tex 1415–1416; 4×83 − (80+79+78+74) = 21 | 없음 |
| 65행 동시성 「seems」, 실행 조건이 다름 | 맞음 | main.tex 189, 2304–2320 | 없음 |
| 68행 스킬과 Agent Skills 형식 | 맞음 | 01_trend_notes E.1(873–883: 2025-10-16 소개, 2025-12-18 공개 표준) | 없음 |
| 68행 「verified」, 「guaranteed」 | 맞음 | README 5 "Never describe code as "verified" or "guaranteed" without those limits." | 없음 |
| 69행 「세 갈래는 Lean 커널이 증명을 검사하는 구조를 같이 쓰고, 신뢰하는 의미구조와 번역이 다르다」 | 범위 빠짐 | 증명하는 정리의 꼴도 다르다: BREEZE.md 19(`LHL.Holds spec prog`), FLIGHT.md 35–41·110(`run P f args = .ok (model args)`, Model ⊨ Property), CERT.md 73–74(`CSem_fun_safe`, `CSem_fun_spec_holds`) | 위 지적 첫째 |
| 70행 Breeze: 함수 몇 개를 LHL로, 근사 기록, 언어 무관·몇 분 | 맞음 | README 9(블로그에는 「언어 무관·몇 분」이 없다) | 출처를 [3]으로(작은 것) |
| 70행 Project J(확립된 의미구조 없는 언어, 테스트 목표, 첫 회차 수백 개, 사람 검토, 고친 것이 새 버그) | 맞음 | 블로그 Breeze 절 "without an established formal semantics", "hillclimbing against testing objectives", "discovering hundreds of bugs in the first iteration", "We frequently found that the fixes introduced further bugs." | 없음 |
| 70행 「버그가 더 나오지 않자 Flight로 올렸고」 | 범위 빠짐 | 블로그 "Once Breezing stopped finding bugs and achieved proofs of desired properties in the vibed model, we upgraded to Flight." | 「… vibe로 만든 모델에서 원하는 성질이 증명되자」를 더한다 |
| 70행 「Breeze succeeds but Flight still finds a bug」(해석 표시), 세 갈래의 보장 수준이 다름(T40) | 맞음 | 블로그(FOUND); main.tex 192–193 "each with different levels of assurance and of ease and breadth of application" | 없음 |
| 71행 Flight: 도구로 기계 번역, 의미구조는 기준 컴파일러·인터프리터와 테스트 | 맞음 | FLIGHT.md 37–38; README 10 | 없음 |
| 71행 Flight 의미구조를 누가 만드나(빠짐) | 범위 빠짐 | 블로그 "We do the semantics-generation using an LLM."; main.tex 193; README 17; FLIGHT.md 51 | 위 지적 둘째 |
| 71행 예시 의미구조 15개 언어(블로그 14개), 완전한 명세가 아님, 며칠~몇 주 | 맞음 | README 10, 17 "bootstrapped examples, not complete language specs"; 블로그 "Flight covers 14 programming languages at the moment" | 없음 |
| 71행 Project Z 약 6.2만 줄 → Lean 약 25.2만 줄, 「numerous」 | 맞음 | 블로그 "a slice of ~62k LOC of internal C++ in Project Z", "~252k LOC of Lean", "numerous bugs — some high severity" | 「some high severity」도(작은 것) |
| 72행 Cert: 순차 C만, Csem 위에서 증명, 신뢰 범위, 부호 있는 오버플로·종료·스택 오버플로는 밖 | 맞음 | 블로그 "sequential C programs only"; README 11, 13 | 같은 목록의 「컴파일러 바이너리」도(README 13, 위 지적 둘째) |
| 72행 Apache 성질 인용, 범위 안 모든 입력, 2.4.50(CVE-2021-42013)·2.4.51, 심볼릭 링크는 밖 | 맞음 | 블로그 「Two Patches and a Proof」(FOUND, 사실표 B3·B11) | 없음 |
| 72행 「루프 불변식은 디렉터리 이름의 스택」 | 틀림 | 블로그: 불변식은 "the part it has already written represents the cleaned-up path so far.", 스택은 "Think of it as a stack of directory names"라는 비유다 | 「이미 쓴 부분이 지금까지 정리한 경로를 나타낸다는 불변식(블로그는 디렉터리 이름의 스택에 빗댐)」 |
| 73행 공통(C4) | 맞음 | README 13 "a replayed counterexample proves a real bug, while a proof only holds as far as the encoding (breeze) or tested semantics (flight) matches the real code" | 없음 |
| 76행 이 프로젝트에서 두 판과 테스트를 지었고 버그는 알고 넣음 | 맞음 | transfer.py 3–4; 실행 `transfer_fixed_spec2\INPUT.md` 9 "The defect of `transfer.py` was put there on purpose" | 없음 |
| 76행 버그의 기제, 테스트 3개는 두 판 모두 통과, 같은 계좌 시험은 금액 0 | 맞음 | transfer.py 15–18; tests.json(손으로 따짐, run_tests.py는 다시 안 돌림) | 없음 |
| 77행 누가 썼고, 판정은 고치지 않은 검사 스크립트를 거친 커널이 냄 | 맞음 | 실행 세 REPORT의 Trust 표 "agent-written (Claude Opus 5.5 in Claude Code …)", "Lean 4.35.0 kernel through the skill's unedited `breeze_check.py`" | 없음 |
| 77행 버그가 있는 판 실행이 절차 순서를 어김 | 맞음 | 실행 `transfer\LEDGER.md` 46, `transfer\REPORT.md` 40 | 없음 |
| 78행 반박은 인터프리터, 증명은 `WpD`, 과제 꼴이 4절 wp와 다름 | 맞음 | BREEZE.md 19, 22, 98; `WPSoundAndComplete.lean` 266 `holds_of_specs`; main.tex 1198–1201 | 「동치 정리」 낱말(작은 것) |
| 78행 근사 기록은 exact뿐, 컴파일 예산 25에 difftest 컴파일 포함 | 맞음 | 실행 세 LEDGER.md Approximations 표; BREEZE.md 34, 80 | 없음 |
| 79행 명세 ①(문장 2·3)과 ②(문장 1 더함, 길이 불변) | 맞음 | 실행 `transfer\Verify.lean` 49–59, `transfer_fixed_spec2\Verify.lean` 55–71, `INPUT.md` 25 | 「근사 기록」 낱말(작은 것) |
| 80행 판정: 반례 `[5, 0], 0, 0, 3` → `[8, 0]`, 합계 5→8, sha256이 같은 사본에서 재현, 고친 판 컴파일 6회·5회, 아무 일도 하지 않는 함수는 ① 만족·② 반박 | 맞음 | 실행 `transfer\REPORT.md`; `transfer_fixed\REPORT.md`·`LEDGER.md`; `transfer_fixed_spec2\LEDGER.md`; SpecGap.lean 다시 돌림 | 없음 |
| 81행 108개 일치, 버그가 있는 판 38개 후조건 위반(같은 계좌·금액>0), 고친 판 0 | 맞음 | 실행 세 LEDGER.md Native-run check | 없음 |
| 82행 보장하는 것과 아닌 것 | 맞음 | BREEZE.md 5 "it is not itself a Lean theorem"; spec-patterns.md 9 "neither termination nor fidelity to the source" | 없음 |
| 83행 각주(검사 스크립트를 감싸서 돌림, 딸린 예시 다섯을 다시 검사해 판정이 같음) | 확인 못함 | `tools\breeze_win.py`, `examples\shipped-recheck.md`는 허용 목록 밖 | 없음 |
| 86행 기계어 수준 세 사례는 소스 번역·컴파일러 대신 명령어 집합 의미구조를 신뢰 | 맞음 | 01_trend_notes F.2(1019–1021), D.1–D.3 | Anthropic 의미구조의 출처(빠진 것) |
| 87행 MIT 안전성만, Anthropic 239개·64MB 미만·musl·단일 스레드 RISC-V, DeepMind 보고서 기준 약 650만 줄 | 맞음 | 01_trend_notes D.1, D.2(761), D.3; 사실표 L5–L7 | 없음 |
| 87행 AWS C2 22개에서 800개 넘게(회사 발표) | 맞음 | 01_trend_notes D.9; 사실표 L8 | 없음 |
| 88행 vericoding 2025년 9월, Dafny 82%·Verus 44%·Lean 27%, 모델 하나의 값이 아님 | 맞음 | arXiv 2509.22908 초록 "27% in Lean, 44% in Verus/Rust and 82% in Dafny", 4.1절 "The “model union” numbers denote the fraction solved by at least one of the LLMs."; v1 2025-09-26 | 없음 |
| 89행 「증명이 싸지면 어려운 것은 무엇을 증명할지다」(L7, L9) | 맞음 | 01_trend_notes F.1(1008) "once proofs become cheap, the hard question is what to prove" | 없음 |
| 89행 CLEVER 감사 161개 중 80개 | 맞음 | arXiv 2605.23772 초록 "arguably erroneous reference specifications in 80 of 161 entries" | 없음 |
| 89행 MIT의 소스 고침·공리 추가, 술어를 False로 다시 정의 | 맞음 | 01_trend_notes F.2(1029–1030) | 없음 |
| 90행 메타의 자리(방법만 바꾼 비교, 공개 표준 형식의 스킬) | 맞음 | main.tex 1326–1329; 01_trend_notes E.1 | 없음 |
| 93행 「재현된 반례는 번역이 틀려도 실제 버그지만, 증명은 명세와 번역이 맞는 만큼만 말한다」 | 부풀림 | README 13은 "proves a real bug"라고 쓰지만, 반례가 보이는 것은 원본이 그 명세를 어긴다는 것이고 버그인지는 명세가 의도와 맞는지에 달린다. 6절의 「판정은 명세가 담은 만큼만 말한다」도 반박에 같이 걸린다. report-template.md 14는 bug confirmed에 고치지 않은 원본·합법 입력·실제 실행 증거를 요구한다 | 「재현된 반례는 번역이 틀려도 원본이 그 명세를 어긴다는 사실이다(명세가 의도와 맞으면 버그). 증명은 명세와 번역(Flight는 의미구조도)이 맞는 만큼만 말한다」 |
| 93행 B12 인용 둘, Flight 검증 가정의 사람 검토 | 맞음 | 블로그 부록 "A proof is airtight, but only within its own world", "The most rigorous semantics will still have gaps"; Flight 절 "time-consuming human review of verification assumptions" | 없음 |
| 94행 힙이 있는 증명은 아직, 분리 논리·시제 논리는 다루지 않음 | 맞음 | main.tex 2402, 2406–2407 | 없음 |
| 95행 과제·하네스·채점 프로그램은 공개, 모델은 Muse Wonder | 맞음 | main.tex 1330–1331 "lhl-harness, the minimal harness that we release with the project"; arXiv 초록 쪽 comments(벤치마크와 평가 스크립트를 GitHub에 연결) | 없음 |
| 95행 「LICENSE 첫 줄은 ML 모델의 평가 등에 쓰지 말라고 적는다」 | 부풀림 | 세 LICENSE 1행 "Codebase is not intended for use to train, fine-tune, distill, evaluate, or otherwise develop ML models." — 금지가 아니라 「의도하지 않음」 | 「… 쓰도록 의도하지 않았다고 적는다」 |
| 96행 「연구진이 밝힌 다음 과제(힙이 있는 증명, …)」 | 부풀림 | main.tex 2402 "our results say nothing yet about proofs with a heap"는 한계로 적은 말이고 다음 과제로 밝힌 말이 없다(170은 확장 일반을 "good reasons to consider extensions"라고만 함). 순수 의미구조로 시작해 사람과 LLM이 함께 키움(2402–2403), 공동체 참여(2408–2409)는 맞음 | 힙은 8절 범위 줄(94행)에만 두고, 맺음의 다음 과제는 2402–2403·2408–2409(와 1380 "We keep longer experiments for later")로 |
| 근거표 그림 1 줄(뼈대 102행) | 범위 빠짐 | 위 지적 첫째·둘째. 근거표 출처 칸에 Flight·Cert 정리 꼴과 Flight 의미구조의 출처가 없다 | FLIGHT.md 33–41·51, CERT.md 73–74, 블로그 Flight 절, main.tex 193을 더한다 |
| 그림 1 「의미구조 정의(LHL: big-step, 추론 규칙 39개)」 | 맞음 | main.tex 679 "39 constructors, one per rule" | 낱말(작은 것) |
| 그림 1 「hoare · wp · vcgen ≡ Holds (Lean으로 증명)」 | 맞음 | main.tex 1187–1194 | 없음 |
| 그림 1 Flight 줄 「언어별 의미구조(컴파일러·인터프리터로 테스트)」와 범례 「신뢰함(Lean 안에 적혀 사람이 읽음)」 | 범위 빠짐 | 위 지적 둘째 | 위 지적 둘째 |
| 근거표 표 1 줄: 15칸(vcgen/hoare/wp/opsem 순) | 맞음 | Textbook 5회 80.7/62.7/62.7/57.8(main.tex 1413–1414), 25회 96.4/95.2/94.0/89.2(1411–1412); SVD 11회 76.0/76.0/74.0/56.0(1567–1569), 25회 85.0/89.0/90.0/78.0(1566–1567); CLIB 50회 65.1/64.2/65.1/58.5(1724–1726) | 없음 |
| 표 1 주: 다시 센 방식, 성립 60개만이면 25회 95·93·92·85%, CLIB는 성립만·100회 허용·50회 분석, 같은 보고서·같은 모델 | 맞음 | main.tex 1369–1372, 1412–1413, 1377–1381, 1330 | SVD 불성립 20개(빠진 것) |
| 근거표 그림 2 줄: 판정 칸 여섯, ●/○ 표시, 코드 줄 | 맞음 | 실행 `transfer_fixed\Verify.lean` 27–28, `transfer_fixed_spec2\Verify.lean` 67–71; 세 REPORT; SpecGap.lean(다시 돌림). 근거표의 「CPython 3.12.10」은 확인하지 않음 | 없음 |
| 그림 2 「컴파일 6/25」, 「5/25」 | 맞음 | 실행 `transfer_fixed\REPORT.md`·`LEDGER.md`(6회), `transfer_fixed_spec2\LEDGER.md`(5회, 그중 1회 오류) | 표기(작은 것) |
| 110행 「141개 파일(학술 75 …)」, 「학술 47개 파일이 이 꼴」 | 틀림 | 02_terms_ko.md 3행 「145개 파일」, 1.1절 학술 79, 7.3절 「한글(English)」 학술 51 | 지금 판의 숫자로 |
| 121행 「깊은 임베딩(지어낸 말)」 | 틀림 | 02_terms_ko.md 2.13절 표 「깊은 임베딩」 6회·학술 1개 파일(영어 병기 1), 2.14절 「얕은 임베딩」 학술 1(같은 절 머리 줄의 「0건」과 표가 노트 안에서 어긋남) | 버린 까닭을 「학술 1개 파일뿐」으로. 영어를 두는 결정은 그대로 둘 수 있다 |
| 120행 「큰 보폭·큰 걸음(0)」 | 틀림 | 02_terms_ko.md 2.9절 「큰 보폭」 학술 2개 파일(한 강의). 「큰 걸음」은 후보에 없다 | 「큰 보폭(학술 2, 한 저자)」 |
| 117행 「루프 불변자(1회차 가안, 학술 파일이 더 적음)」 | 틀림 | 02_terms_ko.md 2.6절 「루프 불변식」 학술 1, 「루프 불변자」 학술 1로 같다. 노트의 까닭은 invariant가 학술에서 「불변식」으로 가장 많이 쓰인다는 것(학술 3) | 까닭만 바꾼다(고른 말은 그대로) |
| 114–139행 학술 파일 수 | 틀림 | 02_terms_ko.md 0절 표: 정형 검증 13(뼈대 12), 호어 논리 4(뼈대 3; 「호어 논리」 꼴만은 학술 1, 「Hoare 논리」 3, 2.1절), 증명 보조기 6(5), 기호 실행 6(5), 건전성 7(6; 「건전성」 꼴만 2, 3.3절), 완전성 학술 5(6; 3.4절 표, 0절 표는 0), 인터프리터 4(3), 명세 19(18) | 지금 판의 숫자로. 고른 말은 바뀌지 않는다(호어 논리는 작은 것) |
| 125행 「명제, 전체 12, 정리 문장(0)」 | 확인 못함 | 02_terms_ko.md에 「명제」 항목이 없고 위키 예문 한 줄(901행)뿐이다 | 개수의 출처를 적거나 말뭉치에서 다시 센다 |
| 133행 「신뢰하지 않는(untrusted)」 학술 1 | 맞음 | 02_terms_ko.md 3.2절 「신뢰하지 않는」 학술 1 | 권장 꼴과 다름(작은 것) |
| 160행 그림·표 쪽당 0.65개 | 맞음 | 03_format_notes 197행 | 없음 |
| 165행 gcCoarse 1.25배 | 맞음 | 사실표 T16(main.tex 2304–2320): 2.75M/2.2M = 1.25 | 없음 |
| 166행 0.33·0.41·0.09~0.19 | 맞음 | main.tex 1891(Textbook만이면 0.09–0.17, 1506) | 없음 |

## 빠진 것

- [x] 테스트와 명세 ①은 서로 다른 것을 잡는다. 아무 일도 하지 않는 함수는 tests.json의 시험 1(`[5, 0], 0, 1, 3` → 기대 `[2, 3]`)과 시험 2(`[4, 6, 1], 2, 0, 1` → 기대 `[5, 6, 0]`)에서 틀리고 시험 3만 맞힌다(손으로 따짐, 실행하지 않음). 버그가 있는 판은 반대로 시험 셋을 다 통과하고 명세 ①로 반박된다. 6절 「보장하는 것과 아닌 것」(82행)에 한 구절이면, 결론 셋째 문장이 「증명이 쓸모없었다」로 읽히지 않고 8절이 인용하는 블로그 부록의 "What proof changes is not whether but where testing must look."(사실표 B12)과 바로 이어진다.
- [x] 스킬 쪽의 명세 안전장치와 이번에 그것이 지나친 자리. BREEZE.md 75("rejects a plausible wrong output"), spec-patterns.md 17("that second part is commonly omitted" — 접속항 하나를 빠뜨리는 일을 흔한 실수로 적음), 44·52. 명세 ① 실행은 이 점검을 했고 통과했다(실행 `transfer\LEDGER.md` 25, `transfer_fixed\LEDGER.md` 26: `[2, 0]`·`[5, 3]`·`[5, 6, 1]` 거부). 명세 ② 실행은 「아무것도 옮기지 않은」 출력 `[5, 0]`의 거부를 더했다(`transfer_fixed_spec2\LEDGER.md` 29). 6절 명세 문단과 위 지적 셋째에 쓴다.
- [x] 갈래마다 명세를 누가 정하는가. breeze는 에이전트의 읽기를 기록하고 flight·cert는 사람이 승인하고 고정한다(SKILL.md 52; FLIGHT.md 158 "STOP for approval"; CERT.md 30 "STOP for human approval and pinning"). cert에는 non-vacuity 관문(안전 짝 정리, 호출에 닿아 돌아오는 증인, 정의역 덮기)도 있다(CERT.md 42–46). 5절 Breeze·Cert 줄에 한 구절씩이면 6절의 명세 빈틈이 「breeze 갈래에서 일어날 수 있는 일」로 자리를 잡는다.
- [x] 기계어 수준 사례에도 의미구조를 만들어 테스트로 맞춘 곳이 있다. Anthropic은 "Claude-generated (and heavily tested)" 의미구조 위에서 증명했고(01_trend_notes F.2 1020), MIT는 Sail RISC-V 모델과 그 Lean 추출에서 버그를 하나씩 찾았으며(1019, 사실표 L5), DeepMind의 신뢰하는 약 2만 6천 줄은 독립 검증이 남은 일로 적혀 있다(1021, 1024). 7절의 축(86행)이 「기계어 수준은 번역과 컴파일러 대신 명령어 집합의 의미구조를 신뢰한다」로만 끝나면, Flight와 같은 물음(만든 의미구조를 무엇으로 믿나)이 기계어 수준에도 있다는 것이 빠진다. 위 지적 둘째와 같은 축이다.
- [x] CLIB에서는 시간·토큰으로 세면 네 방법이 모든 예산에서 서로 10%p 안이다(main.tex 1728 "In time and in tokens, the four methods stay within ten points of each other at every budget."). 결론 둘째 문장은 「검사 횟수」로 적어 맞지만, 4절 2번의 「시간·토큰으로 세어도 같은 모양」(Textbook 1417–1419, SVD 1569–1570)이 CLIB로 번지면 틀린다.
- [x] SVD-100의 값에는 불성립 20개가 들어 있고(main.tex 1229, 1235–1237) 보고서 본문은 결과를 방법별로 성립·불성립으로 나누지 않는다(1563–1570). 표 1 주가 Textbook의 불성립 23개만 적으면 SVD의 12.0%p도 성립 과제의 차이로 읽힌다. 주에 「SVD-100도 불성립 20개를 포함하며, 방법별 내역은 보고서 본문에 없음」을 넣는다.
- [x] Textbook 성립 60개만 보면 최종 차이는 10%p다(95 대 85, main.tex 1412–1413). 근거 줄(12행)의 7.2%p는 불성립 23개를 넣은 값이라, 본문에 「7.2%p」를 쓰면 표 1 주의 95·93·92·85와 함께 읽히게 둔다.
- [x] 보고서는 "The whole project is made available to everyone, and it is easy to change the harness and the model."라고 쓴다(main.tex 189–190). 8절 「다시 돌려 보기」(95행)는 LICENSE 1행만 적는데, 다른 모델로 다시 돌리려는 독자에게는 이 문장과 LICENSE 1행이 함께 필요하다(둘이 어긋나 보인다는 것은 이 글의 해석으로).

## 작은 것

- [x] 분량: 출처 괄호를 빼고 센 뼈대 글이 3절 1,609자(예산 1,000), 4절 1,619자(750), 5절 1,207자(450), 6절 1,482자(700), 합계 약 8,200자(예산 4,800)다. 메모에 지시 문구가 섞여 있어 본문 길이와 같지는 않지만 4·5·6절은 두 배를 넘는다. 쪽 미리보기에서 그림 둘이 약 0.55쪽, 표 1이 약 0.12쪽을 쓴다. 글 실행 전에 덜어낼 차례를 정해 둔다: 4절 5·6번은 표 1 주와 한 구절로, 5절 Project J는 두 문장으로, 6절 「방법」 문단(78행)은 그림 2 아래 한 문장으로, 7절 「공통 지적」은 둘로.
- [x] 「과제당 한 번」(10행, 근거표 5행) → 「과제·방법마다 한 번」(main.tex 1330). 4절(54행)은 이미 그렇게 썼다.
- [x] 3절 wp 「모든 실행이 결함 없이 Q를 만족하며 끝난다」(48행) → 「끝나면 Q를 만족한다」. 원문(923–926)도 "ends in an exit"라고 쓰지만 wp는 `Holds`(safe partial correctness, 632)와 동치라 종료를 말하지 않는다. 바로 앞 46행의 `Holds` 설명과 어긋나 보인다.
- [x] 3절 「큰 걸음 판단」(46행, 사실표 T20)은 뼈대 용어 표가 버린 말이다 → 「big-step 판단」.
- [x] 그림 1의 「추론 규칙 39개」: 원문에는 맞지만(679 "one per rule"), 3절이 FPCC를 「고정된 추론 규칙 … 으로 적히지 않는」(43행)이라 옮기고 용어 노트도 「추론 규칙」을 호어 규칙의 말로 두어(02_terms_ko 0절), 독자에게는 「LHL은 추론 규칙 39개를 신뢰한다」로 겹쳐 읽힌다. 그림은 뼈대 102행·사실표 T5처럼 「생성자 39개」(또는 「규칙 39개」)로, 43행의 "hard-coded reasoning rules"는 「고정된 증명 규칙」으로.
- [x] 그림 1 맨 위 칸의 파란 점선 테두리는 범례에 없는 조합이다(파랑 = 신뢰하지 않음, 회색 점선 = Lean 밖). 「실제 코드」·「정리」의 흰 칸도 범례에 없다.
- [x] 그림 2 「컴파일 6/25」·「5/25」는 「25개 중 6개」나 표 1의 「검사 25회」와 같은 단위로 읽힐 수 있다 → 「Lean 컴파일 6회(예산 25)」. 6절 78행이 두 예산의 규약이 다르다고 적으므로 그림도 그 말을 따른다.
- [x] 6절 「근사 기록에도 적지 않았다」(79행): 빠뜨린 것은 근사가 아니라 명세의 선택이고, 적을 자리는 LEDGER.md의 명세(Spec) 표다(BREEZE.md 75 "Write down choices the informal spec leaves open", 사실표 E11) → 「LEDGER.md의 명세 표에도 적지 않았다」.
- [x] 6절 「breeze는 `Holds`를 증명하며 동치 정리를 불러 쓰고」(78행): 세 실행이 닫는 정리는 동치 정리가 든 모듈의 건전성 쪽 `holds_of_specs`다(스킬 `breeze\lean\LHL\WP\WPSoundAndComplete.lean` 266) → 「동치 정리가 든 모듈을 불러 그 건전성 쪽 정리로 닫고」.
- [x] 5절 Project J·Z(70–71행)를 「연구진에 따르면」으로 받는데, 이 숫자와 사례는 블로그에만 있고 기술 보고서에는 없다(보고서는 이름 없이 "uncovering serious bugs on the way", main.tex 174–176). 7행의 규칙대로 「O'Hearn 등[1]에 따르면」으로. 같은 줄의 「언어 무관, 몇 분」은 블로그가 아니라 README 9의 말이다([3]).
- [x] 5절 Flight(71행) 「numerous」 옆에 「some high severity」도 같이 옮긴다(블로그).
- [x] 4절 62행 「이 글의 판단」 옆에 보고서가 같은 값을 "close success rates"로 읽는다는 것(main.tex 2376)을 둔다.
- [x] 1절 35행 「메타가 새로 한 것」은 새로움에 대한 판단이다. 7절(90행)처럼 「처음」을 피한다면 「이 연구가 한 것」으로 쓰거나 이 글의 판단으로 적는다.
- [x] 용어 표 「호어 논리」(115행): 머리(110행)의 「학술 파일 수로 고른다」를 그대로 쓰면 「Hoare 논리」(학술 3)가 「호어 논리」(학술 1)보다 많다(02_terms_ko 2.1절). 노트의 권장(호어 논리, 호어 트리플과 짝)을 따른다는 까닭을 표에 적는다.
- [x] 「신뢰하지 않는(untrusted)」(133행): 용어 노트 3.2절의 권장은 「신뢰할 수 없는(untrusted)」, 이름표는 「비신뢰」이고, 「신뢰하지 않는」 1건은 사람끼리 믿지 않는다는 다른 뜻이다. 뼈대의 까닭(FPCC의 untrusted는 「믿을 수 없다」가 아니라 「기대지 않는다」)은 맞으니, 용례가 다른 뜻 하나뿐이라는 것을 표에 적고 처음에 영어를 붙인다.
- [x] 「결함」은 말뭉치에서 defect 뜻이고(02_terms_ko 0절 bug 줄), 사실표 E9·E17도 버그 뜻으로 「결함」을 쓴다. 뼈대(143행)는 결함 = fault로 갈랐으니 글 실행 때 E9·E17을 옮기면서 「버그」로 바꾼다.
- [x] 02_terms_ko.md에 없는 말: 생성자, 귀납 술어, 판단, 유도, 동치, 궤적, 술어 변환자, 신뢰 모델, 기계 검사, 갈래, 근사 기록, 채점 프로그램, 규칙 위반 제출, 에이전트 스킬. 「일반어」로 적은 것도 글을 쓰기 전에 말뭉치 용례를 본다(이 점검은 말뭉치를 열지 않았다).
- [x] 사실표 E1의 줄 번호 `transfer.py 16–19`는 실제로 15–18이다(뼈대 104행은 맞음).
