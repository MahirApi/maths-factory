import MathsFactory.OeisA381079.ClaudeCount

/-!
Data check (claude family): the definition `a` of `Statement.lean` gives the entry's first 21
terms a(0..20) = 0, 1, 0, 0, 1, 1, 0, 3, 1, 3, 1, 2, 0, 7, 2, 6, 7, 11, 3, 19, 8.
-/

namespace MathsFactory.OeisA381079

theorem data_check : (List.range 21).map a =
    [0, 1, 0, 0, 1, 1, 0, 3, 1, 3, 1, 2, 0, 7, 2, 6, 7, 11, 3, 19, 8] := by
  rw [show a = fun n => ((enumAux n n 1).filter (fun l : List ℕ => decide (Good (l : Multiset ℕ)))).length
    from funext a_eq_length]
  decide +kernel

end MathsFactory.OeisA381079
