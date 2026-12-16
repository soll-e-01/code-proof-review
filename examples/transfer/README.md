# `transfer` 예시

이 폴더에는 직접 작성한 `transfer` 함수에 code-proof 스킬의 Breeze 갈래를 세 번 실행한 결과와, 그 실행에 사용한 명세를 별도로 점검한 Lean 파일이 있다. 함수는 실제 시스템에서 가져온 코드가 아니다. 실행 결과에 대한 설명은 [docs/09-example-transfer.md](../../docs/09-example-transfer.md) 에, 명세 ①에서 빠진 내용은 [docs/10-spec-gap.md](../../docs/10-spec-gap.md) 에 있다.

## 파일

표 X-1. 이 폴더의 파일

| 파일 | 내용 |
|---|---|
| `transfer.py` | 버그가 있는 함수(검사 대상) |
| `transfer_fixed.py` | 수정한 함수(검사 대상) |
| `tests.json`, `run_tests.py` | 테스트 3개와 그것을 실행하는 스크립트 |
| `.code-proof/breeze/transfer/` | 버그가 있는 함수, 명세 ① 실행 |
| `.code-proof/breeze/transfer_fixed/` | 수정한 함수, 명세 ① 실행 |
| `.code-proof/breeze/transfer_fixed_spec2/` | 수정한 함수, 명세 ② 실행 |
| `spec_check/` | 명세 ①·②를 아무 일도 하지 않는 함수로 확인한 Lean 파일(`SpecGap.lean`)과, 같은 함수를 파이썬으로 작성한 `transfer_noop.py` |

테스트 3개는 버그가 있는 함수도 통과하게 작성한 것이다. `src` 와 `dst` 가 같은 테스트는 `amount` 가 0 인 것 하나다.

## 다시 실행하기

```sh
python run_tests.py transfer
python run_tests.py transfer_fixed
```

두 명령 모두 마지막 줄에 `3 of 3 passed` 를 출력한다. Lean 검사와 반례의 재현은 [docs/12-windows.md](../../docs/12-windows.md) 의 순서를 따른다.
