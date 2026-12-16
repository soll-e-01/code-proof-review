# code-proof-review

메타 Code Proof 의 Leanified Hoare Logic 리뷰와 code-proof 스킬 예시

이 저장소에는 메타가 2026-12-14 에 낸 블로그 「Code Proof For Everybody」와 기술 보고서 「Leanified Hoare Logic」(arXiv 2612.19763), 공개 저장소 셋을 읽고 만든 세 가지가 있다. 리뷰 논문, code-proof 스킬을 직접 실행한 예시, 그리고 이 둘을 자세히 풀어 쓴 문서다. 처음 여는 독자는 `paper/` 의 리뷰 논문을 먼저 읽고, 이어서 [docs/README.md](docs/README.md) 의 문서 목록에서 필요한 문서를 고르면 된다. 예시만 볼 때는 [docs/09-example-transfer.md](docs/09-example-transfer.md) 부터 읽는다.

## 구성

표 R-1. 이 저장소에 있는 것

| 무엇 | 어디 | 내용 |
|---|---|---|
| 리뷰 논문 | `paper/` | LHL 의 구조와 실험, code-proof 스킬의 세 갈래, 예시를 정리한 글(docx, 본문 3쪽, 참고문헌 1쪽) |
| 스킬 예시 | `examples/transfer/` | 직접 작성한 `transfer` 함수에 Breeze 를 세 번 실행한 결과와 명세 점검 |
| 문서 | `docs/` | LHL 언어·증명 방법·채점·실험, 스킬의 세 갈래, 예시 설명, 관련 연구, 윈도우에서의 실행(문서 12개와 용어집) |
| 메타 저장소 복사본 | `vendor/` | `leanified-hoare-logic`, `proofcert`, `code-proof`(수정하지 않음) |
| 도구 | `tools/` | 윈도우 실행 도구, 용어 대조, 그림, 워드 문서 생성 |

## 예시 결과

예시는 이 저장소에서 직접 작성한 `transfer` 함수 두 개에 스킬의 Breeze 갈래를 세 번 실행하고, 그 명세를 일반 Lean 파일로 한 번 더 점검한 것이다. 버그는 알고 넣었다. 세 실행의 판정은 스킬의 검사 스크립트가 Lean 커널을 불러 냈다.

표 R-2. 예시 실행과 판정

| 실행 | 대상 | 명세 | 검사기 판정 | 결과 |
|---|---|---|---|---|
| `transfer` | 버그가 있는 함수 | 명세 ①(docstring 문장 2·3) | `PASS transfer_not_ok (wp refutation)` | `bug confirmed`: `transfer([5, 0], 0, 0, 3)` → `[8, 0]`, 원본 파이썬에서 재현 |
| `transfer_fixed` | 수정한 함수 | 명세 ① | `PASS transfer_ok (wp proof)` | `no bug found in the encoding` |
| `transfer_fixed_spec2` | 수정한 함수 | 명세 ②(문장 1~3) | `PASS transfer_ok (wp proof)` | `no bug found in the encoding` |
| `spec_check/SpecGap.lean` | 아무 일도 하지 않는 함수 | 명세 ①·② | 일반 Lean 파일의 정리 `noop_meets_spec1`, `noop_fails_spec2` | 명세 ①은 만족, 명세 ②는 반박 |

명세 ①은 docstring 의 문장 2·3 만 담아, 아무 일도 하지 않는 함수도 이 명세를 만족한다. 문장 1 까지 담은 명세 ②와 이 빈틈을 찾은 과정은 [docs/10-spec-gap.md](docs/10-spec-gap.md) 에 있다.

## 폴더 구조

```text
code-proof-review/
├── README.md
├── .claude/skills/code-proof/   설치한 스킬(vendor/code-proof 에서 복사)
├── docs/                 문서 12개, 용어집, 그림(images/)
├── paper/                리뷰 논문(docx)과 작업 기록
├── examples/
│   └── transfer/         예시: 함수 2개, 테스트, Breeze 실행 3개, 명세 점검
├── tools/                breeze_win.py, term_check.py, figures.py, docs_figures.py, paper_build.ps1
├── vendor/               메타 저장소 3개의 복사본(수정하지 않음)
├── research/             조사 노트(사실 출처, 동향, 용어, 양식)
├── corpus/               용어 대조용 한국어 말뭉치
├── _downloads/           기술 보고서 LaTeX 원본
├── _작업/                docs 작성에 쓴 개요와 지시문
└── 진행기록.md            작업 기록
```

## 다시 실행하기

아래 명령은 2026-12-17 에 윈도우 PC 에서 실행해 확인한 것이다. 설치와 자세한 차례는 [docs/12-windows.md](docs/12-windows.md) 에 있다. 리눅스와 macOS 에서는 `tools/breeze_win.py` 대신 스킬의 `breeze_check.py` 와 `breeze_replay.py` 를 그대로 쓴다.

테스트는 `examples/transfer/` 에서 실행한다. 두 함수 모두 `3 of 3 passed` 가 나온다.

```sh
python run_tests.py transfer
python run_tests.py transfer_fixed
```

검사는 저장소 뿌리에서 실행한다. Lean 을 설치할 때 PATH 를 바꾸지 않았다. 그래서 먼저 elan 의 `bin` 을 PATH 에 추가한다(아래 첫 줄은 현재 세션에만 적용되고, PowerShell 에서는 그 대신 `$env:Path = "$env:USERPROFILE\.elan\bin;$env:Path"`). 추가하지 않으면 `lake` 를 찾지 못해 멈춘다. 약 1분 뒤 `breeze-check: PASS transfer_not_ok (wp refutation)` 이 나온다.

```sh
export PATH="$HOME/.elan/bin:$PATH"
python -I -X utf8 tools/breeze_win.py check examples/transfer/.code-proof/breeze/transfer/Verify.lean
```

재현은 반례를 원본 파이썬 코드에서 다시 실행한다. `breeze-replay: REPRODUCED` 가 나온다.

```sh
python -I -X utf8 tools/breeze_win.py replay examples/transfer/.code-proof/breeze/transfer
```

## 출처와 라이선스

이 저장소가 읽은 자료는 다음과 같다.

- 메타 블로그 「Code Proof For Everybody」(2026-12-14): https://research.meta.ai/blog/code-proof-for-everybody
- 기술 보고서 「Leanified Hoare Logic」(arXiv 2612.19763 v1, CC BY 4.0): https://arxiv.org/abs/2612.19763
- 메타 저장소 셋(`vendor/` 의 복사본): https://github.com/facebookresearch/leanified-hoare-logic, https://github.com/facebookresearch/proofcert, https://github.com/facebookresearch/code-proof

메타 저장소 셋의 복사본은 각 저장소의 LICENSE 를 따른다. 라이선스는 Apache License 2.0 이고, proofcert 가운데 CompCert 3.17 에서 온 파일은 LGPL-2.1 이상이다. 세 LICENSE 의 첫 줄은 이 코드베이스가 ML 모델의 학습·평가 등에 쓰이도록 의도한 것이 아니라고 적는다. 이 저장소는 스킬로 코드를 점검하는 데만 쓴다. 메타 블로그는 짧게만 인용한다.
