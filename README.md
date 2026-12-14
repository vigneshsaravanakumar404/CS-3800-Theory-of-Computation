# CS 3800: Theory of Computation

<div align="center">
  <img src="assets/banner.png" width="500" style="background-color: white;">
  <br><br>
  <h2>Theory of Computation</h2>
  <p><strong>4 Credit Hours | Khoury College of Computer Science</strong></p>
  <img src="https://img.shields.io/badge/LaTeX-008080?logo=latex&logoColor=white" alt="LaTeX">
  <img src="https://img.shields.io/badge/Overleaf-47A141?logo=overleaf&logoColor=white" alt="Overleaf">
</div>

## 📚 Course Overview

**CS 3800** introduces the theory behind computers and computing aimed at answering the question, “What are the capabilities and limitations of computers?” Covers automata theory, computability, and complexity. The automata theory portion includes finite automata, regular expressions, nondeterminism, nonregular languages, context-free languages, pushdown automata, and noncontext-free languages. The computability portion includes Turing machines, the Church-Turing thesis, decidable languages, and the Halting theorem. The complexity portion includes big-O and small-o notation, the classes P and NP, the P vs. NP question, and NP-completeness.

## 📋 Course Details

| Category                    | Information |
| :-------------------------- | :---------- |
| **Semester**                | Fall 2026 |
| **Instructor**              | Robin Walters |
| **Grade Earned**            | [In progress](GRADES.md) |
| **Languages / Tools**       | LaTeX (proof write-ups), Overleaf |
| **Textbook**                | Sipser, *Introduction to the Theory of Computation*, 3rd ed. ([Textbook/](Textbook/)) |

## ✨ Highlights

- [HW03 — NFAs and Closure Properties](Homeworks/HW03-NFAs-Regular-Closure/): epsilon-removal, subset construction and closure under star, with state diagrams.
- [HW05 — Turing Machines](Homeworks/HW05-Turing-Machines/): full formal TMs (every state and transition) plus proofs about TM variants.
- [HW09 — Mapping Reductions](Homeworks/HW09-Mapping-Reductions/): reductions from A_TM and HALT_TM, including a proof that a language and its complement are both unrecognizable.
- [HW10 — NP-Completeness](Homeworks/HW10-NP-Completeness/): NP-completeness proofs for INTPARTITION and DOUBLE-SAT via polynomial-time reductions.
- [Final review notes](Notes/): lecture-by-lecture notes and a condensed study sheet for the whole course, written in LaTeX.

## 🏛️ Repository Structure

| Folder | Contents |
| :----- | :------- |
| [Syllabus/](Syllabus/) | Syllabus (staff contacts redacted) |
| [Textbook/](Textbook/) | Sipser, 3rd edition (PDF) |
| [Lectures/](Lectures/) | Lecture slides 1-16, an in-class video and a lecture-notes transcription from Canvas |
| [Notes/](Notes/) | My final review notes and study sheet, plus a classmate's handwritten review notes |
| [Homeworks/](Homeworks/) | HW01-HW10: my LaTeX write-ups, handouts and official solutions |
| [Quizzes/](Quizzes/) | Q01-Q04 official solutions |
| [Exams/](Exams/) | Midterm solutions and my midterm prep notes |
| [GRADES.md](GRADES.md) | Scores, generated from `grades.csv` by `tools/make_grades.py` |

## 📝 Assignments

| Item | Topic | Score |
| :--- | :---- | :---- |
| [HW01](Homeworks/HW01-Sets-Strings-Proofs/) | Sets, strings and proof techniques | [20/20](GRADES.md) |
| [HW02](Homeworks/HW02-DFAs/) | DFAs and first NFAs | [20/20](GRADES.md) |
| [HW03](Homeworks/HW03-NFAs-Regular-Closure/) | NFAs and closure properties | [19/20](GRADES.md) |
| [HW04](Homeworks/HW04-Pumping-Lemma/) | Pumping lemma | [20/20](GRADES.md) |
| [HW05](Homeworks/HW05-Turing-Machines/) | Turing machines | [20/20](GRADES.md) |
| [HW06](Homeworks/HW06-TM-Variants-NTMs/) | Nondeterministic Turing machines | [20/20](GRADES.md) |
| [HW07](Homeworks/HW07-Decidability-Enumerators/) | Enumerators and decidability | [20/20](GRADES.md) |
| [HW08](Homeworks/HW08-Undecidability/) | Undecidability | [19.5/20](GRADES.md) |
| [HW09](Homeworks/HW09-Mapping-Reductions/) | Mapping reductions | [19/20](GRADES.md) |
| [HW10](Homeworks/HW10-NP-Completeness/) | P, NP and NP-completeness | [pending](GRADES.md) |
| [Quizzes](Quizzes/) | Q01-Q04 | [see GRADES.md](GRADES.md) |
| [Midterm](Exams/Midterm/) | Automata through Turing machines | [59/60](GRADES.md) |

---

<div align="center">
  <p><em>© Vignesh Saravanakumar 2026 | Northeastern University</em></p>
</div>
