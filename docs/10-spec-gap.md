# 명세 ①의 빈틈

[09-example-transfer.md](09-example-transfer.md) 의 두 실행은 검사 스크립트의 `PASS` 와 판정까지 받았지만, 그 실행이 쓴 명세 ①에는 docstring 의 문장 하나가 빠져 있었다. 이 문서는 빠진 내용, 그것을 알게 된 과정, Lean 으로 확인한 방법을 `examples/transfer/` 의 파일을 근거로 정리한다.

## docstring 세 문장과 명세 ①

`examples/transfer/transfer.py` 9–13행

```python
    """Move `amount` from account `src` to account `dst`.

    Requires 0 <= src < len(bal), 0 <= dst < len(bal), 0 <= amount <= bal[src],
    and every balance non-negative.
    Afterwards the sum of all balances is unchanged and no balance is negative.
```

docstring 은 세 문장이다. 문장 1 은 함수가 하는 일, 문장 2 는 전조건, 문장 3 은 실행 뒤에 원소의 합은 그대로이고 음수인 원소가 없다는 조건이다. 명세 ①은 문장 2 와 3 만 포함하고 문장 1 을 제외했다. 두 실행의 기록 파일에 있는 명세 표는 조건마다 근거가 된 문장을 기록한다. 전조건의 조건 3개는 문장 2, 후조건의 조건 2개는 문장 3 이고 문장 1 에서 온 줄은 없다. 빠진 것은 기록 파일에서 보였지만 제외한 사실을 기록한 줄은 없었다. 그 결과 명세 ①의 후조건은 `bal` 이 전혀 바뀌지 않아도 성립한다.

## 두 명세와 세 함수의 판정

![그림 10-1](images/transfer-spec.png)
*그림 10-1. 두 `transfer` 함수의 다른 줄, docstring 과 명세 ①·②, 함수 셋의 테스트·명세 판정*

그림 10-1 의 가운데 부분은 docstring 문장마다 명세 ①과 명세 ②가 그 문장을 포함하는지 표시한다. 아래 부분은 버그가 있는 함수, 수정한 함수, 아무 일도 하지 않는 함수를 테스트 3개, 명세 ①(문장 2·3), 명세 ②(문장 1~3)로 판정한 결과다. 버그가 있는 함수는 테스트를 3개 모두 통과하고 두 명세에서 반박된다. 수정한 함수는 3개 모두 통과하고 두 명세에서 증명된다. 아무 일도 하지 않는 함수는 테스트에서 2개 틀림이고 명세 ①에서는 증명, 명세 ②에서는 반박이다. 판정마다 붙은 표시는 그 판정이 Breeze 실행(`breeze_check.py` 의 `PASS`)에서 나왔는지 Lean 파일 하나(`SpecGap.lean`)에서 나왔는지를 구분한다.

## 빈틈을 알게 된 과정

두 실행의 판정이 나온 12-16 에는 이 누락을 깨닫지 못했다. 12-17 에 리뷰 논문의 개요를 원자료와 대조해 읽은 다른 모델 세션이 명세 ①이 문장 1 을 제외한 것을 처음 지적했다. 그 뒤 두 실행의 `REPORT.md` 끝에 날짜를 붙인 주석을 추가하고 명세 ②와 `SpecGap.lean` 을 작성했다. 버그가 있는 함수 실행의 `INPUT.md` 는 `src` 와 `dst` 가 같은 경우를 이미 지적했고, 문장 3 을 문장 2 가 허용하는 모든 입력에 적용되는 조건으로 해석했다.

## Lean 으로 한 확인

`spec_check/SpecGap.lean` 은 Breeze 실행이 아닌 일반 Lean 파일이고, 같은 Lean 4.35.0 과 스킬의 LHL 라이브러리로 검사한다. 이 파일의 `spec1`, `spec2` 는 두 실행의 `spec` 정의를 그대로 옮긴 것이다.

표 10-1. `SpecGap.lean` 의 정리

| 정리 | 내용 | 공리 |
|---|---|---|
| `noop_meets_spec1` | 본체가 `SKIP` 인(아무 일도 하지 않는) `transfer` 가 명세 ①을 만족 | `propext`, `Quot.sound` |
| `noop_fails_spec2` | 같은 함수가 명세 ②는 만족하지 않음(입력 `[5, 0]`, 0, 1, 3) | `propext`, `Quot.sound` |
| `buggy_fails_spec2` | 버그가 있는 함수의 인코딩도 명세 ②를 만족하지 않음(입력 `[5, 0]`, 0, 0, 3) | `propext`, `Quot.sound` |

셋째 정리의 입력은 명세 ①을 반박한 입력과 같다. 버그가 있는 함수의 판정은 문장 3 의 위반에 따른 것이므로 명세 ①이 문장 1 을 제외한 것과 관계가 없다.

## 명세 ②

