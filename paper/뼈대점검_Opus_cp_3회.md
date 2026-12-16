연 것: 뼈대_cp.md·근거표_cp.md·사실표_cp.md·참고문헌_cp.md·figures(k01·k02·표1_성공률.txt), main.tex(`_downloads\arxiv-2612.19763\x\main.tex`, 108–220·620–1425·1490–1580·1640–1665·1715–1730·1800–1895·2290–2417줄), `vendor\code-proof\README.md`(아래 README.md)·LICENSE 셋, 스킬 `.claude\skills\code-proof\`의 SKILL.md·breeze/BREEZE.md·breeze/references/spec-patterns.md·bin/breeze_check.py 일부·flight/FLIGHT.md·cert/CERT.md, LHL docs/METHODS.md 80–100, `examples\transfer\` 전부(세 실행 `.code-proof\breeze\<실행>\`의 INPUT·LEDGER·REPORT·Verify.lean, spec_check, 아래 `transfer/…` 꼴로 씀), research 00·01(D.1–D.3, F)·02·03 일부, 블로그 https://research.meta.ai/blog/code-proof-for-everybody (짧은 인용·있고 없음만).

연 것(다시 돌림): `python run_tests.py`(3 of 3), `run_tests.py transfer_fixed`(3 of 3), `PYTHONPATH=spec_check … transfer_noop`(1 of 3, 테스트 1·2 FAIL), `lake env lean …\SpecGap.lean`(Lean 4.35.0, 종료 0, `#print axioms` 세 줄 모두 [propext, Quot.sound]), 용어 표본 약 25개를 `term_check.load()`로 파일 단위·띄어쓰기 무시로 셈.

하지 않은 것: `뼈대점검_*`·`사실대조_cp.md`·`진행기록.md`·모든 PDF·`data\*.csv`는 열지 않음(MIT·Anthropic·DeepMind는 research 노트로만 대조), arXiv 초록 페이지 대신 main.tex 초록을 봄, `breeze_check.py` 다시 돌리기와 3쪽 분량 재기는 하지 않음, git·외부 게시 없음.

## 결론이나 구성이 바뀌는 지적

