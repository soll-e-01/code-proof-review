# LHL 언어와 의미구조

이 문서는 LHL 언어의 구성과, 「명세를 만족한다」를 나타내는 Lean 명제 `Holds` 를 다룬다. 내용은 `leanified-hoare-logic` 저장소의 `docs/LANGUAGE.md` 와 README, 기술 보고서 2·3절에서 가져왔다.

## 작은 언어와 deep embedding

기술 보고서는 LHL 을 호어 논리를 Lean 으로 옮긴 것으로 소개한다. 언어에는 대입, 배열, 절차의 호출과 반환, `while`, `if`, `havoc`, `assume`, `assert` 가 있고 힙은 없다. 연구진은 출발점을 의도적으로 작게 잡았다고 적는다. 의미구조는 결함이 있는 big-step 의미구조이고 규칙 39개로 정의된다.

프로그램은 Lean 의 데이터로 나타낸다(deep embedding). 보고서가 드는 이유는 번역기를 신뢰해야 하는지의 문제다. shallow embedding 은 프로그램을 같은 동작을 하는 Lean 함수로 바로 번역한다. 증명은 쉽지만 Lean 안에 원래 프로그램의 의미구조가 없어 커널이 번역을 검사할 방법이 없고, 번역기의 오류는 Lean 의 경고 없이 증명을 무효로 만든다. deep embedding 에서는 한 번 정의한 의미구조가 그 언어의 모든 프로그램에 적용되고, 번역기는 구문만 만들면 된다. 다만 연구진은 LHL 이 아직 단순해서 이 차이가 크지 않다고 적는다. 힙이 없고 동시성도 없어 shallow 번역도 쉬웠을 것이라는 이유다.

![그림 2-1](images/embedding.png)
*그림 2-1. shallow embedding 과 deep embedding(LHL)에서 번역기, 명제, 의미구조 정의의 위치*

그림의 왼쪽에서는 번역기가 구문마다 뜻을 정해 Lean 함수로 옮긴다. 언어의 뜻이 번역기 안에 있고, 명제는 Lean 함수 f 에 대한 성질이 된다. 오른쪽에서는 번역기가 구문만 옮긴다. 명제 `Holds spec prog` 는 Lean 데이터인 `prog` 와 `LHL/Core.lean` 의 의미구조 정의로 표현되고, 이 정의는 모든 프로그램에 같다. 오른쪽에서도 번역이 원본과 같은 일을 하는지는 커널 밖에 남는다.

## 문법

`LANGUAGE.md` 는 문법을 다음과 같이 요약한다.

`../vendor/leanified-hoare-logic/docs/LANGUAGE.md` 10–23행

```text
e ::= n | x | gx | ga[e] | e iop e | -e
    | bvLit w n | bvCast w e | bvSCast w e | bvop_w e | e bvop_w e
b ::= true | false | e icmp e | e bvcmp_w e | !b | b && b | b || b
c ::= skip | x := e | gx := e | ga[e] := e | havoc x | havoc gx
    | assert b | assume b | ret | retv e | call p(e,…) | x := call p(e,…)
    | c ; c | if b then c else c | while b do c
proc ::= ⟨params, locals, body⟩
prog ::= ⟨ints, arrays (name × size expr), procs, main⟩

γ ::= ⟨vars : GVar → Int, arrs : GAVar → List Int⟩     σ ::= ⟨γ, loc : Var → Int⟩
F ⊢ c, σ ⇓ o        o ::= ok (ok σ) | ok (ret (mv : Option Int) σ) | error fault
Spec     ::= ⟨pre : State → Prop, post : State → Exit → Prop⟩     Holds s prog
i ::= (γ, args) : InitialState
Contract ::= ⟨pre : InitialState → Prop, post : InitialState → Exit → Prop⟩   ProcHolds c F p
```

