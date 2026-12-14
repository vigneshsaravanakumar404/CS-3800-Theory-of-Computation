# Midterm 1 — Things to Memorize

Running list. Turned into a one-page memorization sheet before the exam.

## Turing Machines

1. **Transition function:** δ : Q × Γ → Q × Γ × {L, R}
   - In: (current state, symbol under the head). Out: (next state, symbol to write, move left or right).

2. **Left-end rule:** if the head is on the leftmost cell (cell 0) and δ says L, the head **stays on cell 0**.
   - The tape is one-way infinite (only to the right), so the head can't fall off the left end. No crash, no error.
   - The write and the state change still happen; only the move is cancelled.