- [x] **고친 판의 증명이 108개 입력의 「일치」를 모든 입력으로 넓혔다는 말은 틀림**(요약 「고친 판의 증명은 108개 입력의 일치를 모든 입력으로 넓혔지만」, 6절 고친 판 「증명은 이를 P를 만족하는 모든 입력…으로 넓힌다」의 「이를」이 일치까지 받음, 버린 것 181의 대안 「고친 판의 증명이 넓힌 범위」). 증명이 모든 입력으로 넓힌 것은 「인코딩이 명세를 지킨다」뿐이고, 원본과 인코딩이 같다는 것은 여전히 108개 입력의 대조와 기록 파일의 논증이다. 근거: SKILL.md:16 「comparisons against native execution back that link up but never amount to proof of it」, BREEZE.md:5 「The link between encoding and source rests on argued evidence — it is not itself a Lean theorem」, transfer_fixed/REPORT.md:1 「no bug found in the encoding」·:3 「it does not certify the Python source」. 결론 넷째 문장(번역이 맞는지는 커널 밖)과 같은 글 안에서 부딪힌다. 고칠 것: 요약과 6절에서 「증명: 인코딩이 P를 만족하는 모든 입력에서 명세를 지킴」과 「원본과의 일치: 108개 입력과 기록 파일의 논증까지」를 가르고, 판정 이름(인코딩에서 버그를 찾지 못함)을 그대로 옮긴다. 6절이 보일 것 둘 가운데 하나가 이 구절이므로 6절이 보일 것을 다시 정한다.
- [x] **예시를 누가 어떤 순서로 지었는지가 출처와 다르고, 결론 다섯째 문장 끝 「테스트 3개는 … 버그는 놓쳤다」(요약의 「그 함수는 테스트가 잡음」도)는 예를 지은 방식에서 나온 결과다.** 6절 「사람이 준 것은 함수와 요청이고」는 E10 「예시 함수와 docstring 명세도 이 프로젝트에서 같은 에이전트가 지었다」와 틀리고, INPUT.md도 Breeze 1단계에서 에이전트가 쓴다(BREEZE.md:56–60). 그 INPUT.md가 이미 같은 계좌를 짚었다(transfer/INPUT.md:49 「This run reads sentence 3 as a promise for every input sentence 2 admits, `src == dst` included」). 버그는 알고 넣었고(transfer_fixed_spec2/INPUT.md:9 「The defect of `transfer.py` was put there on purpose」) 같은 계좌 테스트는 금액 0인 `[7], 0, 0, 0` 하나뿐이다(examples/transfer/tests.json). 반박은 108개 대조보다 먼저 명세와 한 번에 썼다(transfer/LEDGER.md:46 「written in one sitting and compiled together (compile 1)」, :33 「The comparison ran after the freeze」, Verify.lean 마지막 수정 23:13:45·difftest 파일 23:24–23:25). 그래서 6절 「견주는 단계에서 이미 38개가 후조건을 어겼고」와 버린 것 181 「반례는 증명 전에 입력을 돌린 단계에서 이미 나왔다」는 순서가 거꾸로다. 또 아무 일도 하지 않는 함수는 서로 다른 두 계좌로 돈을 옮기는 테스트면 어느 것이든 잡는다(테스트 1·2). 고칠 것: 결론 다섯째 문장에 「함수·docstring·테스트·버그를 같은 에이전트가 지은 예」라는 단서를 넣거나 테스트와의 대비를 6절로 내리고, 결론에는 지어 만들지 않은 결과(에이전트가 쓴 명세 ①이 문장 1을 빠뜨리고도 스킬의 명세 점검을 통과해 아무 일도 하지 않는 함수도 만족함)를 둔다. 6절의 「사람이 준 것」, 「이미」의 순서, 버린 것 181의 까닭을 사실대로 고친다.
- [x] **결론 셋째 문장의 까닭을 원문보다 좁게 읽었다**(4절 읽을 것 4 「이 놀람과 따로」, 버린 것 183 「원문의 까닭은 놀람이나 성공률이 아니라」). 원문은 main.tex:2399 「Semantic proofs also apply immediately, when symbolic techniques are not to hand」로 바로 앞 문단의 :2389 「a surprise to us was how well pure semantic reasoning fares」에 「also」로 잇고, :2403 「the human and the LLM improve it together」는 :2391–2395(「co-design with humans」, 이 연구의 vcgen을 「optimizations that we carried out together with an LLM」으로 얻음)를 받는다. 곧 의미구조 증명으로 시작하는 까닭은 「실험에서 예상보다 잘 버팀」과 「기호적 기법이 없는 곳(검증 조건 생성이 덜 발달한 영역)에서도 바로 쓸 수 있음」 둘이고, 「함께 키움」은 기호적 기법을 LLM과 함께 만들어 더한다는 뜻이다. 고칠 것: 셋째 문장의 까닭에 첫째 다리를 되살려 둘째 문장(실험 결과)과 잇고, 4절 4번의 「따로」를 고치고 「함께 키움」의 뜻을 한 구절로 밝히며, 버린 것 183은 지우거나 까닭을 고친다.

## 근거 대조