`e` 는 식, `b` 는 조건식, `c` 는 명령이다. 프로그램 `prog` 는 전역 변수, 전역 배열(이름과 크기 식), 절차, `main` 으로 이루어진다. 명령은 15개가 있다(`skip`, `lassign`, `gassign`, `store`, `havocL`, `havocG`, `assert`, `assume`, `ret`, `retv`, `call`, `lcall`, `seq`, `ite`, `whileDo`). 표 2-1 은 이를 하는 일에 따라 묶은 것이다.

표 2-1. LHL 의 명령과 결함이 나는 경우

| 명령 | 하는 일 | 결함이 나는 경우 |
|---|---|---|
| `skip` | 아무 일도 하지 않음 | — |
| `x := e`, `gx := e` | 지역·전역 변수에 대입 | `e` 를 평가하다 난 결함 |
| `ga[e] := e` (`store`) | 전역 배열의 원소 하나에 씀, 길이는 바뀌지 않음 | 인덱스가 `[0, length)` 를 벗어나면 `writeOutOfBounds` |
| `havoc x`, `havoc gx` | 임의의 정수를 대입 | — |
| `assert b` | `b` 를 확인 | `b` 가 거짓이면 `assertionFailed` |
| `assume b` | `b` 가 거짓인 실행 경로는 고려하지 않음 | — |
| `ret`, `retv e` | 현재 절차에서 반환(`retv` 는 값 `e` 를 반환) | — |
| `call p(e,…)`, `x := call p(e,…)` | 절차 호출, 새 지역 상태에서 본체를 실행 | 정의되지 않은 이름이면 `undefinedProcedure`, 값을 반환하지 않고 끝난 절차의 값을 쓰면 `noReturnValue` |
| `c ; c`, `if`, `while` | 순차 실행, 조건 분기, 반복 | — |

`assert` 와 `assume` 은 조건이 거짓일 때가 다르다. `assert b` 는 결함 `assertionFailed` 를 낸다. `assume b` 는 그 실행 경로를 고려하지 않는다. 의미구조에 그 경우의 규칙이 없어서 그 경로에는 실행이 없다. `ret` 과 `retv e` 는 현재 절차에서 나가고, 맨 위에서는 `main` 을 끝낸다.

## 값과 상태

값은 모두 정수(`Int`)다. 비트 벡터 연산은 비트 수 `w` 를 갖고 Lean 의 `BitVec w` 로 계산하며 wrap-around 로 동작한다. 제한 없는 정수 연산(`intBinop`)에는 오버플로가 없다. 정수 나눗셈은 Lean 의 유클리드 나눗셈이고(`-7 / 2 = -4`), C 의 나눗셈은 `bvBinop w .sdiv` 로 나타낸다.

식별자는 지역 변수 `Var`, 전역 변수 `GVar`, 전역 배열 `GAVar`, 절차 `PName` 의 네 타입이다. 구문이 어느 쪽을 가리키는지를 타입으로 구분하므로 지역 변수와 전역 변수의 이름이 충돌하지 않는다. 배열은 전역 배열만 있고, C 프로그램을 옮길 때는 스택을 전역 배열 `mem` 에 둔다.

상태는 전역 상태와 지역 상태의 쌍 `⟨glob, loc⟩` 이다. 호출은 인자를 호출한 쪽의 상태에서 왼쪽부터 평가하고, 호출한 쪽의 전역 상태와 새 지역 상태에서 본체를 실행한다. 새 지역 상태에서 매개변수는 인자 값이고 나머지 지역 변수는 0 이다. 호출이 끝나면 실행을 마친 전역 상태와 호출한 쪽의 원래 `loc` 로 돌아온다.

식은 왼쪽부터 평가하고 처음 난 결함이 결과가 된다. `&&` 와 `||` 는 단락 평가를 한다. 그래서 `p < n && a[p] == x` 는 안전하다.

## 결함

실행 오류는 결함(fault) 7개로 나뉜다. `LHL/Core.lean` 의 이름과 보고서의 표기가 조금 다르다.

표 2-2. 결함 7개의 이름과 나는 경우

