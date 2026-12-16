/-
Breeze run `transfer_fixed_spec2` (sequential semantics, key `wp`): `transfer_fixed.py`,
function `transfer`, against a spec that also states sentence 1 of the docstring.
-/
import LHL.Notation
import LHL.WfCheck
import LHL.Interp.Sound
import LHL.Interp.Entry
import LHL.WP.WPHelpers
import LHL.WP.WPSoundAndComplete

namespace BreezeRuns.TransferFixedSpec2

open LHL LHL.Interp LHL.WP

/-! ## Encoding

The same encoding as the run `../transfer_fixed/`. `transfer(bal, src, dst, amount)`
becomes a procedure over the global array `bal`. Each store reads its balance at the
moment it runs: `bal[src]` is stored first, and `bal[dst]` is read after that store, as
in Python. The source has no entry point, so `main` is a harness that calls `transfer` on
the input globals `src_in`, `dst_in`, `amount_in`. `n` is the length of `bal`. -/

def transfer : Proc where
  params := ["src", "dst", "amount"]
  locals := []
  body :=
    "bal" ⟦V "src"⟧ ::= A "bal" (V "src") - V "amount" ;;
    "bal" ⟦V "dst"⟧ ::= A "bal" (V "dst") + V "amount"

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

Docstring: "Move `amount` from account `src` to account `dst`. Requires 0 <= src < len(bal),
0 <= dst < len(bal), 0 <= amount <= bal[src], and every balance non-negative. Afterwards
the sum of all balances is unchanged and no balance is negative."

`pre` is sentence 2, as in `../transfer_fixed/`. `post` keeps sentence 3 as that run wrote
it and adds sentence 1: `bal` keeps its length, and each balance afterwards is its value
before, less `amount` if it is the source account, plus `amount` if it is the destination
account. With `src = dst` the account loses `amount` and gains it back. -/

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

/-! ## Checks against the tests

The reference interpreter reproduces the three tests of `tests.json`. `post` accepts each
expected result. It rejects a `bal` left as it was (`[5, 0]` for the first test), which the
spec of `../transfer_fixed/` accepts, and the other wrong results that run rejected. -/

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
example : result [5, 0] 0 0 3 = some [5, 0] := by decide

example : spec.pre (input [5, 0] 0 1 3) := by simp only [spec]; decide
example : spec.post (input [5, 0] 0 1 3) (.ok ((input [5, 0] 0 1 3).updArr "bal" [2, 3])) := by
  simp only [spec]; decide
example : ¬ spec.post (input [5, 0] 0 1 3) (.ok ((input [5, 0] 0 1 3).updArr "bal" [5, 0])) := by
  simp only [spec]; decide
example : ¬ spec.post (input [5, 0] 0 1 3) (.ok ((input [5, 0] 0 1 3).updArr "bal" [2, 0])) := by
  simp only [spec]; decide
example : ¬ spec.post (input [5, 0] 0 1 3) (.ok ((input [5, 0] 0 1 3).updArr "bal" [5, 3])) := by
  simp only [spec]; decide
example : ¬ spec.post (input [5, 0] 0 1 3) (.ok ((input [5, 0] 0 1 3).updArr "bal" [3, 2])) := by
  simp only [spec]; decide
example : spec.post (input [4, 6, 1] 2 0 1) (.ok ((input [4, 6, 1] 2 0 1).updArr "bal" [5, 6, 0])) := by
  simp only [spec]; decide
example : ¬ spec.post (input [4, 6, 1] 2 0 1) (.ok ((input [4, 6, 1] 2 0 1).updArr "bal" [5, 6, 1])) := by
  simp only [spec]; decide
example : spec.post (input [7] 0 0 0) (.ok ((input [7] 0 0 0).updArr "bal" [7])) := by
  simp only [spec]; decide
example : spec.post (input [5, 0] 0 0 3) (.ok ((input [5, 0] 0 0 3).updArr "bal" [5, 0])) := by
  simp only [spec]; decide
example : ¬ spec.post (input [5, 0] 0 0 3) (.ok ((input [5, 0] 0 0 3).updArr "bal" [8, 0])) := by
  simp only [spec]; decide

/-! ## Proof

`transfer` is proved once against a contract that restates sentences 1 to 3 for one
call; `main`'s only command is that call. -/

/-- Sentence 2 for one call, `l` being `bal` at the call. -/
def Requires (l : List Int) (s d m : Int) : Prop :=
  0 ≤ s ∧ s < l.length ∧ 0 ≤ d ∧ d < l.length ∧ 0 ≤ m ∧ m ≤ l[s.toNat]?.getD 0 ∧
    ∀ k, k < l.length → 0 ≤ l[k]?.getD 0

