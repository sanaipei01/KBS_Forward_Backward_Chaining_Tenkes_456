# KBS Forward and Backward Chaining
**Course Eligibility Expert System** — KBS_Forward_Backward_Chaining_Tenkes_456

---

## Problem Description
A rule-based expert system that determines if a student is eligible for university courses based on completed prerequisites and GPA, using Forward and Backward Chaining inference.

---

## Facts
Each student has:
- `name` – student name
- `completed_courses` – set of completed courses
- `GPA` – grade point average

---

## Rules

| Rule | Conditions | Conclusion |
|---|---|---|
| 1 | Programming I + Mathematics I | Data Structures |
| 2 | Data Structures + Computer Organization | Algorithms |
| 3 | Programming I + Statistics | Machine Learning Basics |
| 4 | GPA < 2.5 | Not eligible for advanced courses |
| 5 | Algorithms + GPA ≥ 3.0 | Advanced AI |

---

## Forward Chaining
Starts from known facts, repeatedly applies rules, and derives all possible conclusions until no new facts can be inferred (data-driven).

---

## Backward Chaining
Starts from a goal query and works backwards through rules to check if the goal can be proved from known facts (goal-driven). Returns **PROVED** or **NOT PROVED**.

---

## How to Run
```bash
python "forward_backward_chaining assignment.py"
```
Runs 3 test cases automatically, then offers interactive mode.

---

## Author
**Tenkes — ID: ...456**