명세 ②는 명세 ①의 후조건에 조건 2개를 추가했다. 하나는 `bal` 의 길이가 그대로라는 것이다. 다른 하나는 모든 `k` 에서 실행 뒤의 `bal[k]` 가 실행 전의 값에서 `k` 가 `src` 이면 `amount` 를 빼고 `k` 가 `dst` 이면 `amount` 를 더한 값이라는 것이다. `src` 와 `dst` 가 같으면 `amount` 를 빼고 다시 더해 값이 그대로인 것으로 읽었다.

`examples/transfer/.code-proof/breeze/transfer_fixed_spec2/Verify.lean` 55–71행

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
    (∀ k, k < (e.state.arr "bal").length → 0 ≤ (e.state.arr "bal")[k]?.getD 0) ∧
    (e.state.arr "bal").length = (σ.arr "bal").length ∧
    (∀ k, k < (σ.arr "bal").length →
      (e.state.arr "bal")[k]?.getD 0 =
        (σ.arr "bal")[k]?.getD 0
          - (if (k : Int) = σ.gv "src_in" then σ.gv "amount_in" else 0)
          + (if (k : Int) = σ.gv "dst_in" then σ.gv "amount_in" else 0))
```

실행 `transfer_fixed_spec2` 의 인코딩은 수정한 함수의 앞선 실행과 줄마다 같고, 검사 스크립트의 결과는 `PASS transfer_ok (wp proof)` 다.

## 명세 점검이 놓친 이유

스킬의 명세 점검([07-breeze.md](07-breeze.md))은 세 실행 모두 수행했고 통과했다. 명세 ①의 두 실행에서 `post` 는 기대 출력 `[2, 3]` 과 `[5, 6, 0]` 을 받아들이고 틀린 출력 `[2, 0]`, `[5, 3]`, `[5, 6, 1]` 을 거부했다. 이 저장소는 점검이 빈틈을 놓친 이유를 선택한 틀린 출력에서 찾는다. 세 출력 모두 원소의 합을 바꾸는 출력이므로 문장 3 만으로 거부된다.

스킬의 `spec-patterns.md` 가 틀린 출력의 예로 제시하는 것은 값이 1 만큼 다른 출력, 다른 원소를 선택한 출력, 정렬되지 않은 출력(off by one, wrong element, unsorted)이다. 같은 문서의 표는 최댓값을 구하는 명세에서 결과가 입력 가운데 하나라는 두 번째 조건이 흔히 빠진다(commonly omitted)고 기록한다. 명세 ② 실행은 첫 테스트에 아무것도 바뀌지 않은 출력 `[5, 0]` 을 거부하는 점검을 추가했다.

## 테스트와 명세

아무 일도 하지 않는 함수를 파이썬으로 작성한 `spec_check/transfer_noop.py` 는 테스트 3개 가운데 첫째와 둘째에서 틀리고 셋째만 통과한다. 버그가 있는 함수와 수정한 함수는 3개를 모두 통과한다. 다만 이 테스트는 에이전트가 버그가 있는 함수도 통과하게 작성한 것이다. 테스트가 버그를 찾지 못했다는 결과는 이 예를 만든 방식에서 나온 것이고 테스트 일반에 대한 결론이 아니다.

## 이 저장소가 더하는 점검

이 저장소는 위 결과를 근거로 Breeze 의 명세 점검에 두 가지를 더한다. 스킬 문서의 요구가 아니라 이 저장소의 해석이다.

- 명세 점검의 틀린 출력에 「아무것도 바뀌지 않은 출력」을 넣는다.
- 명세의 조건마다 docstring 문장을 연결하고, 명세에 포함하지 않은 문장도 기록 파일에 기록한다.

스킬 문서는 모든 조건을 자연어 명세, 소스에 적힌 조건, 테스트에서 얻은 해석 가운데 하나와 연결할 것을 요구한다. 두 번째 점검은 같은 연결을 docstring 문장에서 출발해 확인하는 것이다.

## 출처

- `examples/transfer/transfer.py`(9–13행), `examples/transfer/tests.json`
- `examples/transfer/.code-proof/breeze/transfer/`: `INPUT.md`(49행), `LEDGER.md`(Spec 표), `REPORT.md`(Later note)
- `examples/transfer/.code-proof/breeze/transfer_fixed/`: `LEDGER.md`(Spec 표), `REPORT.md`(Later note)
- `examples/transfer/.code-proof/breeze/transfer_fixed_spec2/`: `Verify.lean`(50–71행), `LEDGER.md`(Spec 표), `REPORT.md`
- `examples/transfer/spec_check/`: `SpecGap.lean`(정리 127–215행), `README.md`, `transfer_noop.py`
- [breeze/BREEZE.md](https://github.com/facebookresearch/code-proof/blob/cfc4616452dbd273e2a14286441f40b89d174c9f/skills/code-proof/breeze/BREEZE.md): 3단계(75행)
- [breeze/references/spec-patterns.md](https://github.com/facebookresearch/code-proof/blob/cfc4616452dbd273e2a14286441f40b89d174c9f/skills/code-proof/breeze/references/spec-patterns.md): 13행, 17행, 42–52행