/-- Sentences 3 and 1 for one call, from `bal` before (`l`) to `bal` after (`l'`). -/
def Ensures (l l' : List Int) (s d m : Int) : Prop :=
  l'.sum = l.sum ∧ (∀ k, k < l'.length → 0 ≤ l'[k]?.getD 0) ∧ l'.length = l.length ∧
    ∀ k, k < l.length →
      l'[k]?.getD 0 = l[k]?.getD 0 - (if (k : Int) = s then m else 0) + (if (k : Int) = d then m else 0)

/-- The two stores on a list: the first takes `m` from index `s`; the second adds `m`
at index `d` to the value the first left there. -/
theorem two_stores {l : List Int} {s d m : Int} (h : Requires l s d m) :
    Ensures l ((l.set s.toNat (l[s.toNat]?.getD 0 - m)).set d.toNat
      ((l.set s.toNat (l[s.toNat]?.getD 0 - m))[d.toNat]?.getD 0 + m)) s d m := by
  obtain ⟨hs0, hsn, hd0, hdn, hm0, hms, hnn⟩ := h
  have hs : s.toNat < l.length := by omega
  have hd : d.toNat < l.length := by omega
  obtain ⟨a, ha⟩ : ∃ a, l[s.toNat]?.getD 0 = a := ⟨_, rfl⟩
  rw [ha] at hms ⊢
  obtain ⟨l1, hl1⟩ : ∃ l1, l.set s.toNat (a - m) = l1 := ⟨_, rfl⟩
  rw [hl1]
  have hlen1 : l1.length = l.length := by rw [← hl1]; exact LHL.Lib.length_set
  have hsum1 : l1.sum = l.sum - m := by
    rw [← hl1, LHL.Lib.sum_set hs, ha]; omega
  have hget1 : ∀ k, l1[k]?.getD 0 = if s.toNat = k then a - m else l[k]?.getD 0 := by
    intro k
    rw [← hl1, LHL.Lib.getD_set]
    by_cases hk : s.toNat = k
    · rw [if_pos ⟨hk, hs⟩, if_pos hk]
    · rw [if_neg (fun h => hk h.1), if_neg hk]
  have hnn1 : ∀ k, k < l1.length → 0 ≤ l1[k]?.getD 0 := by
    intro k hk
    rw [hlen1] at hk
    rw [hget1]
    split
    · omega
    · exact hnn k hk
  obtain ⟨b, hb⟩ : ∃ b, l1[d.toNat]?.getD 0 = b := ⟨_, rfl⟩
  have hd1 : d.toNat < l1.length := by omega
  have hb0 : 0 ≤ b := by rw [← hb]; exact hnn1 _ hd1
  rw [hb]
  refine ⟨?_, ?_, ?_, ?_⟩
  · rw [LHL.Lib.sum_set hd1, hsum1, hb]; omega
  · intro k hk
    rw [LHL.Lib.length_set] at hk
    rw [LHL.Lib.getD_set]
    split
    · omega
    · exact hnn1 k hk
  · rw [LHL.Lib.length_set, hlen1]
  · intro k hk
    have hk1 : k < l1.length := by omega
    have e1 : ((k : Int) = s) ↔ s.toNat = k := by omega
    have e2 : ((k : Int) = d) ↔ d.toNat = k := by omega
    have hb' := hb
    rw [hget1] at hb'
    rw [LHL.Lib.getD_set, hget1]
    simp only [e1, e2]
    by_cases hkd : d.toNat = k <;> by_cases hks : s.toNat = k <;>
      simp only [hkd, hks, hk1, eq_self_iff_true, and_self, and_true, true_and, and_false,
        false_and, ite_true, ite_false] at ha hb' ⊢ <;> omega

def transferSpec : Contract :=
  .void (fun i => Requires (i.1.arrs "bal") (i.2.headD 0) (i.2.tail.headD 0) (i.2.tail.tail.headD 0))
    fun i γ' => Ensures (i.1.arrs "bal") (γ'.arrs "bal") (i.2.headD 0) (i.2.tail.headD 0)
      (i.2.tail.tail.headD 0)

def specs : List (PName × Contract) := [("transfer", transferSpec)]

theorem body_transfer :
    ProcWp (specContracts prog.table specs) transferSpec prog.table "transfer" := by
  refine ⟨transfer, rfl, fun ⟨γ, vs⟩ hlen hpre => ?_⟩
  match vs, hlen with
  | [s, d, m], _ =>
    have hr : Requires (γ.arrs "bal") s d m := hpre
    have hr' := hr
    obtain ⟨hs0, hsn, hd0, hdn, hm0, hms, hnn⟩ := hr'
    simp only [transfer]
    wp_steps [hs0, hd0]
    -- what is left is the contract's postcondition on the final `bal`; `two_stores`
    -- states it for the same list, and `wp_eval` brings both to one form
    simp only [transferSpec, void_post_ok]
    have h := two_stores hr
    wp_eval at h ⊢
    exact h

theorem bodies (p : PName) (s : Contract) (hs : specOf specs p = some s) :
    ProcWp (specContracts prog.table specs) s prog.table p := by
  simp only [specs, specOf] at hs
  split at hs
  · cases hs; subst_vars; exact body_transfer
  · cases hs

theorem transfer_ok : Holds spec prog := by
  refine holds_of_specs (specs := specs) bodies ⟨_, rfl, fun σ₀ hentry hpre => ?_⟩
  obtain ⟨gv, contents, rfl, hlen⟩ := hentry
  have hbal := hlen "bal"
  simp [prog, findSize, evalExpr] at hbal
  simp only [spec, gv_def, arr_def] at hpre
  obtain ⟨hn, hs0, hsn, hd0, hdn, hm0, hms, hnn⟩ := hpre
  simp only [main]
  wp_call
  -- the call's arguments meet sentence 2 as `Requires` states it (`n` is `len(bal)`)
  case pre =>
    simp only [List.headD_cons, List.tail_cons]
    have hL : ((contents "bal").length : Int) = gv "n" := by
      rw [hbal]; exact Int.toNat_of_nonneg hn
    clear hbal hlen
    exact ⟨hs0, by omega, hd0, by omega, hm0, hms, hnn⟩
  -- whatever `bal` the call leaves, `Ensures` is `spec.post` for it
  case post =>
    intro γ' h
    exact h

end BreezeRuns.TransferFixedSpec2
