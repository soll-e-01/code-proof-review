# 예시: `transfer`

이 문서는 이 저장소에서 code-proof 스킬의 Breeze 갈래를 실행한 결과를 정리한다. 대상은 직접 작성한 `transfer` 함수이고, 내용은 `examples/transfer/` 의 파일과 세 실행의 `REPORT.md`, `LEDGER.md` 에서 가져왔다. 절차에 대한 설명은 [07-breeze.md](07-breeze.md) 에 있다.

## 예시의 구성

`transfer(bal, src, dst, amount)` 는 배열 `bal` 의 원소 `bal[src]` 에서 `amount` 를 빼 `bal[dst]` 에 더하는 함수다. 실제 시스템에서 가져온 코드가 아니고 이 예시를 위해 작성했다. 함수 2개와 docstring, 테스트 3개는 한 에이전트(Claude Code 의 Claude Opus 5.5)가 작성했고 버그도 알고 넣었다. 같은 에이전트가 스킬의 절차에 따라 인코딩, 명세, 증명을 작성했고, 판정은 스킬의 수정하지 않은 `breeze_check.py` 를 거쳐 Lean 4.35.0 커널이 냈다. 이 저장소는 이 예시를 숨은 버그를 찾은 사례가 아니라 절차를 보이는 사례로 읽는다.

`examples/transfer/transfer.py` 8–18행

```python
def transfer(bal, src, dst, amount):
    """Move `amount` from account `src` to account `dst`.

    Requires 0 <= src < len(bal), 0 <= dst < len(bal), 0 <= amount <= bal[src],
    and every balance non-negative.
    Afterwards the sum of all balances is unchanged and no balance is negative.
    """
    new_src = bal[src] - amount
    new_dst = bal[dst] + amount
    bal[src] = new_src
    bal[dst] = new_dst
```

버그가 있는 함수는 두 원소를 먼저 읽고 나중에 쓴다. 수정한 함수는 원소를 하나씩 읽어 바로 쓴다.

`examples/transfer/transfer_fixed.py` 15–16행

```python
    bal[src] = bal[src] - amount
    bal[dst] = bal[dst] + amount
```

`examples/transfer/tests.json` 1–5행

```json
[
  {"call": "transfer([5, 0], 0, 1, 3)", "expected_bal": [2, 3]},
  {"call": "transfer([4, 6, 1], 2, 0, 1)", "expected_bal": [5, 6, 0]},
  {"call": "transfer([7], 0, 0, 0)", "expected_bal": [7]}
]
```

두 함수 모두 테스트 3개를 통과한다. `src` 와 `dst` 가 같은 테스트는 `amount` 가 0 인 것 하나이고, 이 테스트에서는 버그가 나타나지 않는다.

## 실행 셋

![그림 9-1](images/transfer-runs.png)
*그림 9-1. 세 실행과 명세 점검을 시간 순서로 놓은 것, 실행마다 Lean 결과와 원본 쪽 증거, 판정*

그림 9-1 은 12-16 에 버그가 있는 함수와 수정한 함수를 명세 ①로 검사한 두 실행, 12-17 에 명세 ①이 docstring 문장 1 을 뺀 것이 지적된 뒤 추가한 `spec_check/SpecGap.lean` 과 명세 ② 실행을 차례로 나타낸다. 뒤의 둘은 [10-spec-gap.md](10-spec-gap.md) 에서 다룬다.

표 9-1. Breeze 실행 셋의 정리와 판정

| 실행 | 함수 | 명세 | 정리 | 공리 | 컴파일(예산 25) | 판정 |
|---|---|---|---|---|---|---|
| `transfer` | 버그가 있는 함수 | 명세 ① | `transfer_not_ok` | `propext`, `Quot.sound` | 2 | `bug confirmed` |
| `transfer_fixed` | 수정한 함수 | 명세 ① | `transfer_ok` | `propext`, `Classical.choice`, `Quot.sound` | 6 | `no bug found in the encoding` |
| `transfer_fixed_spec2` | 수정한 함수 | 명세 ② | `transfer_ok` | `propext`, `Classical.choice`, `Quot.sound` | 5 | `no bug found in the encoding` |

## 인코딩과 명세 ①

인코딩은 `transfer` 를 전역 배열 `bal` 을 다루는 절차로 작성했다. 소스에 진입점이 없어 `main` 이 전역 변수 `src_in`, `dst_in`, `amount_in` 을 인자로 `transfer` 를 호출하고, `n` 은 `bal` 의 길이다. 파이썬 코드가 두 원소를 읽은 뒤 두 번 쓰는 순서는 그대로 유지했다.

`examples/transfer/.code-proof/breeze/transfer/Verify.lean` 21–39행

