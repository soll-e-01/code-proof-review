/-
Spec check for the transfer example. This is not a breeze run and `breeze_check.py` does not
read it: it is a plain Lean file, compiled from the skill's `breeze/lean` package with
`lake env lean`, that checks two claims about the specs the breeze runs used.

* Spec ① is the `spec` of the runs `transfer` and `transfer_fixed` (docstring sentences 2
  and 3). Spec ② is the `spec` of the run `transfer_fixed_spec2` (sentences 1 to 3). Both
  are copied here word for word.
* A `transfer` whose body does nothing (`SKIP`) meets spec ①: `noop_meets_spec1`.
* The same procedure does not meet spec ②: `noop_fails_spec2`, by one run of the reference
  interpreter on the first test's input, `transfer([5, 0], 0, 1, 3)`, which leaves `[5, 0]`.
-/
import LHL.Notation
import LHL.WfCheck
import LHL.Interp.Sound
import LHL.Interp.Entry
import LHL.WP.WPHelpers
import LHL.WP.WPSoundAndComplete

namespace TransferSpecCheck

open LHL LHL.Interp LHL.WP

/-- A `transfer` that does nothing. -/
def transfer : Proc where
  params := ["src", "dst", "amount"]
  locals := []
  body := SKIP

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

/-- Spec ①, as in `transfer_fixed/Verify.lean`. -/
def spec1 : Spec where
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

/-- Spec ②, as in `transfer_fixed_spec2/Verify.lean`. -/
def spec2 : Spec where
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

def input (bal : List Int) (s d m : Int) : State :=
  mkEntry prog (vals [("n", (bal.length : Int)), ("src_in", s), ("dst_in", d), ("amount_in", m)])
    (arrs [("bal", bal)])

def result (bal : List Int) (s d m : Int) : Option (List Int) :=
  match runMain prog 100 (input bal s d m) [] with
  | .done (.ok e, _) => some (e.state.arr "bal")
  | _ => none

/-- Nothing moves: the first test expects `[2, 3]`. -/
example : result [5, 0] 0 1 3 = some [5, 0] := by decide

/-- Spec ① accepts the unchanged `bal` for the first test; spec ② rejects it. -/
example : spec1.post (input [5, 0] 0 1 3) (.ok ((input [5, 0] 0 1 3).updArr "bal" [5, 0])) := by
  simp only [spec1]; decide
example : ¬ spec2.post (input [5, 0] 0 1 3) (.ok ((input [5, 0] 0 1 3).updArr "bal" [5, 0])) := by
  simp only [spec2]; decide

/-! ## The do-nothing `transfer` meets spec ① -/

def Requires (l : List Int) (s d m : Int) : Prop :=
  0 ≤ s ∧ s < l.length ∧ 0 ≤ d ∧ d < l.length ∧ 0 ≤ m ∧ m ≤ l[s.toNat]?.getD 0 ∧
    ∀ k, k < l.length → 0 ≤ l[k]?.getD 0

def Ensures (l l' : List Int) : Prop :=
  l'.sum = l.sum ∧ ∀ k, k < l'.length → 0 ≤ l'[k]?.getD 0

def transferSpec : Contract :=
  .void (fun i => Requires (i.1.arrs "bal") (i.2.headD 0) (i.2.tail.headD 0) (i.2.tail.tail.headD 0))
    fun i γ' => Ensures (i.1.arrs "bal") (γ'.arrs "bal")

def specs : List (PName × Contract) := [("transfer", transferSpec)]

theorem body_transfer :
    ProcWp (specContracts prog.table specs) transferSpec prog.table "transfer" := by
  refine ⟨transfer, rfl, fun ⟨γ, vs⟩ hlen hpre => ?_⟩
  match vs, hlen with
  | [s, d, m], _ =>
    have hr : Requires (γ.arrs "bal") s d m := hpre
    obtain ⟨hs0, hsn, hd0, hdn, hm0, hms, hnn⟩ := hr
    simp only [transfer]
    wp_steps
    simp only [transferSpec, void_post_ok]
    exact ⟨rfl, hnn⟩

theorem bodies (p : PName) (s : Contract) (hs : specOf specs p = some s) :
    ProcWp (specContracts prog.table specs) s prog.table p := by
  simp only [specs, specOf] at hs
  split at hs
  · cases hs; subst_vars; exact body_transfer
  · cases hs

theorem noop_meets_spec1 : Holds spec1 prog := by
  refine holds_of_specs (specs := specs) bodies ⟨_, rfl, fun σ₀ hentry hpre => ?_⟩
  obtain ⟨gv, contents, rfl, hlen⟩ := hentry
  have hbal := hlen "bal"
  simp [prog, findSize, evalExpr] at hbal
  simp only [spec1, gv_def, arr_def] at hpre
  obtain ⟨hn, hs0, hsn, hd0, hdn, hm0, hms, hnn⟩ := hpre
  simp only [main]
  wp_call
  case pre =>
    simp only [List.headD_cons, List.tail_cons]
    have hL : ((contents "bal").length : Int) = gv "n" := by
      rw [hbal]; exact Int.toNat_of_nonneg hn
    clear hbal hlen
    exact ⟨hs0, by omega, hd0, by omega, hm0, hms, hnn⟩
  case post =>
    intro γ' h
    exact h

/-! ## The do-nothing `transfer` does not meet spec ② -/

theorem noop_fails_spec2 : ¬ Holds spec2 prog := by
  apply not_holds_of_runMain (n := 100) (hs := [])
    (gv := vals [("n", 2), ("src_in", 0), ("dst_in", 1), ("amount_in", 3)])
    (contents := arrs [("bal", [5, 0])])
    (bad := fun e => decide ((e.state.arr "bal")[0]?.getD 0 ≠ 2))
  · rfl
  · simp only [spec2]; decide
  · intro e hb hpost
    have h1 : (e.state.arr "bal")[0]?.getD 0 ≠ 2 := of_decide_eq_true hb
    simp only [spec2] at hpost
    have h2 := hpost.2.2.2 0 (by decide)
    apply h1
    rw [h2]
    decide
  · decide

#print axioms noop_meets_spec1
#print axioms noop_fails_spec2

end TransferSpecCheck

/-! ## The defective `transfer` of `transfer.py` against spec ②

The encoding of the run `transfer` (both balances read before either store), checked here
against spec ② with the witness that refuted it against spec ①. -/

namespace TransferSpecCheckBuggy

open LHL LHL.Interp LHL.WP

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

theorem buggy_fails_spec2 : ¬ Holds TransferSpecCheck.spec2 prog := by
  apply not_holds_of_runMain (n := 100) (hs := [])
    (gv := vals [("n", 2), ("src_in", 0), ("dst_in", 0), ("amount_in", 3)])
    (contents := arrs [("bal", [5, 0])])
    (bad := fun e => decide ((e.state.arr "bal").sum ≠ 5))
  · rfl
  · simp only [TransferSpecCheck.spec2]; decide
  · intro e hb hpost
    have h1 : (e.state.arr "bal").sum ≠ 5 := of_decide_eq_true hb
    have h0 : ((mkEntry prog (vals [("n", 2), ("src_in", 0), ("dst_in", 0), ("amount_in", 3)])
        (arrs [("bal", [5, 0])])).arr "bal").sum = 5 := by decide
    simp only [TransferSpecCheck.spec2] at hpost
    exact h1 (hpost.1.trans h0)
  · decide

#print axioms buggy_fails_spec2

end TransferSpecCheckBuggy