| 결함(`LHL/Core.lean`) | 보고서의 표기 | 나는 경우 |
|---|---|---|
| `divisionByZero` | `divByZero` | 0 으로 나누기 |
| `moduloByZero` | `modByZero` | 0 으로 나머지 연산 |
| `readOutOfBounds` | `oobRead` | 배열 범위 밖 읽기 |
| `writeOutOfBounds` | `oobWrite` | 배열 범위 밖 쓰기 |
| `assertionFailed` | `assertFailed` | 거짓인 `assert` |
| `noReturnValue` | `noReturnValue` | 값을 반환하지 않고 끝난 절차의 값을 사용 |
| `undefinedProcedure` | `undefinedProc` | 정의되지 않은 절차를 호출 |

산술 연산에서 나는 결함은 0 으로 나누기와 0 으로 나머지 연산뿐이다. 결함의 종류는 `Holds` 에 영향을 주지 않는다. 어떤 결함도 `Holds` 를 거짓으로 만들고, 종류는 진단과 반박, 원본과의 대조에 쓰기 위해 남긴 것이다.

결함 없이 끝난 실행의 결과는 `Exit` 로 나타낸다. `ok` 는 끝까지 실행한 경우이고 `ret` 은 `ret` 이나 `retv e` 로 반환한 경우다. 후조건은 `Exit` 위에서만 정의되므로 결함은 후조건을 만족할 수 없다. 값을 반환하지 않고 끝난 절차의 값을 쓰는 것을 결함 `noReturnValue` 로 둔 이유도 `LANGUAGE.md` 에 있다. C 에서 그런 값을 쓰는 것은 정의되지 않은 동작이다.

## Holds 명제

`../vendor/leanified-hoare-logic/docs/LANGUAGE.md` 93–104행

```lean
abbrev Assn := State → Prop
structure Spec where pre : Assn; post : State → Exit → Prop

def Safe F c σ Q := ∀ o, BigStep F c σ o → ∃ e, o = .ok e ∧ Q e

def IsEntryState prog σ : Prop := -- locals 0, globals arbitrary,
  -- every declared array has arbitrary contents and the length its size
  -- expression evaluates to (in σ's globals); undeclared arrays are empty

def Holds s prog : Prop :=
  ∃ proc, findProc prog.procs prog.main = some proc ∧
    ∀ σ₀, IsEntryState prog σ₀ → s.pre σ₀ → Safe prog.table proc.body σ₀ (s.post σ₀)
```

`Holds s prog` 는 두 가지를 함께 말한다. 전조건이 받아들인 진입 상태에서 시작한 어떤 실행도 결함을 내지 않는다. 그리고 끝나는 실행은 모두 후조건을 만족하는 `Exit` 로 끝난다. 후조건은 진입 상태와 `Exit` 를 함께 본다. 실행이 끝나는지는 이 명제가 말하지 않는다. 끝나지 않는 실행은 허용하고 결함은 허용하지 않는다.

진입 상태(`IsEntryState`)에서 지역 변수는 0 이고, 전역 변수와 선언한 배열의 내용은 임의의 값이며, 배열의 길이는 크기 식의 값이다. `LANGUAGE.md` 는 전역 변수와 배열의 내용이 프로그램의 입력이라고 적는다. 전조건과 후조건은 Lean 의 술어로 적는다.

`Holds` 는 `main` 이 있기를 요구한다(`∃ proc, …`). 그래서 `main` 이 없는 프로그램이 명세를 조건 없이 만족하는 일이 없다.

절차 하나의 명세는 `Contract` 로 적는다. 전조건과 후조건은 호출의 초기 상태 `(γ, args)`, 곧 호출한 쪽의 전역 상태와 인자 값을 본다. `ProcHolds` 는 호출이 만드는 진입 상태에서 그 절차의 본체를 실행한 것에 같은 `Safe` 를 요구한다. `main` 이 없는 라이브러리의 절차도 이것으로 명세를 적는다.

## 신뢰하는 파일

표 2-3. LHL 라이브러리의 파일과 신뢰 여부

