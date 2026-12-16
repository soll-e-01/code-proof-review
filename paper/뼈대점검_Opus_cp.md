# 뼈대 점검 — 새 Opus(cp)

- 뼈대를 만들지 않은 눈으로 봄(12-17 새벽). 연 것: `paper/`의 뼈대·근거표·사실표·사실대조, `main.tex`(줄 번호), README·BREEZE.md·report-template.md, `examples/transfer/`(원본·시험, 두 실행 폴더의 REPORT·LEDGER·INPUT·Verify.lean·difftest, 파일 수정 시각), `examples/shipped-recheck.md`, `tools/breeze_win.py` 머리말, `research/01`(C.8, C.9.3, D.1–D.3, D.10, E.1–E.3, F, 연표), `research/03`(3·4·8·9절), `진행기록.md`. `뼈대점검_Fable_cp.md`는 열지 않음.
- 블로그는 WebFetch 세 번. 작은 모델이 읽고 짧은 인용만 줌, 사본 없음. 아래 블로그 인용은 그 인용이다.
- 다시 센 것: difftest 두 판 모두 108/108 일치, 버그판 `post FAILS` 38개와 src==dst·amount>0인 38개가 같은 집합. 보고서 `data/*.csv`는 문서보안이 걸려 있어 열지 않음(풀지 않음).

## 결론이나 구성이 바뀌는 지적

- [x] **결론 첫 문장의 범위.** 「믿어야 할 것을 커널과 의미구조, 명세로 좁혔다」는 LHL 언어로 쓴 프로그램에서만 맞다. 보고서가 「The results hold for programs once translated into our language: the fidelity of the translation is not part of what the kernel checks」(main.tex 2404–2405)라고 쓴다. 지금 결론은 셋으로 좁혔다고 한 뒤 둘째 문장에서 번역을 「남는 일」로 다시 꺼내 앞뒤가 어긋난다. 안: 「LHL 언어로 쓴 프로그램에서는 믿어야 할 것을 커널과 의미구조, 명세로 좁혔다. 실제 코드에는 번역이 하나 더 붙는다.」 채점기는 결론에 넣지 않아도 되지만 3절과 그림 1에는 넣는다. 주어진 문장과 같은지, 공리 셋만 썼는지, sorry가 없는지는 커널이 아니라 채점기가 본다(790–798, README 102, BREEZE.md 104).
- [x] **결론 둘째 문장에 실험 범위를 붙인다.** 실험은 힙 없는 언어에서 명세를 미리 준 과제로(768–790), 모델 하나·과제당 한 번(1330) 돌렸다. 연구진도 「preliminary」라 한다(189). 안: 「힙 없는 언어에서 명세를 준 예비 실험(모델 하나, 과제당 한 번)에서 증명 방법은 최종 성공률보다 속도를 바꿨고 …」. 보고서 결론은 같은 자리에 순서도 적는다: 「opsem … is last on all three, while hoare, wp and vcgen are within five points」(2376–2379). 이 순서는 4절에 둔다(opsem은 세 곳 모두 6.6~12.0%p 뒤).
- [x] **요약·6절·그림 2가 말하는 바를 바꾼다.**
  - (가) 결함은 우리가 일부러 넣었고 고친 판이 먼저 있었다. `transfer.py`·`transfer_fixed.py`·`tests.json`의 수정 시각이 23:12:44–47로 붙어 있고, 버그판 `Verify.lean`은 23:13:45다. 버그판 REPORT의 고침 절도 이미 있던 `transfer_fixed.py`를 가리킨다(transfer/REPORT.md 32). 명세와 반박도 한자리에서 썼다(transfer/LEDGER.md 46). 요약의 「결함을 반례로 찾고」는 스킬이 모르던 결함을 찾은 것처럼 읽힌다. 「넣어 둔 결함이 시험 3개는 통과하지만 반례로는 드러난다」로 쓴다.
  - (나) 고친 판의 증명은 docstring 문장 1(「Move `amount` from account `src` to account `dst`」)을 담지 않은 명세에 대한 것이다. post는 합계 보존과 음수 없음뿐이다(Verify.lean 57–59). LEDGER의 Spec 표도 문장 2·3만 다루고, 문장 1을 뺐다는 기록이 없다. 그래서 아무것도 하지 않는 `transfer`도 이 명세를 만족한다(명세를 읽고 판단함, 돌려 보지는 않음). 결론 둘째 문장(명세가 의도를 담았는지)을 우리 예로 직접 보이는 자리다. 뼈대의 「합계 보존을 명세에 넣지 않았다면 …」(근거 줄 없음)을 이것으로 바꾼다.
