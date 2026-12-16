# 증명 방법 넷

이 문서는 같은 명제를 증명하는 네 방법(opsem, hoare, wp, vcgen)과 방법마다 에이전트가 제공하는 것을 다룬다. 내용은 기술 보고서 4절과 `leanified-hoare-logic` 저장소의 `docs/METHODS.md`, `docs/PROTOCOL.md` 에서 가져왔다.

## 과제의 꼴

과제 하나는 프로그램과 명세, 정리 둘을 담은 Lean 파일이다. 다음은 opsem 의 템플릿이다.

`../vendor/leanified-hoare-logic/docs/PROTOCOL.md` 35–51행

```lean
import LHL.Opsem.Scope                -- the arm: its closure is the layer
import LHL.Bench.Textbook.ArrayMin    -- program and spec; imports Core + Notation only

set_option maxHeartbeats 4000000

namespace LHL.Task
open LHL LHL.Bench.Textbook

-- !task @start
theorem arrayMin_ok : Holds ArrayMin.spec ArrayMin.program := by
  sorry

theorem arrayMin_not_ok : ¬ Holds ArrayMin.spec ArrayMin.program := by
  sorry
-- !task @end

end LHL.Task
```

에이전트는 `_ok` 와 `_not_ok` 가운데 참인 쪽을 정해 증명하고 다른 쪽을 삭제한다. 두 정리를 모두 증명하면 거짓이 나온다. 그래서 과제 파일은 어느 쪽이 참인지 표시하지 않고 두 정리를 함께 제시한다. 제출물에서는 `-- !task @start` 와 `-- !task @end` 사이의 구역만 남고, 나머지는 템플릿 그대로 붙는다. 제출물에는 두 정리 가운데 정확히 하나가 있어야 한다. 성립 과제만 있는 벤치마크(clib, blogpost)는 `_ok` 하나만 제시한다.

맨 위 명세, 곧 프로그램 전체의 전조건과 후조건은 과제 파일에 들어 있어 에이전트가 쓰지 않는다. 증명할 명제도 고정한다. 템플릿을 `sorry` 가 있는 채로 한 번 컴파일한 `Template.olean` 을 시도가 쓸 수 없는 곳에 두고, 그 안에 있는 상수의 타입을 제출물이 증명해야 할 명제로 삼는다.

hoare, wp, vcgen 에서는 `_ok` 의 명제가 그 방법의 `ProgramProvable` 로 바뀐다. `_not_ok` 는 모든 방법에서 `¬ Holds` 그대로다.

`../vendor/leanified-hoare-logic/docs/PROTOCOL.md` 60–61행

```lean
theorem arrayMin_ok : LHL.Hoare.ProgramProvable ArrayMin.spec ArrayMin.program := by
  sorry
```

## 네 방법

표 3-1. 네 방법의 `_ok` 명제, 에이전트가 받는 것과 제공하는 것

| 방법 | `_ok` 명제 | 에이전트가 받는 것 | 에이전트가 제공하는 것 | 대표 tactic |
|---|---|---|---|---|
| opsem | `Holds spec prog` | 언어와 의미구조 정의, 인터프리터와 그 soundness 정리(반박에 씀), `Lib.Data` 의 보조 정리(의미구조에 대한 보조 정리는 없음) | 증명 전체(필요한 증명 규칙도 스스로 `Holds` 에 대해 증명해 씀) | 없음(지시문에 증명 패턴 없음) |
| hoare | `LHL.Hoare.ProgramProvable spec prog` | 명령마다 추론 규칙이 하나씩 있는 호어 논리, 구조 규칙, frame rule | 루프 불변식, 절차의 명세 | `hoare_bw`, `hoare_vcg` |
| wp | `LHL.WP.ProgramProvable spec prog` | 최약 전조건을 귀납적으로 정의한 `WpD`, 명령을 하나씩 기호 실행하는 규칙 | 순차 명령 사이의 중간 단언, 루프 불변식, 절차의 명세 | `wp_step`, `wp_steps`, `wp_if`, `wp_while`, `wp_call` |
| vcgen | `LHL.Vcgen.ProgramProvable spec prog` | 검증 조건 생성기 `vcj` | 모든 `while` 의 루프 불변식, 필요하면 cut 단언, 절차의 명세 | `vc_gen`, `vc_split`, `vc_arith` |

