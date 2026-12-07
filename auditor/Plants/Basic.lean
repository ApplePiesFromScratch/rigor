/-! Plants: each must audit with the axiom named beside it. -/
namespace Plants
theorem em (p : Prop) : p ∨ ¬p := Classical.em p                          -- Classical.choice
theorem unpaid : (2 : Nat) + 2 = 5 := sorry                               -- sorryAx
theorem by_simp (a : Nat) : 0 + a = a := by simp                          -- propext
theorem by_omega (a b : Nat) : a + b = b + a := by omega                  -- propext
theorem core_assoc (a b c : Nat) : a * b * c = a * (b * c) := Nat.mul_assoc a b c   -- propext
axiom quietly : (1 : Nat) = 2                                             -- itself, though unused
inductive V3 where | o | h | i
def min3 : V3 → V3 → V3                                                   -- propext: wildcard over constructors
  | .o, _ => .o
  | _, .o => .o
  | .h, _ => .h
  | _, .h => .h
  | .i, .i => .i
theorem min3_hh : min3 .h .h = .h := rfl
theorem getD_one : [5, 7].getD 1 0 = 7 := rfl                            -- propext: core List.getD's compiled match
end Plants
