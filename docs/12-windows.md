# 윈도우에서 실행하기

code-proof 스킬은 리눅스와 맥을 기준으로 작성되어 있다. 이 문서는 윈도우 11 PC 에서 Breeze 예시를 실행하기 위한 설치 과정, 스킬의 스크립트를 수정하지 않고 실행하는 도구 `tools/breeze_win.py`, 예시를 다시 실행하는 순서를 설명한다. 내용은 저장소 뿌리의 `진행기록.md`, 도구의 머리 주석, `examples/shipped-recheck.md` 에서 가져왔다.

## 환경

표 12-1. 이 저장소의 실행 환경

| 도구 | 버전 | 설명 |
|---|---|---|
| Windows 11 | — | 스킬은 리눅스·맥 기준 |
| Lean | 4.35.0 | elan 4.5.0, 툴체인은 압축 파일을 받아 직접 설치 |
| Python | CPython 3.12.10 | 스킬의 검사·재현 스크립트는 3.11 이상 |
| gcc, clang, rustc, valgrind | 없음 | C·Rust 예시의 재현과 대조는 실행하지 못함 |

스킬의 README 는 모든 갈래에 bash, python3 3.11 이상, git, jq, elan 으로 설치한 Lean 을 요구한다. Breeze 의 검사·재현 스크립트는 파이썬 표준 라이브러리만 사용한다.

## Lean 설치

1. elan 4.5.0 을 `%USERPROFILE%\.elan` 에 설치했다. PATH 는 변경하지 않았다.
2. 이 PC 에서는 curl 과 elan 의 다운로드가 인증서 폐기 확인에 실패해 중단되었다.
3. PowerShell 로 Lean 4.35.0 툴체인의 압축 파일을 받아 elan 의 `toolchains` 폴더에 직접 풀었다. 인증서 확인을 생략하는 우회 방법은 사용하지 않았다.
4. Lean 을 사용하는 세션에서만 PATH 에 elan 의 `bin` 을 추가한다.

## 스킬 설치와 빌드

스킬의 README 는 설치 방법 네 가지(Claude Code 플러그인 마켓플레이스, `npx skills add facebookresearch/code-proof`, `gh skill install`, `bash install.sh`)를 제시한다. 이 저장소는 `vendor/code-proof/skills/code-proof` 폴더를 `.claude/skills/code-proof/` 로 복사했다. 이어서 `breeze/lean` 에서 `lake build` 를 실행했고 약 1분 48초가 걸렸다.

## 윈도우 실행 도구

스킬의 검사 스크립트 `breeze_check.py` 와 재현 스크립트 `breeze_replay.py` 에는 윈도우에 없는 호출이 있다. `breeze_check.py` 는 Lean 실행을 별도 세션에서 시작하고 `os.killpg` 로 종료한다. 검사하는 파일이 시작한 프로세스를 모두 종료하기 위한 것이다. `breeze_replay.py` 는 `resource` 모듈을 import 하고 `subprocess.run` 에 `preexec_fn` 을 전달한다.

`tools/breeze_win.py` 는 두 스크립트를 스킬 폴더에서 모듈로 불러와 실행 함수 `run` 하나만 교체한다. 교체한 함수는 명령을 일시 중지 상태로 시작해 윈도우 작업 객체(Job Object)에 넣은 다음 실행을 계속하게 한다. 따라서 명령이 시작한 모든 프로세스는 그 작업 객체에 속하고, 시간 초과 또는 정상 종료 뒤에 작업 객체를 닫으면 남은 프로세스가 함께 종료된다. 스킬의 원본 파일, 판정 논리, 고정 해시의 계산은 변경하지 않는다. 정상 종료, 남은 자식 프로세스의 정리, 시간 초과가 원본과 동일하게 동작하고 고정 해시도 동일함을 테스트했다.

```sh
python -I -X utf8 tools/breeze_win.py check <Verify.lean 절대 경로>
python -I -X utf8 tools/breeze_win.py replay <실행 폴더>
```

`-X utf8` 은 필수다. 검사 스크립트는 Lean 파일을 기본 인코딩으로 처리하고, 이 PC 의 기본 인코딩은 cp949 이기 때문이다.