- [x] **그림 1 오른쪽 칸의 짜임.** 지금 그림은 「LHL 의미구조 + 커널 밖 번역 칸 셋」이라 세 갈래가 모두 LHL로 옮기는 것처럼 보인다. LHL로 바로 옮기는 것은 Breeze뿐이다. Cert는 CompCert `Csem`의 Lean 이식을 믿고, Flight는 LLM이 만들고 컴파일러로 시험한 언어별 의미구조를 믿는다(main.tex 192–193, README 9–11·108–110). 갈래마다 「무엇을 믿나」를 따로 적고, 믿는 쪽에 채점기(검사 스크립트)를 더한다. 근거표의 「메타 공개물이 밝힌 구조를 그대로 옮김」은 지금 그림대로라면 맞지 않는다.

## 근거 대조

| 뼈대의 곳 | 판정 | 근거 | 고칠 것 |
|---|---|---|---|
| 1절 「정형 검증은 모든 입력에 대해 보장」 | 범위 빠짐 | 블로그 첫 그림 캡션 「proves a property for all inputs in scope」, main.tex 119–121 | 「명세가 정한 범위의 모든 입력에 대해 한 성질을」 |
| 1절 seL4 20인년·CompCert 6인년(L3) | 맞음 | 01 D.3, F.3 | 2차 인용 표시는 그대로 |
| 2절 「LHL의 wp는 이름만 같고」(T6) | 셈 | main.tex 921–926 「σ ∈ WP⟦c⟧Q … safe and ends in an exit that satisfies Q」, 1033–1038(Iris의 WP 변형이라 함), 초록 126–127 「weakest preconditions」 | c를 돌려 Q에 닿는 상태라는 뜻은 같다. 다른 점은 둘이다. 술어 변환으로 계산하지 않고 구체 상태 하나에서 규칙을 거꾸로 밟는 유도(기호 실행)로 쓴다. 종료를 요구하지 않는다. 「이름만 같고」를 뺀다 |
| 2절 「커널을 통과하면 정리는 성립」 | 맞음 | 01 F.1(L9 「not that it is the theorem you meant」) | 「적힌 문장 그대로」를 붙이면 결론과 이어진다 |
| 3절 신뢰 모델(T1) | 맞음 | 156–168 | - |
| 3절 언어·결함·표현(T2, T3, T5) | 맞음 | 170, 198–217, 251–257, 658, 679, 699 | (작음) 정수는 무한 정밀도(200–203). SVD의 「wrap 없음」과 예시의 2^63 넘는 입력을 읽는 데 필요 |
| 3절 Holds·반박·네 방법(T4, T20, T6, T21) | 맞음 | 626–636, 682–694, 800–820, 921–937, 1089–1163 | - |
| 3절 동치 정리(T19) | 범위 빠짐 | 1188–1201 | 「동치」는 건전성과 상대적 완전성(불변식·계약을 정확히 줄 때)이다. 이 정리는 에이전트에게 주지 않았고 채점기가 불러오기를 막았다(주면 모든 방법이 opsem이 됨). 비교가 뜻을 갖는 까닭이라 한 줄 |
| 4절 설정(T7, T27) | 맞음 | 1322–1337, 126, 189 | 「검사 호출」의 뜻을 표 1 앞에 둔다: Lean 검사기를 부른 수, 한 시도가 진단을 읽고 고쳐 다시 냄(refine@k, 1359–1368). 사실표에 줄 없음 |
| 4절 벤치마크 셋(T8, T10, T12, T25) | 맞음 | 1209–1211, 1228–1237, 1264–1278, 1301–1308 | - |
| 표 1 값(T9, T11, T13) | 맞음 | 1410–1415, 1565–1569, 1724–1726 | - |
| 표 1 주(T24, T26) | 범위 빠짐 | 1369–1372, 1377–1381, 1391–1393, 1406–1408 | CLIB 50회 값도 100회 실행에서 다시 센 값이다. 50회에서 자른 까닭(vcgen 구현이 그 뒤 시간 초과가 많음)을 붙인다. Textbook 값에는 네 방법이 다 푼 불성립 23개(곡선을 27.7%p 올림)가 들어 있고 CLIB에는 불성립이 없다 |
| 읽을 것 1(T8) | 맞음 | 1405–1408 | - |
| 읽을 것 2 「예산이 작을 때 vcgen이 앞선다」(T9, T22, T13) | 범위 빠짐 | 1876–1879 | SVD에서는 11회에 vcgen이 hoare와 같다(76.0%). 표 1에 SVD 11회 열이 있어 지금 문장과 표가 어긋나 보인다. 「Textbook·CLIB에서는 앞서고 SVD에서는 가장 좋은 방법과 같다」 |
| 읽을 것 3 「7·12·7%p 이내」(T14) | 셈 | 1410–1412, 1875–1882 | Textbook은 96.4−89.2=7.2%p라 표 1 숫자와 바로 어긋난다. 「약 7·12·7%p(7.2·12.0·6.6)」. 같은 문단의 「opsem은 세 곳 모두 마지막, 나머지 셋은 5%p 안」(1880–1882)을 더한다. 사실표에 줄 없음 |
| 읽을 것 4 「opsem 토큰이 가장 많음」(T14) | 범위 빠짐 | 1655–1658, 1884–1886, 1388–1393(T28) | SVD는 「13개 이상인 네 범주에서」. 비용은 네 방법이 모두 푼 72·73·55개로만 견줬다는 것(T28)을 붙인다 |
| 읽을 것 4 vcgen과 Lean(T15, T23) | 맞음 | 1504–1506, 1810–1814, 1887–1891, 2396–2397 | (작음) 0.09~0.19는 Textbook(0.09~0.17)과 CLIB(0.11~0.19)를 합친 보고서의 범위 |
| 읽을 것 5 부정 4건(T9) | 범위 빠짐 | 1415–1416, 790–798 | 분모를 적는다: Textbook에서 네 방법 합쳐 332회 시도 중 통과 못 한 21건(실패 17, 부정 4). 잡은 것은 커널이 아니라 채점기 |
| 읽을 것 5 호어 규칙·「surprise」(T17, T23) | 맞음 | 2389–2391 | 관찰이고 횟수는 없다 |
| 4절 뺀 것: 동시성(T16) | 범위 빠짐 | 189, 755–758, 1893–1899 | 수치를 빼는 판단은 맞다. 다만 보고서가 동시성 절을 두고 머리에 「seems to be more pronounced for concurrent programs」를 둔다는 것은 한 문장 남긴다(빠진 것의 「동시성」) |
| 5절 Breeze(C1, B6) | 범위 빠짐 | 블로그 Breeze 절 「Project J was being created by an agent producing programs by hillclimbing against testing objectives」, 「coarse nature of purely vibed formalizations」 | 버그 수백 개는 에이전트가 테스트 목표에 맞춰 만들던 코드에서 나왔다. 사실표 B6에 없음 |
| 5절 Flight(C2, B5) | 범위 빠짐 | README 17 「bootstrapped examples, not complete language specs」, 블로그 「Flight covers 14 programming languages」, 「slice of ~62k LOC」 | 「15개 언어」에 「완전한 명세가 아닌 예시 의미구조(블로그는 14개)」를, 6.2만 줄에 「Project Z의 일부」를 붙인다 |
| 5절 Cert·Apache(C3, B3, B4) | 범위 빠짐 | 블로그 「holds for every input in scope」, 「sequential C programs only」 | 「패치를 증명」 대신 증명한 성질(결과 경로가 별칭 디렉터리 뒤에 `.`·`..` 조각 없는 접미사가 붙은 꼴)과 「순차 C만」을 적는다 |
| 5절 「공통」(C4) | 범위 빠짐 | README 13 | C4는 breeze·flight에 대한 말이다. Cert는 C3의 신뢰 기반(Csem 이식, libc 명세, C 프런트엔드, 정리 문장, SafeC 수정) 위에서 성립 |
| 6절 지은 함수(E1) | 범위 빠짐 | transfer.py 3–4, 파일 수정 시각, transfer/REPORT.md 32, transfer/LEDGER.md 46 | 결함을 일부러 넣었고 고친 판이 먼저 있었다(결론·구성 셋째 줄) |
| 6절 시험(E2, E9)·낱말(C9)·보장 범위(C4) | 맞음 | tests.json 2–4, README 5·13, BREEZE.md 5 | - |
| 6절 「스킬 절차를 따라」(E10) | 범위 빠짐 | transfer/LEDGER.md 33·46, transfer/REPORT.md 40, BREEZE.md 77·87·98 | E6을 붙인다. 버그판은 고정 해시를 첫 컴파일 뒤에 떴고 맞대기를 고정 뒤에 돌렸다. 고친 판은 Lean으로 반박을 먼저 해 보지 않았다 |
| 6절 명세 문장 | 근거 없음 | transfer.py 11–13, Verify.lean 49–59(원문과는 같음) | 사실표에 E 줄을 하나 더 둔다. 문장 1이 명세에 없다는 것도 같은 줄에 |
| 6절 반례·재현(E3) | 셈 | transfer/REPORT.md 10, INPUT.md 7–8 | 「원본 파이썬에서」 → 「원본과 sha256이 같은 사본으로」 |
| 6절 맞대기 108개·위반 38개(E4) | 맞음 | difftest의 lean.out·native.out(다시 셈) | - |
| 6절 고친 판 PASS·6/25회(E5) | 맞음 | transfer_fixed/REPORT.md 1·23·27·29 | 판정은 스킬의 이름 그대로 「인코딩에서 버그를 찾지 못함」. 「증명」만 쓰지 않는다(C9) |
| 6절 「합계 보존을 넣지 않았다면 걸리지 않았다」 | 근거 없음 | 사실표 줄·실행 없음. E3으로 말할 수 있는 것은 반례 `[8, 0]`에 음수가 없다는 것까지 | 지우고 결론·구성 셋째 줄 (나)로 바꾼다 |
| 6절 윈도우 감싸기(E7) | 맞음 | tools/breeze_win.py 1–29 | E8(딸린 예시 다섯이 원래 판정과 같음)을 여기서 「감싸기가 판정을 바꾸지 않았다」는 근거로 쓴다 |
| 7절 뿌리(L1–L3) | 맞음 | 01 A.1–A.6 | - |
| 7절 vericoding 82·44·27%(L4) | 범위 빠짐 | 01 C.8.1(2025-09), C.9.3, C.8.3(2026-05, Lean 명세 423개에 95.0%, K=50), C.3.4(최대 96.2%), C.2.6(94%), F.1 | 2025년 값을 「벤치마크 수준」으로 두면 2026-12 독자에게 낡은 그림이 되고 노트의 종합과 어긋난다. 노트의 종합은 셋이다: 함수 단위는 2026년에 거의 다 풀림, 시스템 단위는 높지만 닫히지 않음, 의도에 맞는 풀이는 드묾(VerifyThisBench 42개). 2026년 상태로 바꾸거나 날짜를 앞에 둔다 |
| 7절 MIT·Anthropic·AWS·부정 사례(L5, L6, L8, L11) | 맞음 | 01 D.1, D.2, D.9, F.2 | - |
| 7절 DeepMind(L7) | 범위 빠짐 | 01 D.3 「Discrepancy」 | 「보고서 기준」을 붙인다(공개 자료는 약 600만·2만 8천 줄) |
| 7절 명세 지적(L7, L9, L10) | 맞음 | 01 F.1, C.3.4 | 「벤치마크」에 이름(CLEVER, Lean)을 댄다 |
| 7절 메타의 자리(L12) | 근거 없음 | L12는 스킬 형식만 받친다. 「방법만 바꾼 비교」의 근거는 main.tex 1326–1329 | 사실표에 1326–1329 줄을 더한다. 「처음」으로 읽히지 않게 쓴다(노트에 그런 근거 없음). 신뢰 위치의 대비를 더한다(빠진 것의 「신뢰 위치」) |
| 8절 한계 줄(T18, T7, T27, T10, T25, B5·B6) | 맞음 | 2400–2409, 1330, 189, 1237, 1305–1308 | 4절과 겹침(아래) |
| 8절 「C·Rust 원본 재현은 못 돌렸다」(E8) | 범위 빠짐 | examples/shipped-recheck.md 17 | E8은 스킬에 딸린 예시 다섯의 이야기다. 우리 예시(파이썬)는 재현을 돌렸다. 여기 두면 우리 예시가 재현되지 않은 것으로 읽힌다. 6절로 옮긴다 |
| 8절 맺음의 다음 과제(T23) | 맞음 | 2399–2403 | - |
| 근거표 그림 1 | 범위 빠짐 | main.tex 192–193·790–798, README 9–13·102 | 결론·구성 넷째 줄 |
| 근거표 표 1 | 범위 빠짐 | 1369–1372, 1377–1381, 1391–1393 | 「조건이 같은가」 칸에 적는다: 다시 센 값(T24·T26), CLIB만 턴·시간 한도가 다름(400턴/5,400초, T28), Textbook·SVD에만 불성립 과제가 있음 |
| 근거표 그림 2 | 범위 빠짐 | 파일 수정 시각, transfer/LEDGER.md 46, BREEZE.md 22 | 「일부러 넣은 결함」과 절차 순서 어긋남(E6)을 적는다. 결함을 찾아가는 흐름처럼 그리지 않는다. 검사기 출력의 「(wp refutation)」을 옮기면 wp 방법으로 반박한 것처럼 읽힌다. 반박은 인터프리터 실행이다 |

