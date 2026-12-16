# 시연: `transfer` 예시를 단계별로 다시 검사하기

이 문서는 `시연/` 폴더의 시연 스크립트가 무엇을 실행하고 무엇을 보여 주는지 설명한다. 시연은 Breeze 를 새로 실행하지 않는다. 이미 끝난 실행 셋(`examples/transfer/.code-proof/breeze/`)의 판정을 그 자리에서 다시 검사하고, 검사 스크립트가 받지 않는 증명 네 가지를 보여 준다. 예시 파일은 수정하지 않는다. 실행 결과에 대한 설명은 [09-example-transfer.md](09-example-transfer.md), 명세 점검은 [10-spec-gap.md](10-spec-gap.md) 에 있다.

## 실행

윈도우에서는 `시연\시연_시작.cmd` 를 실행한다. 이 파일은 elan 의 `bin` 을 PATH 에 추가하고, Windows Terminal 이 있으면 최대화한 창에서 시연 스크립트를 연다. 화면마다 Enter 를 누르면 다음 단계로 넘어간다. 저장소 뿌리에서 직접 실행할 수도 있다.

```sh
python -I -X utf8 시연/demo.py           # 단계마다 Enter
python -I -X utf8 시연/demo.py --auto    # 멈추지 않고 끝까지
```

윈도우에서 필요한 환경은 [12-windows.md](12-windows.md) 와 같다(Lean 4.35.0, 스킬 설치와 `lake build`).

macOS 에서는 처음 한 번 저장소 뿌리에서 `bash 시연/맥_설치.sh` 를 실행한다. 이 스크립트는 파이썬 3.11 이상이 있는지 보고, 서브모듈을 받고, elan 이 없으면 elan 의 설치 스크립트로 설치하고, 스킬을 `.claude/skills/code-proof/` 로 복사한 뒤 `lake build` 를 실행한다. Lean 툴체인을 처음 받을 때 디스크 약 3.3GB 가 필요하다. 마지막에 시연을 `--auto` 로 한 번 실행해 출력의 마지막 8줄을 보여 준다. 그다음부터는 Finder 에서 `시연/시연_시작.command` 를 두 번 누르거나 터미널에서 `python3 -I -X utf8 시연/demo.py` 를 실행한다. macOS 에서는 `tools/breeze_win.py` 를 쓰지 않고 스킬의 `breeze_check.py` 와 `breeze_replay.py` 를 그대로 실행하므로, 표 13-1 의 `breeze_win.py check`·`replay` 자리에 이 두 스크립트가 들어간다. 저장소는 `git clone` 으로 받는다. GitHub 에서 받는 ZIP 파일에는 서브모듈이 들어 있지 않다.

첫 화면이 뜰 때 Lean 검사 넷이 뒤에서 차례로 시작하고, 각 단계는 해당 검사가 끝나기를 기다렸다가 출력을 보여 준다.

## 단계

표 13-1. 시연 단계와 실행하는 명령

| 단계 | 실행하는 것 | 예상 출력 |
|---|---|---|
| 1 코드와 테스트 | `python run_tests.py transfer` | `transfer.py: 3 of 3 passed` |
| 2 명세와 인코딩 | 실행 없음. `Verify.lean` 의 `spec` 과 `transfer` 를 보여 준다 | — |
| 3 버그가 있는 함수 | `breeze_win.py check` (실행 `transfer`) | `breeze-check: PASS transfer_not_ok (wp refutation)` |
| 4 원본에서 재현 | `breeze_win.py replay` (실행 `transfer`) | `breeze-replay: REPRODUCED` |
| 5 수정한 함수 | `run_tests.py transfer_fixed`, `breeze_win.py check` (실행 `transfer_fixed`) | `3 of 3 passed`, `breeze-check: PASS transfer_ok (wp proof)` |
| 6 명세 점검 | `run_tests.py transfer_noop`, `lake env lean SpecGap.lean` | `1 of 3 passed`, `#print axioms` 세 줄 |
| 7 받지 않는 증명 | 임시 폴더에서 고친 `Verify.lean` 네 개에 `breeze_win.py check` | `FAIL form` 둘, `FAIL frozen`, `FAIL compile` |

마지막 화면은 세 함수의 결과를 한 표로 보여 준다. 그리고 커널이 보지 않는 두 가지, 곧 인코딩이 원본과 같은 일을 하는지와 명세가 의도를 다 담았는지를 이 예시에서 원본과의 대조(입력 108개), 반례 재현, 명세 점검으로 확인했다고 적는다.

## 검사 스크립트가 받지 않는 증명