## 스킬에 포함된 예시 5개

스킬에 포함된 Breeze 예시 5개를 이 PC 에서 다시 검사했다. 예시 파일은 수정하지 않았다.

표 12-2. 스킬에 포함된 예시를 다시 검사한 결과

| 예시 | 검사기 결과 | 공리 | 걸린 시간 |
|---|---|---|---|
| `breeze/demo/factorial` | `PASS factorial_ok (wp proof)` | `Classical.choice`, `Quot.sound`, `propext` | 71초 |
| `breeze/examples/max3-python` | `PASS max3_ok (wp proof)` | `Classical.choice`, `Quot.sound`, `propext` | 78초 |
| `breeze/examples/argmax-rust` | `PASS argmax_ok (wp proof)` | `Classical.choice`, `Quot.sound`, `propext` | 71초 |
| `breeze/examples/slot-python` | `PASS slot_not_ok (wp refutation)` | `Quot.sound`, `propext` | 54초 |
| `breeze/examples/sum-c` | `PASS sum_not_ok (wp refutation)` | `Quot.sound`, `propext` | 46초 |

다섯 예시 모두 정리 이름과 판정(증명·반박)이 각 예시의 `REPORT.md` 와 같다. 원본에서의 재현(`replay.*`)과 원본과의 대조(`difftest/`)는 다시 실행하지 않았다. C 예시에는 gcc 와 valgrind 가, Rust 예시에는 rustc 가 필요하지만 이 PC 에는 없다. 동시성 예시(`counter-c` 등, 의미구조 키 `sc`)도 실행하지 않았다. Flight 와 Cert 를 실행하지 않은 이유는 [08-flight-and-cert.md](08-flight-and-cert.md) 에 있다.

## `transfer` 예시를 다시 실행하는 순서

테스트는 `examples/transfer/` 에서 실행한다.

```sh
python run_tests.py transfer
python run_tests.py transfer_fixed
```

검사와 재현은 저장소 뿌리에서 실행한다. Lean 의 경로가 PATH 에 없으므로 먼저 해당 세션의 PATH 에 추가한다. Git Bash 에서는 다음과 같다.

```sh
export PATH="$HOME/.elan/bin:$PATH"
```

PowerShell 에서는 다음과 같다.

```powershell
$env:Path = "$env:USERPROFILE\.elan\bin;$env:Path"
```

검사와 재현의 명령은 다음과 같다.

```sh
python -I -X utf8 tools/breeze_win.py check examples/transfer/.code-proof/breeze/transfer/Verify.lean
python -I -X utf8 tools/breeze_win.py replay examples/transfer/.code-proof/breeze/transfer
```

예상 출력의 마지막 줄은 차례로 다음과 같다. 검사에는 약 1분이 걸리고, PATH 를 추가하지 않으면 `lake` 를 찾지 못해 중단된다.

```text
transfer.py: 3 of 3 passed
breeze-check: PASS transfer_not_ok (wp refutation)
breeze-replay: REPRODUCED
```

명세 ①과 ②를 점검한 Lean 파일([10-spec-gap.md](10-spec-gap.md))은 `.claude/skills/code-proof/breeze/lean` 에서 다음 명령으로 검사한다. 출력은 `#print axioms` 세 줄이다.

`examples/transfer/spec_check/README.md` 16행

```sh
lake env lean <absolute path>/examples/transfer/spec_check/SpecGap.lean
```

리눅스와 맥을 쓰는 환경에서는 이 도구를 거치지 않고 스킬의 `breeze_check.py` 와 `breeze_replay.py` 를 그대로 사용한다.

## 출처

- `진행기록.md`: 「Lean 설치, breeze 예시 실행」 절(26–33행)
- `tools/breeze_win.py`: 머리 주석(1–29행)
- `examples/shipped-recheck.md`
- `examples/transfer/spec_check/README.md`(13–19행)
- [code-proof 의 README.md](https://github.com/facebookresearch/code-proof/blob/cfc4616452dbd273e2a14286441f40b89d174c9f/README.md): Install 절(23–30행), Requirements 절(54–59행)