```lean
def transfer : Proc where
  params := ["src", "dst", "amount"]
  locals := ["new_src", "new_dst"]
  body :=
    "new_src" ::= A "bal" (V "src") - V "amount" ;;
    "new_dst" ::= A "bal" (V "dst") + V "amount" ;;
    "bal" ⟦V "src"⟧ ::= V "new_src" ;;
    "bal" ⟦V "dst"⟧ ::= V "new_dst"

def main : Proc where
  params := []
  locals := []
  body := CALL "transfer" [G "src_in", G "dst_in", G "amount_in"]

def prog : Program where
  ints := ["n", "src_in", "dst_in", "amount_in"]
  arrays := [("bal", G "n")]
  procs := [("main", main), ("transfer", transfer)]
  main := "main"
```

세 실행의 기록 파일에서 근사 표의 항목은 모두 전조건을 만족하는 범위에서 exact 이고 over, under, divergent 항목은 없다. 명세 ①의 전조건은 docstring 문장 2 이고, 후조건은 문장 3, 곧 원소의 합은 그대로이고 음수인 원소가 없다는 것이다.

`examples/transfer/.code-proof/breeze/transfer/Verify.lean` 49–59행

```lean
def spec : Spec where
  pre := fun σ =>
    0 ≤ σ.gv "n" ∧
    0 ≤ σ.gv "src_in" ∧ σ.gv "src_in" < σ.gv "n" ∧
    0 ≤ σ.gv "dst_in" ∧ σ.gv "dst_in" < σ.gv "n" ∧
    0 ≤ σ.gv "amount_in" ∧
    σ.gv "amount_in" ≤ (σ.arr "bal")[(σ.gv "src_in").toNat]?.getD 0 ∧
    (∀ k, k < (σ.arr "bal").length → 0 ≤ (σ.arr "bal")[k]?.getD 0)
  post := fun σ e =>
    (e.state.arr "bal").sum = (σ.arr "bal").sum ∧
    (∀ k, k < (e.state.arr "bal").length → 0 ≤ (e.state.arr "bal")[k]?.getD 0)
```

## 반례와 재현

버그가 있는 함수의 반박은 `src` 와 `dst` 가 같은 입력 하나를 인터프리터로 실행한다. `bal = [5, 0]`, `src = dst = 0`, `amount = 3` 에서 실행은 `bal = [8, 0]` 으로 끝나 원소의 합은 5 에서 8 로 증가한다.

`examples/transfer/.code-proof/breeze/transfer/Verify.lean` 97–112행

```lean
example : result [5, 0] 0 0 3 = some [8, 0] := by decide

theorem transfer_not_ok : ¬ Holds spec prog := by
  apply not_holds_of_runMain (n := 100) (hs := [])
    (gv := vals [("n", 2), ("src_in", 0), ("dst_in", 0), ("amount_in", 3)])
    (contents := arrs [("bal", [5, 0])])
    (bad := fun e => decide ((e.state.arr "bal").sum ≠ 5))
  · rfl
  · simp only [spec]; decide
  · intro e hb hpost
    have h1 : (e.state.arr "bal").sum ≠ 5 := of_decide_eq_true hb
    have h0 : ((mkEntry prog (vals [("n", 2), ("src_in", 0), ("dst_in", 0), ("amount_in", 3)])
        (arrs [("bal", [5, 0])])).arr "bal").sum = 5 := by decide
    simp only [spec] at hpost
    exact h1 (hpost.1.trans h0)
  · decide
```

검사 스크립트의 결과는 `PASS transfer_not_ok (wp refutation)` 이다. 같은 입력을 실행 폴더의 `transfer.py`(원본과 sha256 이 같음)에서 다시 실행한 출력은 다음과 같다. 반례가 원본에서 재현되어 판정은 `bug confirmed` 다.

`examples/transfer/.code-proof/breeze/transfer/REPORT.md` 10행에 기록된 출력

```text
replay.py: REPRODUCED
transfer([5, 0], 0, 0, 3) leaves bal = [8, 0]: the sum goes from 5 to 8
breeze-replay: REPRODUCED
```

## 원본과 인코딩의 대조

표 9-2. 대조에 쓴 입력 108개

| 입력 묶음 | 수 | 내용 |
|---|---|---|
| 경계 | 65 | 길이 1~3 인 배열 9개에서 `src`·`dst` 쌍 전부, `amount` 는 0·1·`bal[src]` |
| 큰 값 | 3 | 2^63 − 1 이나 2^64 를 쓰는 입력(파이썬 정수는 크기 제한이 없음) |
| 무작위 | 40 | 전조건을 만족하는 입력(길이 1~5, 원소 0~100), `random.Random(0)` |
| 전체 | 108 | 세 실행 모두 일치 108, 불일치 0, 실행 실패 0 |

