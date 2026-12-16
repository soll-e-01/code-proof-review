/-
Breeze run `transfer` (sequential semantics, key `wp`): `transfer.py`, function `transfer`.
-/
import LHL.Notation
import LHL.WfCheck
import LHL.Interp.Sound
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

/-! ## Checks against the tests

The reference interpreter reproduces the three tests of `tests.json`; `post` accepts each
expected result and rejects a plausible wrong one. -/

def input (bal : List Int) (s d m : Int) : State :=
  mkEntry prog (vals [("n", (bal.length : Int)), ("src_in", s), ("dst_in", d), ("amount_in", m)])
    (arrs [("bal", bal)])

/-- `bal` after running `main` from `input bal s d m`, or `none` on a fault. -/
def result (bal : List Int) (s d m : Int) : Option (List Int) :=
  match runMain prog 100 (input bal s d m) [] with
  | .done (.ok e, _) => some (e.state.arr "bal")
  | _ => none

example : result [5, 0] 0 1 3 = some [2, 3] := by decide
example : result [4, 6, 1] 2 0 1 = some [5, 6, 0] := by decide
example : result [7] 0 0 0 = some [7] := by decide

example : spec.pre (input [5, 0] 0 1 3) := by simp only [spec]; decide
example : spec.post (input [5, 0] 0 1 3) (.ok ((input [5, 0] 0 1 3).updArr "bal" [2, 3])) := by
  simp only [spec]; decide
example : ¬ spec.post (input [5, 0] 0 1 3) (.ok ((input [5, 0] 0 1 3).updArr "bal" [2, 0])) := by
  simp only [spec]; decide
example : ¬ spec.post (input [5, 0] 0 1 3) (.ok ((input [5, 0] 0 1 3).updArr "bal" [5, 3])) := by
  simp only [spec]; decide
example : spec.post (input [4, 6, 1] 2 0 1) (.ok ((input [4, 6, 1] 2 0 1).updArr "bal" [5, 6, 0])) := by
  simp only [spec]; decide
example : ¬ spec.post (input [4, 6, 1] 2 0 1) (.ok ((input [4, 6, 1] 2 0 1).updArr "bal" [5, 6, 1])) := by
  simp only [spec]; decide

/-! ## Proof

Refutation first: the same account as source and destination. From `bal = [5, 0]`,
`src = dst = 0`, `amount = 3`, the run ends with `bal = [8, 0]`: the total grows from 5 to 8. -/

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

end BreezeRuns.Transfer