CLIB-106 에서는 과제가 절차의 명세 표를 정해 준다. 다른 두 벤치마크에서는 절차의 명세도 에이전트가 찾는다.

보고서와 `PROTOCOL.md` 는 한 방법으로 실행하는 실험 구성을 arm 이라 부른다. 이 저장소의 표는 이를 갈래로 적는다. code-proof 스킬의 세 갈래(lane)와는 다른 것이다.

## 보고서의 wp

이 보고서의 wp 는 구체적인 상태 하나에서 출발하는 기호 실행이다. `WpD F Γ c Q σ` 는 상태 `σ` 에서 `c` 가 결함을 낼 수 없고 끝나는 실행이 모두 `Q` 를 만족한다는 뜻이다. 전조건이 상태 하나인 호어 트리플에 해당하며, 후조건에서 전조건을 계산하는 Dijkstra 의 최약 전조건과 같은 것이 아니다. `METHODS.md` 는 이를 최약 전조건을 귀납적으로 정의한 것이라고 설명한다. 명령과 결과마다 규칙이 하나씩 있고, 호출은 명세 표 `Γ` 로 처리한다.

연구진은 opsem 시도의 기록에서 에이전트가 프로그램을 상태마다 기호 실행하는 것을 보고 이 방법을 추가했다고 적는다.

## 같은 사실, 다른 모양

다음은 wp 의 과제 명제와 동치 정리다.

`../vendor/leanified-hoare-logic/docs/METHODS.md` 94–98행

```lean
def ProgramProvable (s : Spec) (prog : Program) : Prop :=
  ∃ Γ : Contracts, Valid prog.table Γ ∧ ProgramWp Γ s prog

theorem programProvable_iff_holds (S : Spec) (P : Program) :
    ProgramProvable S P ↔ Holds S P
```

`Valid prog.table Γ` 는 모든 절차의 본체에 대해, 명세 표 `Γ` 아래에서 그 절차의 명세를 규칙으로 증명할 수 있다는 조건이다. `ProgramWp Γ s prog` 는 `main` 의 본체에 대해, `s.pre` 가 받아들이는 모든 진입 상태에서 후조건을 증명할 수 있다는 조건이다. 동치의 `→` 방향은 규칙으로 증명한 것이 `Holds` 로도 성립함(soundness)이고, `←` 방향은 절차의 명세를 정확히 주면 거꾸로도 성립함(relative completeness)이다.

연구진은 hoare, wp, vcgen 각각에 대해 이 동치를 Lean 으로 증명했다. 그래서 네 방법의 목표는 같은 사실이다. 방법이 바꾸는 것은 에이전트가 받는 것과 목표의 모양이고, 무엇이 참인지는 바꾸지 않는다. 동치 정리는 실험에서 에이전트에게 주지 않고, 채점 프로그램이 import 도 막는다. 이 정리를 주면 모든 방법이 opsem 이 된다는 것이 이유다.

![그림 3-1](images/methods.png)
*그림 3-1. 과제 파일의 정리 둘, 네 방법의 `_ok` 명제와 에이전트가 제공하는 것, `Holds spec prog` 와의 관계*

그림에서 hoare, wp, vcgen 의 `ProgramProvable` 은 `programProvable_iff_holds` 를 거쳐 `Holds spec prog` 에 이른다. 이 정리는 방법마다 `<M>SoundAndComplete.lean` 에서 증명하고 과제의 import 에 넣지 않는다. opsem 은 `Holds spec prog` 를 바로 증명한다.

## 반박

`_not_ok : ¬ Holds spec prog` 는 네 방법에서 같다. `PROTOCOL.md` 는 반박이 실행이라고 적는다. 입력 하나를 골라 인터프리터로 프로그램을 실행하고, 결함이나 후조건 위반에 이르는 것을 보인다. 그래서 모든 방법의 범위에 `LHL.Interp.Sound`(인터프리터에서 반박에 쓰는 절반)가 들어 있고, `_not_ok` 의 증명에서는 모든 방법에서 `BigStep` 과 `Safe` 를 쓸 수 있다.