| 뼈대의 곳 | 판정 | 근거(파일:줄 또는 URL과 짧은 인용) | 고칠 것 |
|---|---|---|---|
| 결론 1(FPCC를 호어 논리에, 커널·채점 프로그램·의미구조·명제만 신뢰) | 맞음 | main.tex:170 「an instantiation of the FPCC framework using … Hoare's Logic」, :160–161 「trusts a small proof checker and that semantics, and no verifier」, :165–168 「untrusted helpers … the kernel … checks everything」, :1163 생성기 건전성, :791–798 채점 | 원문 165–168의 신뢰 대상은 커널과 의미구조뿐이라, 채점 프로그램·명제를 넣은 것은 이 글의 정리라고 3절에서 한 번 밝힘 |
| 결론 2(6.6~12.0%p, 적은 횟수에서 차이가 크고 vcgen이 앞서거나 같음) | 맞음 | 표1_성공률.txt 다시 셈: 최종 차이 7.2·12.0·6.6, 적은 횟수 22.9·20.0·14.1(CLIB 20회 48.1−34.0); main.tex:1875–1879 「ahead at small budgets on Textbook … and on CLIB …, and level with the best on SVD」 | 적은 횟수 값의 가정은 4절 읽을 것 2 행, 시제품 단서는 빠진 것 |
| 결론 3(까닭) | 범위 빠짐 | main.tex:2399 「also apply immediately」, :2389, :2391–2395 | 결론·구성 셋째 |
| 결론 4(번역·의미구조·명세가 커널 밖, Flight 의미구조는 LLM이 만들고 적합성 시험으로) | 맞음 | main.tex:2404–2405 「the fidelity of the translation is not part of what the kernel checks」, :193 「by using an LLM to generate the semantics」; 블로그 Flight 절 「We do the semantics-generation using an LLM」, 「check the vibed semantics against a program's runtime by automatically exercising compiler conformance tests」; FLIGHT.md:38 「validated like a compiler」 | 「맞춘다」는 작은 것 |
| 결론 5(Breeze 명세 ①, 명세 점검 통과, 문장 1 빠짐, 테스트 대비) | 범위 빠짐 | 사실은 다시 돌려 맞음: transfer/LEDGER.md:25 틀린 출력 셋 거부, SpecGap `noop_meets_spec1` 공리 줄, 「transfer_noop.py: 1 of 3 passed」, 두 판 3 of 3. 지은 쪽: E10·E17·E9 | 결론·구성 둘째 |
| 요약 「고친 판의 증명은 108개 입력의 일치를 모든 입력으로 넓혔지만」 | 틀림 | SKILL.md:16, transfer_fixed/REPORT.md:3 「it does not certify the Python source」 | 결론·구성 첫째 |
| 1절(문제 설정 T37, 2026년 사례 L5–L7, 출처의 성격, 목적 문장) | 맞음 | main.tex:139–149 「which no amount of testing can do」; research/03_format_notes.md:13 목적 문장 7/8 | 퍼징 구절은 작은 것 |
| 2절(호어 트리플, 명세 ①의 P·Q, 규칙은 의미구조 위의 정리, Floyd·Dijkstra) | 맞음 | L1; examples/transfer/transfer.py:9–13 docstring 문장 2·3; main.tex:1187–1190 soundness | — |
| 3절 첫 문장(작은 명령형 언어, big-step 규칙 39개, 인터프리터) | 맞음 | main.tex:679 39 constructors, :682–696 인터프리터 sound·complete | 「호어 논리 셋」은 작은 것 |
| 3절 FPCC 문단(근거 「T37 152–157」) | 맞음 | main.tex:153 「agents supplying invariants, lemmas and proof scripts」, :156 「For an agent to search for proofs of the right things, we advocate revisiting … FPCC」, :161–164 | T37은 138–151이라 152–157을 담지 않음(156–164는 T38) → 근거를 「T37·T38」로 |
| 3절 신뢰하지 않는 도구(설계 셋, 실험은 LLM뿐) | 맞음 | main.tex:124–125 「the agent is an untrusted helper」, :165–166 「The agent, the static analyses and the solvers are then untrusted helpers」 | — |
| 3절 표현 「번역기는 구문만 내고 … shallow embedding이면 번역기도 신뢰해야 한다」 | 범위 빠짐 | main.tex:748–749 「the translator that remains only has to produce syntax」; 그러나 :2404–2405 번역의 충실도는 커널 밖, :1237 SVD 번역 「not faithful to C」 | deep embedding에서도 번역이 원본과 맞는지는 신뢰 대상이고 줄어드는 것은 범위(구문만)라는 구절을 붙임 |
| 3절 `Holds`·반박 | 맞음 | main.tex:626–636, :682–696 | — |
| 3절 hoare 「호어 논리의 추론 규칙과 절차의 명세를 받고」 | 틀림 | main.tex:918–919 「The agent supplies the loop invariants and the contracts.」; 계약표를 과제가 정하는 것은 CLIB뿐(:1303 「A task fixes the table」), Textbook은 호출 없음(:1209 「no calls」) | 「규칙을 받고, 루프 불변식과 절차의 명세(CLIB은 주어짐)를 대어」; 4절 설정 문장과 맞춤 |
| 3절 wp 「불변식만 손으로 씀」 | 범위 빠짐 | main.tex:932–934 「only abstraction points are the intermediate assertion of wp-seq, the loop invariant and the contracts」; 「the only thing written by hand is the invariant」(:1034–1035)는 호출 없는 factorial 예 | 「불변식(호출이 있으면 절차의 명세도)」 |
| 3절 vcgen 「에이전트는 불변식과 그 검증 조건의 증명을 씀」 | 범위 빠짐 | main.tex:1092–1094 「a loop invariant at every while, an optional cut assertion …, and the procedure contracts」 | 절차의 명세(와 선택적 cut)를 더함 |
| 3절 동치 정리·감춤·「무엇이 참인지는 바꾸지 않는다」 | 맞음 | main.tex:1194–1195 「not what is true」, :1199–1201 「withheld … the grader forbids importing them」 | — |
| 3절 채점 | 맞음 | main.tex:791–798(T30) | — |
| 4절 설정 | 맞음 | T29·T7·T31·T32·T39(main.tex:768–805, 1322–1345, 1359–1369) | — |
| 4절 읽을 것 1 | 맞음 | main.tex:1406–1408 「every method solves all 23 … The methods differ on the 60 positive programs」 | — |
| 4절 읽을 것 2와 표 1 주(적은 횟수 값) | 범위 빠짐 | main.tex:1370–1372 「rebuilt from a run at the largest budget … they assume that the agent would behave the same way if it were told a smaller budget」, :1368 에이전트는 검사 예산을 들음 | 이 가정을 표 주에 한 구절(결론 둘째 문장의 「적은 검사 횟수」가 이 값에 기댐) |
| 4절 읽을 것 3(까닭·비용) | 범위 빠짐 | main.tex:1887–1891 셋째 강조 문장 「The generator moves the work from the agent to Lean」, 「its final proofs are the heaviest for Lean on every benchmark」(Lean/모델 시간 0.33·0.41 대 0.09–0.19); :1885–1886 CLIB 토큰은 서로 8% 안; T36·T23의 까닭은 속도·토큰을 설명하고 최종 성공률을 설명하지 않음 | 까닭을 속도 쪽에 붙이고, 비용 구절에 vcgen은 Lean 쪽이 가장 무겁다는 것을 더함(T15를 docs에서 한 구절만 올림) |
| 4절 읽을 것 4 「이 놀람과 따로」 | 틀림 | main.tex:2399 「Semantic proofs also apply immediately」 | 결론·구성 셋째 |
| 4절 읽을 것 5 | 맞음 | main.tex:2376 「close success rates」, T7 표본 하나 | — |
| 5절 다리(세 길, T40) | 맞음 | main.tex:193 「These ways concern different choices for how to obtain the semantics」 | — |
| 5절 Breeze 첫 문장 | 맞음 | BREEZE.md:5 「a small set of functions」, SKILL.md:52 「Breeze records the agent's reading of the informal spec」 | — |
| 5절 Breeze 「Flight로 올렸는데 Breeze로는 증명되었으나 Flight가 버그를 찾은 경우도 있었다」 | 틀림 | 블로그 Breeze 절 다음 문단 「In our release, we include sample proofs and program-specific semantics cases where Breeze succeeds but Flight still finds a bug」: 공개본에 넣은 예이고 Project J의 일로 적지 않음(사실표 B10도 「공개본에」) | Project J 문장과 떼어 「공개본에 그런 예를 넣었다」로 |
| 5절 Flight 「의미구조는 LLM이 프로그램마다 만들어」 / 그림 1 「언어별 의미구조」 | 범위 빠짐 | 블로그 「Flight generates a semantics "on the fly," for a particular program」; FLIGHT.md:38 「Interpret it with a shared semantics」, :51 「build the semantics and the translator for it, as needed」, README.md:10 「tested against the language's compiler/interpreter」 | 블로그(프로그램마다)와 스킬(언어별로 함께 쓰고 필요하면 늘림)이 다르다는 것을 한 구절로 밝히고 5절과 그림 1의 말을 하나로 |
| 5절 Flight 기계 번역·증명·승인 | 맞음 | FLIGHT.md:35 「A Lean proof settles Model ⊨ Property」, :37 「parses the source with a tool rather than an LLM」, SKILL.md:52 | — |
| 5절 Cert(순차 C, Csem, 승인) | 맞음 | 블로그 Cert 절 「sequential C programs only」, 「We've used ProofCert to verify numerous C functions, including the Apache HTTP patch」; CERT.md:42–46; SKILL.md:52 | — |
| 5절 Apache 문장 | 범위 빠짐 | 블로그 Apache 절 「when the code that processes the request path returns with a match, the result is the alias's configured directory followed by a suffix with no . or .. segments」, 「a specific security property holds for every input in scope, not that the code does everything it was intended to do」 | 「매치로 돌아올 때」라는 조건과 「특정 보안 성질」이라는 범위를 넣음 |
| 6절 「이 글을 위해 … 지었고 버그는 알고 넣었다」 | 맞음 | examples/transfer/transfer.py:3 「a constructed example」, transfer_fixed_spec2/INPUT.md:9 | — |
| 6절 「사람이 준 것은 함수와 요청이고」 | 틀림 | E10; BREEZE.md:56–60(INPUT.md는 에이전트가 1단계에서 씀) | 결론·구성 둘째 |
| 6절 인코딩·명세·증명은 에이전트, 판정은 검사 스크립트가 커널을 불러 냄 | 맞음 | transfer/REPORT.md:48 「agent-written (Claude Opus 5.5 in Claude Code, following the skill's `BREEZE.md`)」 | — |
| 6절 버그판 「견주는 단계에서 이미 38개가 … 반례를 … 정리로 만들어」 | 틀림 | transfer/LEDGER.md:46 「written in one sitting and compiled together (compile 1)」, :33 「The comparison ran after the freeze」; 사실표 E6 | 순서를 「명세·반박을 함께 씀 → 고정 → 108개 대조에서 38개 위반 확인」으로 |
| 6절 버그판 테스트 3개 통과(같은 계좌 테스트의 금액 0) | 맞음 | `python run_tests.py` 「3 of 3 passed」(다시 돌림), tests.json | — |
| 6절 고친 판 「증명은 이를 … 모든 입력으로 넓힌다」 | 틀림 | SKILL.md:16; transfer_fixed/REPORT.md:3 | 결론·구성 첫째 |
| 6절 고친 판 `holds_of_specs`, 4절 과제와 다름 | 맞음 | transfer_fixed/Verify.lean:174 `refine holds_of_specs`; main.tex:1199–1201 | — |
| 6절 명세 ① 문장 2·3만, 명세 점검 통과, 틀린 출력 셋이 모두 합계를 바꿈 | 맞음 | transfer/LEDGER.md:25 「rejects `[2, 0]` (money lost), `[5, 3]` (money created) and `[5, 6, 1]`」, transfer_fixed/LEDGER.md:26 | — |
| 6절 「실행 뒤 이 글의 뼈대를 따로 읽은 검토에서 드러났고」 | 확인 못함 | 사실표에 근거 줄이 없음; transfer_fixed/REPORT.md:40–42 Later note와 spec_check/README.md는 어떻게 드러났는지 적지 않음 | 사실표에 근거를 더하거나 구절을 뺌 |
| 6절 아무 일도 하지 않는 함수가 ① 만족·②로 반박, 고친 판은 ②로 다시 증명 | 맞음 | SpecGap.lean 다시 돌림(종료 0, 세 정리 모두 [propext, Quot.sound]); transfer_fixed/REPORT.md:42 「PASS transfer_ok (wp proof)」 | — |
| 6절 「그 함수는 테스트 3개 가운데 2개에서 틀린다」 | 맞음 | 「transfer_noop.py: 1 of 3 passed」(다시 돌림) | — |
| 6절 「테스트는 명세 ①이 놓친 함수를, 명세 ①은 테스트가 놓친 버그를 잡았다」 | 범위 빠짐 | tests.json(같은 계좌는 금액 0뿐), transfer_fixed_spec2/INPUT.md:9 | 결론·구성 둘째 |
| 6절 가져갈 점검 첫째 「docstring 문장마다 명세의 어느 줄이 담는지 적고」 | 범위 빠짐 | spec-patterns.md:13 「Express each required property as a conjunct and link it to the informal specification」, :17 「that second part is commonly omitted」; BREEZE.md:75 「Tie every conjunct to the informal spec」; 틀린 출력 보기는 spec-patterns.md:44 「off by one, wrong element, unsorted」뿐 | 첫째는 스킬에 이미 있는 규칙이 이 예에서 지켜지지 않았고 기계 점검(C15)이 못 잡았다고 쓰고, 새로 더할 것은 둘째(아무것도 바뀌지 않은 출력)로 |
| 7절 축 「기계어 수준에서 증명해 … 명령어 집합의 의미구조를 신뢰한다」 | 범위 빠짐 | research/01_trend_notes.md:1019 MIT 신뢰 기반 「our model of the RISC-V system (which includes the Sail RISC-V core model, as well as our model of the interconnect with shared memory and peripheral devices)」, :1020 Anthropic 「RISC-V and Linux process semantics」 | 「명령어 집합과 그 둘레(장치·운영체제 호출) 모델」 |
| 7절 「MIT는 적합성 시험 77개로 맞추며 Sail 모델의 버그를 찾았고」 | 부풀림 | 01_trend_notes.md:1019 「Conformance tests ran on QEMU, the JH7110 board and CVA6 (77 test cases). The work found a bug in the Sail model …」: 두 문장이고 시험이 그 버그를 찾았다는 말은 없음(:751도 버그 13개를 셀 뿐) | 두 사실을 따로 쓰거나 1차 자료로 인과를 확인 |
| 7절 Anthropic·Theorem Ubuntu 부팅 | 맞음 | 01_trend_notes.md:1020 「single-stepping through our semantics can boot an Ubuntu userspace on top of a Linux kernel」 | — |
| 7절 「Flight와 같은 물음이 기계어 수준에도 있다는 것은 이 글의 해석」 | 범위 빠짐 | 블로그 Flight 절 「We also prove refinement, function by function, between our C++ embedding in Lean and a semantics … of the compiled ARM64 machine code」 | 메타도 Flight의 C++ 인코딩을 ARM64 기계어 의미구조에 이었음을 근거로 씀(docs로 보낸 refinement를 7절에 한 구절) |
| 7절 공통 지적(L7, L9–L11, T9) | 맞음 | main.tex:1415–1416 「The 21 attempts that do not pass … 4 submissions that the grader flags as cheats」 | 「21건」은 작은 것 |
| 7절 메타의 자리 | 맞음 | T32(main.tex:1322–1337), L12 | — |
| 8절 첫 문단 「증명은 명세와 번역, Flight에서는 의미구조까지」 | 범위 빠짐 | README.md:13 Cert 「Its trusted base is the Lean port of `Csem`, the libc specs, the …」, SKILL.md:18 | Cert도 Lean으로 옮긴 Csem·libc 명세·C 프런트엔드를 신뢰한다는 것을 같은 구절에 |
| 8절 범위·다시 돌려 보기·맺음 | 맞음 | main.tex:2401–2402 「say nothing yet about proofs with a heap」, :189–190, :2407–2409 「We invite the community」; vendor 세 저장소 LICENSE 첫 줄 | 동시성 구절은 빠진 것, Muse Wonder 반복은 작은 것 |
| 그림 1 위(흐름·동치·의미구조 정의) | 맞음 | main.tex:679, :768–805, :1187–1201 | 범례·화살표는 작은 것 |
| 그림 1 아래 갈래 표(열 이름, Breeze·Cert 행) | 맞음 | SKILL.md:12–18, :52; BREEZE.md:5; CERT.md:42–46; README.md:13 | Flight 행은 5절 Flight 행 |
| 그림 2(두 판의 다른 줄, 명세 ② 줄, 3×3 판정) | 맞음 | 세 실행의 REPORT·LEDGER(컴파일 6회·5회, 예산 25), SpecGap·run_tests 다시 돌림 | — |
| 표 1 값과 차이 행 | 맞음 | main.tex:1410–1414, :1566–1568, :1724–1727와 표1_성공률.txt 대조, 차이 22.9·7.2·20.0·12.0·6.6 다시 셈 | — |
| 표 1 주(성립 60이면 95·93·92·85, CLIB 50회까지, SVD 내역 없음) | 맞음 | main.tex:1412–1413 「95, 93, 92 and 85 % of the 60 positive programs」 | 적은 횟수의 가정은 4절 읽을 것 2 행 |

## 사실표 새 줄 대조

| 줄 | 판정 | 근거 | 고칠 것 |
|---|---|---|---|
| B3 | 부풀림 | 블로그 Apache 절 「This proves that a specific security property holds for every input in scope, not that the code does everything it was intended to do.」; 불변식 앞 문장 「consider the normalizer's loop invariant.」, 「Muse Wonder Full model」, CVE-2021-41773 → 2.4.50(CVE-2021-42013) → 2.4.51은 있음 | 「2.4.51 패치가 범위 안의 모든 입력에서 맞다는 증명」을 「특정 보안 성질(매치로 돌아올 때 결과 경로의 꼴)이 범위 안의 모든 입력에서 성립한다는 증명」으로 |
| B13 | 틀림 | 차분 시험 구절만: 블로그에서 「re-using existing differential testing between an operational semantics written in Lean and an interpreter」는 「For Project Z, we separately deployed mutation testing」 뒤 muta-assist(「a tool which pokes at corner cases by re-using existing differential testing」)를 설명하는 말. 나머지 인용(「for a particular program」, 「We do the semantics-generation using an LLM, but we don't stop there」, 「check the vibed semantics against a program's runtime by automatically exercising compiler conformance tests」, 「independent human review」, 「they complement it」)은 있음 | 차분 시험 구절을 Flight의 의미구조 확인 방법에서 떼어 「Project Z에서 따로 쓴 변이 시험 도구 muta-assist」 쪽으로 |
| C4 | 맞음 | README.md:13 「a replayed counterexample proves a real bug, while a proof only holds as far as the encoding (breeze) or tested semantics (flight) matches the real code」, SKILL.md:20 「A native replay counts as confirmation of a defect only if …」 | — |
| C12 | 맞음 | FLIGHT.md:33(Hoare 규칙은 선택), :35, :37, :38, :51; README.md:17 「bootstrapped examples, not complete language specs」 | — |
| C13 | 맞음 | CERT.md:42–46(관문 셋), :70–76·:93–96, SKILL.md:18; 「STOP for human approval and pinning」은 CERT.md:30 | :30은 「## 3. Promotion from flight」(:25) 절 안이므로 cert 일반 규칙의 근거로 SKILL.md:52를 함께 댐 |
| C14 | 맞음 | SKILL.md:52 | — |
| C15 | 맞음 | BREEZE.md:75, spec-patterns.md:17, :44, :52 「it is too permissive」 | — |
| E1 | 맞음 | examples/transfer/transfer.py:3–4 모듈 docstring 「a constructed example, not taken from a real system」, :15–18, transfer_fixed.py:15–16 | — |
| E19 | 맞음 | transfer/LEDGER.md:25, transfer_fixed/LEDGER.md:26, transfer_fixed_spec2/LEDGER.md:29·31 | — |
| E20 | 맞음 | 다시 돌림: transfer_noop 「1 of 3 passed」(테스트 1·2 FAIL), 두 판 3 of 3, CPython 3.12.10 | — |
| L5(더한 문장: 적합성 시험 77개) | 맞음 | 01_trend_notes.md:1019(F.2 「Trusted computing base, and validating machine-generated semantics」 절) 「Conformance tests ran on QEMU, the JH7110 board and CVA6 (77 test cases)」; 1차 PDF는 열지 않음 | 「맞췄다」보다 「돌려 확인했다」가 노트에 가까움 |
| L6(더한 문장: Ubuntu 부팅, 문서 오류 수백 개) | 맞음 | 01_trend_notes.md:766, :1020 | — |
| T40(192–193 인용) | 맞음 | main.tex:193 「These ways concern different choices for how to obtain the semantics of program states and of instructions」(192는 「This paper is a companion …」), :174–176 「uncovering serious bugs on the way」 | — |
| T41(188–190) | 맞음 | main.tex:189–190 「The whole project is made available to everyone, and it is easy to change the harness and the model.」(188은 빈 줄) | — |

## 빠진 것

- [x] vcgen 결과는 시제품 생성기의 것이라는 연구진의 단서: main.tex:2396–2397 「The results on vcgen characterise our implementation of the generator, a prototype whose proofs are heavy for Lean; a more efficient generator could change them.」 결론 둘째 문장(적은 횟수에서 vcgen이 앞서거나 같음)을 읽는 데 필요한데 본문·docs 목록 어디에도 없음 → 4절 읽을 것 2나 3에 한 구절.
- [x] SVD-100 번역이 C와 같지 않다는 것: main.tex:1237 「The translation is not faithful to C: it ignores casts and does not wrap arithmetic.」 4절의 「SV-COMP에서 자동 번역한」만으로는 SVD-100 결과가 C 프로그램에 대한 것으로 읽힌다. 보고서 안에 있는 번역 충실도의 예라 3절 표현 구절과 8절에도 붙는다.
- [x] 동시성에 대한 연구진의 요약: main.tex:189 「this advantage seems to be more pronounced for concurrent programs」. 8절은 「조건이 달라 싣지 않았다」(T16)만 적어 연구진이 기호적 기법의 이점을 동시성에서 더 크게 본다는 것이 빠진다 → 8절 범위 문장에 조건이 다르다는 단서와 함께 한 구절.
- [x] Breeze·Flight가 무엇을 하는 갈래인지: README.md:13 「Breeze and flight primarily find bugs」, BREEZE.md:5 「Breeze hunts for faults in a small set of functions」. 5절 Breeze 소개에 없고 8절에서 C4로만 간접히 나온다 → 5절에 한 구절을 두면 6절 고친 판의 판정 이름(「no bug found in the encoding」)과 결론·구성 첫째가 함께 읽힌다.

## 작은 것

- [x] 3절 첫 문장 「호어 논리 셋」: 원문은 「three logics」(main.tex:1187)이고 wp·vcgen을 호어 논리라 부르지 않음 → 「세 논리」.
- [x] 3절 wp 행: 2절에서 이름만 든 최약 전조건(Dijkstra)과 LHL의 wp(상태 하나에서 출발하는 기호 실행, main.tex:921–926, T6)가 다르다는 것을 한 구절로; 용어 표의 「최약 전조건」과 같은 것으로 읽힐 수 있음.
- [x] 1절 「단위 테스트·퍼징은 고른 입력만 확인한다」: T37(main.tex:147–149)은 테스트 일반만 말하고 퍼징은 입력을 만들어 냄 → 「일부 입력만」, 근거에 블로그 도입 그림(B2)을 더함.
- [x] 4절 벤치마크 「교재 예제 Textbook-83」: main.tex:1209 「83 hand-written programs (… no calls)」 → 「손으로 쓴 작은 프로그램(호출 없음)」.
- [x] 7절 「Textbook에서 통과 못한 21건」: 네 방법의 시도를 합친 수(main.tex:1415 「The 21 attempts that do not pass」) → 「네 방법의 시도 가운데 21건」.
- [x] 8절 「모델은 메타의 Muse Wonder다(T7)」: 4절 설정의 「실험 조건은 여기 한 번만, 8절은 가리키기만」과 어긋남.
- [x] 결론 넷째 문장 「적합성 시험으로 맞춘다」·7절 「시험으로 맞췄다」: 출처는 「check … against」(블로그), 「validated like a compiler」(FLIGHT.md:38)라 「확인한다」가 가깝다; 7절 MIT 인과(근거 대조의 부풀림)와도 엮임.
- [x] 뼈대 3장 그림 1 설명이 그림과 다름: 설명은 「과제(prog · spec …)」, 「의미구조(어디서 얻나)」, 「정리 칸은 흰 칸으로 두고 범례에 「결과」를 더한다」인데 그림은 「명제」, 「신뢰하는 의미구조」, 정리에 칸 없음·범례에 「결과」 없음 → 설명을 그림에 맞춤(근거표_cp.md는 이미 그림과 같음).
- [x] 그림 1 범례: 노란 범례 「신뢰함(커널이 검사하지 않는 정의·명제)」가 「채점 프로그램 / Lean 커널」 칸에도 칠해졌는데 두 프로그램은 정의·명제가 아님 → 범례 말을 「커널이 검사하지 않고 신뢰하는 것」 쪽으로 넓히거나 그 칸을 따로 표시.
- [x] 그림 1 화살표: 「신뢰하지 않는 도구」의 화살표가 「증명」에만 닿음; 반박도 에이전트가 쓴다(T29: 에이전트가 참인 쪽을 골라 증명하고 다른 쪽을 지움) → 화살표를 반박 칸에도.
- [x] 사실표 B5: 「Flight covers 14 programming languages at the moment.」는 블로그의 Breeze 절에 있음 → 출처 칸 「BLOG Flight 절」을 고침(뼈대 5장 「블로그는 14개」의 근거).
- [x] 용어 표의 수 세는 법: `term_check.py --kwic`가 찍는 수는 등장 횟수(term_check.py:99 `len(pat.findall(t))`)라 표의 「학술 파일 수」와 다름. 아래는 파일 단위·띄어쓰기 무시로 셈. 표와 같은 것: 정형 검증 14·형식 검증 2·전조건 4·후조건 3·의미구조 10·의미론 6·기호 실행 7·반례 9·안전성 21.
- [x] 용어 「대규모 언어 모델」: 학술 8개 파일(띄어쓰기 그대로는 7), 표는 6 → 수만 고침(고를 말은 그대로).
- [x] 용어 「경로 탐색(path traversal)」: 학술 3개 파일은 모두 퍼징의 실행 경로 탐색(예: 「더 이상 경로 탐색이 어려운 경우 기호실행을 활용」)이고 path traversal 뜻은 기관 1(KISA의 Apache 공지 「경로 탐색(Path Traversal)」)·보도뿐. 같은 뜻의 학술 용례는 「경로 순회」 1개 파일(「경로 순회(CWE-22)」, 기관 1). 기호 실행을 다루는 이 글에서 「경로 탐색」은 path exploration으로 읽힐 수 있음 → 「경로 순회(path traversal)」와 견줘 다시 정함.
- [x] 용어 「신뢰하지 않는」: 학술 1은 「신뢰하지 않는 서버」로 untrusted와 같은 뜻 → 표의 「1(다른 뜻)」은 까닭이 틀림(고를 말은 그대로).
- [x] 용어 「반박」: 학술 1은 「반박문」(심사 답변), 기관 1은 반론이라 논리의 refutation 뜻 용례는 0 → 표의 「1(기관 1)」에 뜻이 다름을 적음(「반례로 보인다」로 푸는 방침은 그대로).
- [x] 용어 「갈래」: 학술 3은 「두갈래 나무」·「두 갈래로 나뉩니다」의 일반어 → lane 뜻의 학술 용례가 아님을 적음.
- [x] 용어 「규칙 위반 제출」: 모든 갈래 0; 표의 「기관 1」은 「규칙 위반」(「치명적 코딩 규칙 위반율」)뿐이라 다른 뜻임을 적음.
- [x] 용어 「전술」: 위키 1 말고 기관 1(「전술한 바와 같이」)·보도 1(전략 뜻)도 있음 → 뜻이 달라 버리는 결론은 같고 수만 고침.