- [x] 사실표에 더할 줄(뼈대가 기대는데 줄이 없는 것): opsem이 세 곳 모두 마지막이고 나머지 셋은 5%p 안(main.tex 1880–1882, 2376–2379). 「검사 호출」의 뜻(1359–1368). 채점기 검사(790–798). 방법만 바꿈(1326–1329). 과제에 명세가 주어짐(768–790). 우리 명세 문장과 문장 1 빠짐(transfer.py 9–13, Verify.lean 49–59). 블로그 Breeze 절의 Project J 출처. 블로그의 한계 문장 셋(빠진 것의 「메타 스스로 적은 한계」).
- [x] 8절(약 430자)에 항목이 아홉 개이고, 그중 넷(모델 하나·표본 하나, preliminary, SVD, CLIB)은 4절과 겹친다. 실험 조건은 4절에 두고, 8절은 번역·명세·힙과 동시성·다시 돌려 보기의 제약으로 줄인다.
- [x] 머리의 저자 꼴 「O'Hearn 등[1]」은 블로그에만 맞다. 3·4절 숫자는 기술 보고서에서 오므로 「Pichardie 등[2]」(main.tex 112–114 첫 저자)나 「연구진은」으로 쓴다.
- [x] CLIB 20회의 방법별 값은 보고서 본문에 vcgen 48.1%와 나머지의 범위(34.0~41.5%)만 있고, `data/clib-checks-cdf.csv`는 문서보안이 걸려 있다. 표 1에 CLIB 20회 열을 만들지 말고 본문의 범위 표기를 그대로 쓴다.