버그가 있는 함수는 108개 가운데 38개에서 후조건을 위반하고, 그 38개는 정확히 `src` 와 `dst` 가 같고 `amount` 가 0 보다 큰 입력이다. 수정한 함수의 두 실행에서는 108개 모두에서 전조건과 후조건이 성립한다.

버그가 있는 함수의 실행에서는 인코딩, 명세, 점검, 반박을 한 번에 작성해 함께 컴파일한 뒤 해시를 고정했고, 대조는 고정한 뒤에 실행했다. 절차가 정한 순서(명세 뒤, 고정 전)와 다르다는 것은 기록 파일에 적혀 있다. 수정한 함수의 두 실행은 대조, 고정, 증명의 순서를 지켰다.

## 수정한 함수의 증명

수정한 함수의 증명은 본체의 두 대입을 `wp_steps` 로 차례로 처리한 뒤 `holds_of_specs` 로 마친다. 컴파일은 6회였다. 네 번째 컴파일에서는 `omega` 가 `main` 의 전조건에 있는 인덱스 범위 두 개를 풀지 못했다. `↑n.toNat = n` 을 추가한 다섯 번째 컴파일에서도 같은 두 범위에서 실패했다. `omega` 가 이 사실의 `toNat` 과 다른 가정의 `toNat` 을 서로 다르게 해석한 것이 원인이다. 여섯 번째 컴파일에서 `len(bal) = n` 을 `Int` 사실 하나로 두고 기존 가정을 제거해 통과했다. 고정 해시 `361c338c…` 는 증명하기 전에 기록한 값과 증명 뒤의 값이 같다.

명세 ② 실행은 컴파일 5회(오류 1회 포함)였다. 이 실행에서는 Lean 반박을 따로 시도하지 않았고, 108개 입력의 실행에서 위반이 없음을 확인한 뒤 증명했다.

## 실행 폴더의 파일

세 실행 폴더는 `examples/transfer/.code-proof/breeze/` 에 있고 구성이 같다.

표 9-3. 실행 폴더의 파일

| 파일 | 내용 |
|---|---|
| `INPUT.md` | 원본 경로·해시, 함수, 자연어 명세(문장마다), 테스트, 입력과 출력, 명세가 정하지 않은 선택(1단계) |
| `Verify.lean` | 인코딩, 명세, 명세 점검, 정리와 증명 또는 반박 |
| `LEDGER.md` | 근사 표, 명세 표(조건마다 근거가 된 docstring 문장), 원본과의 대조, 컴파일 이력, 고정 해시 |
| `difftest/` | 원본과 인코딩을 같은 입력으로 실행한 스크립트와 결과 |
| `replay.py` | 반례를 원본 파이썬 코드에서 다시 실행하는 프로그램(버그가 있는 함수의 실행에만 있음) |
| `REPORT.md` | 판정, 반례, 검사한 것, 증거, 신뢰 표 |

## 이 예시가 보이지 않는 것

이 예시는 기술 보고서 실험의 재현이 아니고 모델의 평가도 아니다. Breeze 의 `wp` 키와 보고서의 wp 방법은 과제의 형태와 예산 규칙이 다르므로, 이 저장소는 보고서의 성공률을 이 실행의 성적으로 읽지 않는다([05-experiments.md](05-experiments.md)). 명세 ①에 빠진 문장은 [10-spec-gap.md](10-spec-gap.md) 에, 다시 실행하는 순서는 [12-windows.md](12-windows.md) 에 있다.

## 출처

- `examples/transfer/transfer.py`, `transfer_fixed.py`, `tests.json`
- `examples/transfer/.code-proof/breeze/transfer/`: `Verify.lean`(21–39행, 49–59행, 97–112행), `REPORT.md`(10행, Evidence 절, Trust 표), `LEDGER.md`(Approximations, Native-run check, Compiles, Frozen 절), `difftest/make_cases.py`(17–36행)
- `examples/transfer/.code-proof/breeze/transfer_fixed/`: `REPORT.md`(Evidence 절), `LEDGER.md`(Compiles 절 4–6행의 기록, Frozen 절)
- `examples/transfer/.code-proof/breeze/transfer_fixed_spec2/`: `REPORT.md`(Evidence 절), `LEDGER.md`(Native-run check, Compiles 절)
- [breeze/BREEZE.md](https://github.com/facebookresearch/code-proof/blob/cfc4616452dbd273e2a14286441f40b89d174c9f/skills/code-proof/breeze/BREEZE.md): 원본과의 대조 순서(77행)