지시문은 반박 방법을 알려 주지 않고 인터프리터가 있다는 것만 말한다. 지시문과 작업 폴더의 소스는 다른 방법을 언급하지 않는다. opsem 은 도움을 주지 않는 기준선이다. 의미구조에 대한 규칙, tactic, 보조 정리가 없고, 지시문에 증명 패턴이 없으며, 작업 폴더의 예제에 루프가 없다.

## 방법마다 파일 셋

opsem 을 뺀 세 방법은 각각 Lean 파일 3개로 이루어진다.

표 3-2. 방법 `<M>` 의 파일과 과제에서 보이는지 여부

| 파일 | 내용 | 과제에서 |
|---|---|---|
| `LHL/<M>/<M>.lean` | 그 방법의 규칙과 과제 술어 `ProgramProvable` | 보임 |
| `LHL/<M>/<M>Helpers.lean` | 규칙만으로 증명한 보조 정리와 tactic(그 갈래의 범위) | 보임 |
| `LHL/<M>/<M>SoundAndComplete.lean` | 규칙으로 증명한 것은 `Holds` 로도 성립함(soundness)과 그 역(relative completeness), `programProvable_iff_holds` | 보이지 않음 |

공유 라이브러리의 import 차례는 `Core → Lib.Data → Lib.Eval → Logic.Tables → <M> → <M>Helpers` 다. opsem 의 범위는 `Core`, `Notation`, `Interp.Sound`, `Lib.Data` 뿐이고, 나머지 세 방법은 여기에 `Lib.Eval`, `Logic.Tables`, 그 방법의 파일과 Helpers 를 더한다. 어느 방법의 범위에도 `SoundAndComplete`, `Examples.*`, 다른 방법의 파일은 들지 않는다. 범위를 검사하는 방식은 [04-grading-and-trust.md](04-grading-and-trust.md) 의 검사 C7 이다.

hoare 의 Helpers 에는 구조 규칙(consequence 등), frame rule, 루프 규칙 `while_framed`, 후조건에서 거꾸로 적용하는 규칙, tactic `hoare_bw` 와 `hoare_vcg` 가 있다. `METHODS.md` 는 이 파일의 어느 것도 soundness 를 쓰지 않는다고 적는다.

## vcgen 과 opsem 에 대한 보고서의 기록

vcgen 은 루프에 불변식을, 조건문에 선택적으로 cut 단언을 단 명령 `ACmd` 와 절차의 명세에서 생성기 `vcj` 로 검증 조건을 만든다. 루프는 자기가 쓰는 변수만 `havoc` 한다. `METHODS.md` 는 이것이 Boogie, Why3, Dafny 와 같은 방식이라고 적는다. tactic 은 조건을 생성하는 `vc_gen`, 조건마다 목표 하나를 만드는 `vc_split` 과 `vc_intros`, 진입 상태의 사실을 더하는 `vc_entry`, 조건마다 `omega` 와 `grind` 를 실행하는 `vc_arith` 다.

보고서의 결론은 vcgen 의 결과가 Lean 에 무거운 증명을 내는 프로토타입 생성기의 결과이고, 더 효율적인 생성기라면 달라질 수 있다고 적는다. 이 생성기는 덜 효율적인 앞 버전을 LLM 과 함께 최적화해 얻었다. 연구진은 LLM 이 개별 증명 도중 호어 규칙을 보조 정리로 스스로 다시 증명하는 것도 보았다고 적는다. 실험 결과는 [05-experiments.md](05-experiments.md) 에 있다.

## 출처

- 기술 보고서 「Leanified Hoare Logic」: 4절(4.1 Task pattern, 4.2 opsem, 4.3 hoare, 4.4 wp, 4.5 vcgen), 8절
- `../vendor/leanified-hoare-logic/docs/METHODS.md`: 첫 단락, Shared library, Hoare, WP, Vcgen
- `../vendor/leanified-hoare-logic/docs/PROTOCOL.md`: 2절(Task format), 7절(Protocol design choices) 11~13항