스킬의 검사 스크립트 `breeze_check.py` 는 형식(form), 고정(frozen), 컴파일(compile), 감사(audit)의 차례로 검사한다. 형식은 파일에 `sorry`·`axiom` 같은 낱말이 없는지 보고, 고정은 import·인코딩·명세의 해시가 `LEDGER.md` 에 기록한 값과 같은지 본다. 컴파일은 파일을 임시 폴더에 복사해 `lake env lean` 으로 컴파일하고, 감사는 정리의 꼴이 `Holds spec prog` 또는 그 부정인지와 정리가 쓰는 공리가 `propext`, `Classical.choice`, `Quot.sound` 뿐인지 본다. 7단계는 임시 폴더에 `Verify.lean` 을 복사해 고친 네 파일로 앞의 세 관문을 하나씩 보여 준다.

그림 13-1. 검사 스크립트의 관문과 7단계의 네 경우

```mermaid
flowchart LR
  F["형식<br/>금지 낱말"] --> Z["고정<br/>LEDGER.md 의 해시"] --> C["컴파일<br/>lake env lean"] --> A["감사<br/>정리의 꼴, 공리"] --> P(["PASS"])
  s1(["sorry 로 비운 증명"]) -.-> F
  s2(["더한 axiom"]) -.-> F
  s3(["바꾼 명세"]) -.-> Z
  s4(["맞지 않는 증명"]) -.-> C
```

표 13-2. 고친 내용과 검사 결과

| 고친 내용 | 걸린 관문 | 출력 |
|---|---|---|
| 증명을 `sorry` 로 비우고 `transfer_ok` 를 주장 | 형식 | ``FAIL form: `sorry` is not allowed in the file`` |
| `axiom trust_me : Holds spec prog` 를 더해 `transfer_ok` 를 주장 | 형식 | ``FAIL form: `axiom` is not allowed in the file`` |
| 명세의 후조건에서 원소의 합이 그대로라는 조건을 지움 | 고정 | `FAIL frozen: hash 9b4cb08f724c of the imports, encoding and spec differs from the last recorded 30ca40ce02be` |
| 수정한 함수의 `Verify.lean` 에서 인코딩만 버그가 있는 함수의 것으로 바꾸고 새로 고정(증명은 그대로) | 컴파일 | `FAIL compile (Verify.lean): 1 error(s)`, 첫 오류 `CheckedRun.lean:165:4: error: Type mismatch` |

마지막 경우는 해시를 새로 계산해 `LEDGER.md` 에 적었으므로 형식과 고정 관문을 통과한다. 수정한 함수에서 통과한 증명이 여기서 실패하는 이유는 인코딩이 바뀐 것뿐이다. 수정한 함수의 테스트 확인 가운데 같은 계좌로 옮기는 줄(`example : result [5, 0] 0 0 3 = some [5, 0] := by decide`)은 버그가 있는 함수에서 성립하지 않으므로 이 파일에서 지웠다.

## 걸린 시간

표 13-3. 리허설에서 Lean 검사에 걸린 시간(2026-12-17 06:26, 이 저장소를 만든 윈도우 PC)

| 검사 | 걸린 시간 |
|---|---|
| 버그가 있는 함수 | 48초 |
| 수정한 함수 | 42초 |
| 명세 점검(`SpecGap.lean`) | 8초 |
| 맞지 않는 증명 | 10초 |

네 검사는 한 번에 하나씩 차례로 실행하므로, 첫 화면부터 마지막 검사가 끝날 때까지 약 2분이 걸린다. 형식과 고정 관문에서 걸리는 세 경우는 Lean 을 실행하지 않아 바로 끝난다.

## 기록과 미리 실행한 결과

- 실행할 때마다 화면과 명령 출력이 `시연/실행기록/<시각>/` 에 남는다. 이 폴더는 저장소에 두지 않는다.
- 실시간 실행이 예상과 다르게 끝나면 시연 스크립트는 그렇다고 밝히고 `시연/저장된_결과/` 의 출력을 이어서 보여 준다. 이 폴더는 위 리허설의 출력이고, 임시 폴더 경로는 `<임시 폴더>` 로 바꿨다.
- 발표할 때의 순서와 예상 질문은 `시연/시연순서.md` 에 있다.

## 출처

- `시연/demo.py`, `시연/시연_시작.cmd`(윈도우), `시연/시연_시작.command`·`시연/맥_설치.sh`(macOS), `시연/저장된_결과/기록.txt`
- [breeze_check.py](https://github.com/facebookresearch/code-proof/blob/cfc4616452dbd273e2a14286441f40b89d174c9f/skills/code-proof/breeze/bin/breeze_check.py): 머리 주석(검사 관문의 차례)
- 실행 셋의 `REPORT.md`: `examples/transfer/.code-proof/breeze/*/REPORT.md`
