import Std
/- Finite support arguments for binary stabilizers, with the classical
   distance and the syndrome exclusions stated explicitly as hypotheses. -/
namespace Support
abbrev Word := List (Bool × Bool)
def count (f : Bool × Bool → Bool) : Word → Nat
| [] => 0
| p :: ps => (if f p then 1 else 0) + count f ps
def x := count Prod.fst
def z := count Prod.snd
def y := count (fun p => xor p.1 p.2)
def w := count (fun p => p.1 || p.2)
theorem twice (u : Word) : 2 * w u = x u + z u + y u := by
  unfold w x z y
  induction u with
  | nil => rfl
  | cons p ps ih =>
    rcases p with ⟨a,b⟩
    cases a <;> cases b <;> simp [count] <;> omega

def PureCase (u : Word) : Prop :=
  x u = 0 ∨ z u = 0 ∨ y u = 0

theorem nonzeroSites (u : Word) (h : PureCase u → 8 ≤ w u)
    (m : ¬PureCase u → 5 ≤ x u ∧ 5 ≤ z u ∧ 5 ≤ y u) : 8 ≤ w u := by
  by_cases hp : PureCase u
  · exact h hp
  have := m hp
  have he := twice u
  omega

def Even4 (v : Nat) : Prop := v = 4 ∨ 6 ≤ v
theorem affineSites (u : Word) (h : PureCase u → 8 ≤ w u)
    (m : ¬PureCase u → Even4 (x u) ∧ Even4 (z u) ∧ Even4 (y u))
    (xy : x u = 4 → y u ≠ 4) (xz : x u = 4 → z u ≠ 4)
    (yz : y u = 4 → z u ≠ 4) : 8 ≤ w u := by
  by_cases hp : PureCase u
  · exact h hp
  have hh := m hp
  unfold Even4 at hh
  have he := twice u
  omega

theorem threeOrbit {α : Type} (T : α → α) (W : α → Prop)
    (avoid : ∀ a, W a → ¬W (T a)) (order : ∀ a, T (T (T a)) = a)
    (u : Word) (a : α) (hx : x u = 4 → W a) (hz : z u = 4 → W (T a))
    (hy : y u = 4 → W (T (T a))) (h : PureCase u → 8 ≤ w u)
    (m : ¬PureCase u → Even4 (x u) ∧ Even4 (z u) ∧ Even4 (y u)) : 8 ≤ w u := by
  apply affineSites u h m
  · intro i j
    have hh := avoid _ (hy j)
    rw [order] at hh
    exact hh (hx i)
  · exact fun i j => avoid _ (hx i) (hz j)
  · exact fun i j => avoid _ (hz j) (hy i)

theorem missingCost (k : Nat) (h : 2 ≤ k) :
    24 * 2^k ≤ (2^k - 1) * 32 := by
  have h4 : 4 ≤ 2^k := Nat.pow_le_pow_right (by decide : 0 < 2) h
  omega
end Support