## 빠진 것

- [x] **[4절] 실험이 재는 것과 재지 않는 것.** 과제 파일에 프로그램·명세·정리 둘이 들어 있고, 에이전트는 어느 쪽이 참인지 골라 증명한다(main.tex 768–790). 명세 쓰기는 재지 않는다. 결론의 「명세가 의도를 담았는지」로 잇는 한 줄.
- [x] **[7절·8절] 신뢰 위치의 대비.** 2026년 대형 사례는 기계어에서 증명해 소스와 컴파일러를 믿지 않는다. DeepMind 「The Rust source and compiler are not trusted, because the proofs are about the binary」(01 F.2·D.3), MIT 「the build toolchain is outside the TCB」(D.1), Anthropic RISC-V 바이너리(D.2). 대신 ISA 의미구조를 믿고 시험으로 확인했다(MIT 적합성 시험 77개, Anthropic 우분투 부팅, F.2). LHL·breeze·flight는 소스 수준 번역을 믿는다. 「메타의 자리」와 8절 「번역」의 맥락이 된다.
- [x] **[5절·8절] 메타 스스로 적은 한계.** 블로그 Flight 절 「there remains time-consuming human review of verification assumptions, which can be project specific」, 부록 「Proofs, Tests, and Vibes」의 「it ties together an idealized program and an idealized intent」와 「The most rigorous semantics will still have gaps」. 결론 둘째 문장을 남의 말(L7·L9)만이 아니라 메타의 말로도 받친다. 사실표에 B 줄이 없다.
- [x] **[5절] Project J의 출처.** 테스트 목표에 맞춰 hillclimbing하던 에이전트가 만든 코드에서 Breeze가 첫 회차에 버그 수백 개를 찾았다. 코딩 에이전트가 낸 고침은 사람이 검토했고, 「We frequently found that the fixes introduced further bugs」(블로그 Breeze 절). 「시험을 통과한 코드의 결함」이라는 1절·6절 줄기와 바로 이어진다.
- [x] **[3절] 방법이 왜 속도를 바꾸나.** 「The agent rebuilds by hand what a logic or a generator does for it」(main.tex 1883–1884), 「part of the reasoning is done symbolically, up front, by the generator」(2386–2387). 팩토리얼 한 증명에서 hoare는 모르는 단언 둘레에 치환이 쌓이고 wp는 상태가 구체로 남는다(1027–1038). 결론이 「방법은 속도를 바꿨다」인데 뼈대에는 까닭이 없다. 3절에 두 문장.
- [x] **[3절] 왜 deep embedding인가.** shallow(예: Aeneas)는 번역기가 신뢰 기반에 들어가고, deep은 의미구조를 한 번 적어 두면 번역기가 구문만 낸다(731–753). 연구진도 LHL처럼 작은 언어에서는 이 차이가 아직 드러나지 않는다고 쓴다(755–756). 결론의 「번역」이 설계에서 어디에 놓이는지 보여 준다. Aeneas 경로의 2026년 사례는 Microsoft SymCrypt(01 D.10).
- [x] **[3절이나 8절] 동시성.** 보고서는 LHL을 순차 일관성 동시성과 rely-guarantee로 넓힌 절을 두고(1893–1899, 755–758), 머리에서 이점이 동시성에서 더 커 보인다(「seems」, 189)고 쓴다. breeze에도 `sc` 의미구조(LHLConc)가 있다(BREEZE.md 20, README 108). 수치는 빼고 「있다, 조건이 달라 싣지 않는다」 한 문장.
- [x] **[8절] 밖에서 다시 돌려 보기의 제약.** 실험 모델 Muse Wonder는 메타 모델이다(공개 여부는 사실표에 없음, 확인 필요). 세 저장소 LICENSE 첫 줄은 ML 모델을 「evaluate」하는 데 쓰지 말라 하고(L13), 보고서는 「it is easy to change the harness and the model」이라며 참여를 청한다(189–190). 둘의 관계를 묻는 code-proof issue #4는 답이 없다(01 E.1). 학계 독자에게는 이 비교를 다른 모델로 다시 돌릴 수 있느냐가 걸린다.
- [x] **[7절] Lean 안의 가까운 도구와 이름 겹침.** Lean 4 코어의 `vcgen`(옛 `mvcgen`, Hoare 트리플을 검증 조건으로 나눔, 「experimental」)을 노트가 LHL의 가장 가까운 짝으로 꼽는다(01 E.3). LHL의 vcgen 방법과 이름이 같아 독자가 헷갈릴 수 있다. 한 마디.
- [x] **[4절] 비용의 크기.** Textbook 가장 큰 프로그램의 평균 토큰은 opsem 181k·vcgen 101k(1503–1504)이고, CLIB 함수 하나는 평균 337k~365k(1806–1808)이다. 지금은 상대 비교만 있다. 표 1 주나 4절 한 줄.