| 파일 | 신뢰 | 내용 |
|---|---|---|
| `LHL/Core.lean` | 신뢰함 | 문법, 상태, 평가, 결함이 있는 big-step 의미구조, `Spec`·`Holds`, `Contract`·`ProcHolds`(정의만) |
| `LHL/Wf.lean` | 신뢰하지 않음 | well-formed 조건 `WfProgram`(의미구조는 이 조건에 의존하지 않음) |
| `LHL/WfCheck.lean` | 신뢰하지 않음 | `checkProgram`, `checkProgram p = true ↔ WfProgram p` 증명 |
| `LHL/Notation.lean` | 신뢰하지 않음 | 표기(`"x" ::= e`, `WHILE`, `CALL` 등) |
| `LHL/Interp.lean` | 신뢰하지 않음 | fuel 을 받는 인터프리터. 인터프리터의 결과와 `BigStep` 이 서로 일치함(soundness, completeness)을 증명 |

신뢰하는 파일은 `LHL/Core.lean` 하나이고 이 파일에는 정의만 있다. 식별자, 결함, 연산자와 그 뜻, 문법, 상태, 평가, `BigStep`, `Exit`, `Safe`, `IsEntryState`, `Spec`, `Holds`, `InitialState`, `Contract`, `ProcHolds` 다. 나머지는 신뢰하지 않고 Core 에 대해 증명한다.

well-formed 조건 `WfProgram` 도 신뢰하는 것에 들지 않는다. 의미구조가 모든 프로그램에서 정의되기 때문이다. 선언하지 않은 지역 변수는 0 으로 읽고, 선언하지 않은 배열은 길이가 0 이며, 정의되지 않은 이름의 호출은 결함 `undefinedProcedure` 다. 그래서 `Holds` 는 well-formed 가 아닌 프로그램에서도 같은 뜻을 갖는다. `checkProgram prog = true ↔ WfProgram prog` 가 증명되어 있어 구체적인 프로그램의 조건은 `by decide` 로 증명한다.

README 에 따르면 `LHL/Examples/` 에는 명세가 있는 예제 프로그램 12개와 검사기가 거부하는 프로그램 5개가 있다. 라이브러리는 `lake build` 로 빌드하고(Lean 4.35) 다른 의존성이 없다.

## 인터프리터와 반박

`LHL/Interp.lean` 의 인터프리터는 fuel 을 받아 실행하고 `Array` 를 직접 수정한다. 인터프리터의 결과와 `BigStep` 이 서로 일치한다는 것은 `LHL/Interp/Sound.lean` 과 `LHL/Interp/Complete.lean` 에 증명되어 있다. `havoc` 의 값은 주어진 값 목록에서 읽고, `assume false` 는 진행할 수 없는 경로로 보고한다.

반박은 이 인터프리터로 한다. 입력 하나를 골라 프로그램을 실행해 결함이나 후조건 위반에 이르는 것을 보이면 `¬ Holds spec prog` 가 증명된다. 반박이 네 방법에서 같은 이유는 [03-proof-methods.md](03-proof-methods.md) 에 있다.

## 동시성 확장

`concurrency/` 폴더는 별도의 Lean 라이브러리 `LHLConc` 이고 기본 빌드에 들지 않는다. 언어에 병렬 합성, atomic 블록, `await`, 순차 절차를 호출하는 스레드를 더하고, interleaving 의미구조와 rely-guarantee 논리를 정의한다. 이 논리로 증명한 것이 의미구조에서도 성립함(soundness)은 Lean 으로 증명되어 있다. README 는 이 논리로 재귀 병렬 quicksort 와 Dijkstra 등의 on-the-fly garbage collector(coarse, fine)를 안전하다고 증명했다고 적는다. 동시성 실험의 결과는 [05-experiments.md](05-experiments.md) 에 있다.

## 출처

- `../vendor/leanified-hoare-logic/docs/LANGUAGE.md`: Summary, L1~L11
- `../vendor/leanified-hoare-logic/README.md`: The language, Concurrency
- 기술 보고서 「Leanified Hoare Logic」: 2절(The LHL framework), 3절(LHL in Lean)
