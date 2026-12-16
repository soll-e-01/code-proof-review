/-
The native-run check's encoding side: `prog` and `spec` repeated from
`../Verify.lean`, run over `cases.txt` (the file named by `DIFFTEST_CASES`)
with the compiled interpreter (`Program.exec`).
Not the checked file: `#eval` is allowed here.
-/
import LHL.Notation
import LHL.WfCheck
import LHL.Interp.Program
import LHL.Interp.Entry

namespace BreezeRuns.Transfer

open LHL LHL.Interp

/-! ## Encoding

`transfer(bal, src, dst, amount)` becomes a procedure over the global array `bal`.
Python reads both balances first (`new_src`, `new_dst`) and then stores them, and the
encoding keeps that order. The source has no entry point, so `main` is a harness that
calls `transfer` on the input globals `src_in`, `dst_in`, `amount_in` (a global may not
share a parameter's name). `n` is the length of `bal`. -/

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

example : checkProgram prog = true := by decide

/-! ## Specification

Docstring: "Requires 0 <= src < len(bal), 0 <= dst < len(bal), 0 <= amount <= bal[src],
and every balance non-negative. Afterwards the sum of all balances is unchanged and no
balance is negative." -/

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

instance (σ : State) : Decidable (spec.pre σ) := by unfold spec; exact inferInstance
instance (σ : State) (e : Exit) : Decidable (spec.post σ e) := by
  unfold spec; exact inferInstance

def fmt (xs : List Int) : String := "[" ++ " ".intercalate (xs.map toString) ++ "]"

/-- One case: `n bal_0 … bal_{n-1} src dst amount`. -/
def runCase (xs : List Int) : String :=
  let n := (xs.headD 0).toNat
  let bal := (xs.drop 1).take n
  let gvals : List (GVar × Int) :=
    List.zip [GVar.mk "n", GVar.mk "src_in", GVar.mk "dst_in", GVar.mk "amount_in"]
      ((n : Int) :: xs.drop (1 + n))
  let contents : List (GAVar × Array Int) := [(GAVar.mk "bal", bal.toArray)]
  let σ := (entryState prog gvals contents).toState
  match prog.exec 1000 gvals contents with
  | .done (.ok e, _) =>
      let e := e.toExit
      let sp := if decide (spec.pre σ) then
          (if decide (spec.post σ e) then "pre, post hold" else "post FAILS")
        else "pre fails"
      s!"{fmt xs} => {fmt (e.state.arr "bal")} | spec: {sp}"
  | .done (.error _, _) => s!"{fmt xs} => FAULT | spec: no final state"
  | _ => s!"{fmt xs} => NOFUEL | spec: no final state"

def runAll : IO Unit := do
  let path ← IO.getEnv "DIFFTEST_CASES"
  let s ← IO.FS.readFile (path.getD "cases.txt")
  for l in (s.splitOn "\n").dropLast do
    unless l.startsWith "#" do
      IO.println (runCase ((l.splitOn " ").filterMap String.toInt?))

#eval runAll

end BreezeRuns.Transfer
