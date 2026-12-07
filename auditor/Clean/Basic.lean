/-! Clean: declarations that must audit with no axioms. -/
namespace Clean
theorem zero_add : ∀ n : Nat, 0 + n = n
  | 0 => rfl
  | n + 1 => congrArg Nat.succ (zero_add n)
theorem succ_add (m : Nat) : ∀ n : Nat, (m + 1) + n = (m + n) + 1
  | 0 => rfl
  | n + 1 => congrArg Nat.succ (succ_add m n)
theorem add_comm (m : Nat) : ∀ n : Nat, m + n = n + m
  | 0 => (zero_add m).symm
  | n + 1 => (congrArg Nat.succ (add_comm m n)).trans (succ_add n m).symm
inductive V3 where | o | h | i
/-- every cell written out -/
def min3 : V3 → V3 → V3
  | .o, .o => .o | .o, .h => .o | .o, .i => .o
  | .h, .o => .o | .h, .h => .h | .h, .i => .h
  | .i, .o => .o | .i, .h => .h | .i, .i => .i
theorem min3_hh : min3 .h .h = .h := rfl
/-- a lookup with every case written -/
def at' : List Nat → Nat → Nat
  | [], 0 => 0
  | [], _ + 1 => 0
  | a :: _, 0 => a
  | _ :: l, n + 1 => at' l n
theorem at'_one : at' [5, 7] 1 = 7 := rfl
theorem small : 2 * 3 = 6 := by decide
end Clean
