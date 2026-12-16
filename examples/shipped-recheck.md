# 스킬에 들어 있는 breeze 예시 다시 검사(이 PC, 2026-12-16 23:4x)

code-proof 스킬(0.3.0, 스킬 커밋 `92ed6607`)에 들어 있는 breeze 예시 다섯 개를 이 PC에서 스킬의 검사기로 다시 돌렸다. 설치한 Lean 4.35.0과 윈도우용 실행기(`tools/breeze_win.py`)가 원래 판정을 그대로 재현하는지 보려는 것이다. 예시 파일은 고치지 않았다.

실행: `python -I -X utf8 tools/breeze_win.py check <예시>/Verify.lean`(예시마다 한 번, 차례로)

| 예시 | 검사기 결과 | 감사가 찾은 공리 | 걸린 시간 |
|---|---|---|---|
| `breeze/demo/factorial` | `PASS factorial_ok (wp proof)` | Classical.choice, Quot.sound, propext | 71초 |
| `breeze/examples/max3-python` | `PASS max3_ok (wp proof)` | Classical.choice, Quot.sound, propext | 78초 |
| `breeze/examples/argmax-rust` | `PASS argmax_ok (wp proof)` | Classical.choice, Quot.sound, propext | 71초 |
| `breeze/examples/slot-python` | `PASS slot_not_ok (wp refutation)` | Quot.sound, propext | 54초 |
| `breeze/examples/sum-c` | `PASS sum_not_ok (wp refutation)` | Quot.sound, propext | 46초 |

다섯 모두 각 예시의 `REPORT.md`가 적은 정리 이름과 판정(증명·반박)과 같다. 공리는 모두 검사기가 허용하는 셋(propext, Classical.choice, Quot.sound) 안에 있다.

다시 돌리지 않은 것: 각 예시의 원본 재현(`replay.*`)과 맞대기(`difftest/`). C 예시는 gcc·valgrind가, Rust 예시는 rustc가 있어야 하는데 이 PC에는 없다. 동시성 예시(`counter-c` 등, `sc` 의미론)도 이번에는 돌리지 않았다.
