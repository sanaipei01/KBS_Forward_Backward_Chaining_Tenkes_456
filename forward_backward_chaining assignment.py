# ===============================
# Course Eligibility Expert System
# Forward and Backward Chaining
# ===============================

# -------------------------------
# Predefined Rules
# -------------------------------
rules = [
    {"id": 1, "conditions": {"Programming I", "Mathematics I"},         "conclusion": "Data Structures"},
    {"id": 2, "conditions": {"Data Structures", "Computer Organization"},"conclusion": "Algorithms"},
    {"id": 3, "conditions": {"Programming I", "Statistics"},            "conclusion": "Machine Learning Basics"},
    {"id": 4, "conditions": {"GPA < 2.5"},                              "conclusion": "Not eligible for advanced courses"},
    {"id": 5, "conditions": {"Algorithms", "GPA >= 3.0"},               "conclusion": "Advanced AI"},
]

# -------------------------------
# Test Cases (3 required students)
# -------------------------------
test_students = [
    {
        "name": "Alice",
        "completed_courses": {"Programming I", "Statistics"},
        "GPA": 3.2
    },
    {
        "name": "Bob",
        "completed_courses": {"Programming I", "Mathematics I", "Computer Organization"},
        "GPA": 3.5
    },
    {
        "name": "Carol",
        "completed_courses": {"Programming I", "Mathematics I", "Computer Organization", "Statistics"},
        "GPA": 2.3
    },
]

# -------------------------------
# Helper: Evaluate GPA conditions
# -------------------------------
def check_gpa_condition(student: dict, condition: str) -> bool:
    """Evaluate a GPA-based condition string against a student's GPA."""
    if "<" in condition and ">=" not in condition:
        gpa_limit = float(condition.split("<")[1].strip())
        return student["GPA"] < gpa_limit
    elif ">=" in condition:
        gpa_limit = float(condition.split(">=")[1].strip())
        return student["GPA"] >= gpa_limit
    return False

# -------------------------------
# Forward Chaining
# -------------------------------
def forward_chaining(student: dict) -> set:
    """
    Data-driven inference: start from known facts, repeatedly apply rules,
    derive all possible conclusions until no new facts can be inferred.
    Returns the set of all newly inferred facts.
    """
    # Work on a copy so we don't mutate the original student dict
    known = set(student["completed_courses"])
    inferred = set()
    changed = True

    print(f"\n  Initial facts      : {sorted(known)}")
    print(f"  GPA                : {student['GPA']}")
    print(f"\n  --- Forward Chaining Inference ---")

    while changed:
        changed = False
        for rule in rules:
            conclusion = rule["conclusion"]

            # Skip rules whose conclusion is already known
            if conclusion in known:
                continue

            # Check every condition in this rule
            all_conditions_met = True
            for cond in rule["conditions"]:
                if "GPA" in cond:
                    if not check_gpa_condition(student, cond):
                        all_conditions_met = False
                        break
                elif cond not in known:
                    all_conditions_met = False
                    break

            if all_conditions_met:
                # Fire the rule: add conclusion immediately so later rules can use it
                known.add(conclusion)
                inferred.add(conclusion)
                changed = True  # Signal another pass is needed
                print(f"  Rule {rule['id']} fired  : {rule['conditions']} → {conclusion}")

    eligible = {c for c in inferred if "Not eligible" not in c}
    print(f"\n  Final eligible courses: {sorted(eligible) if eligible else 'None'}")
    return inferred


# -------------------------------
# Backward Chaining
# -------------------------------
def backward_chaining(student: dict, goal: str, inferred: set = None, depth: int = 0) -> bool:
    """
    Goal-driven inference: start from a target goal, work backwards through
    rules to determine if the goal can be proved from known facts.
    inferred: set of facts already derived by forward chaining (optional).
    """
    if inferred is None:
        inferred = set()

    indent = "    " * depth

    print(f"{indent}Trying to prove: '{goal}'")

    # Base case 1: goal is already a completed course
    if goal in student["completed_courses"]:
        print(f"{indent}✓ '{goal}' is already completed by {student['name']}.")
        return True

    # Base case 2: goal was already inferred (e.g. by forward chaining)
    if goal in inferred:
        print(f"{indent}✓ '{goal}' was previously inferred.")
        return True

    # Search rules whose conclusion matches the goal
    matching_rules = [r for r in rules if r["conclusion"] == goal]

    if not matching_rules:
        print(f"{indent}✗ No rule has '{goal}' as conclusion.")
        return False

    for rule in matching_rules:
        print(f"{indent}Trying Rule {rule['id']}: {rule['conditions']} → {goal}")
        all_met = True

        for cond in rule["conditions"]:
            if "GPA" in cond:
                if not check_gpa_condition(student, cond):
                    print(f"{indent}  ✗ GPA condition '{cond}' NOT MET (GPA={student['GPA']})")
                    all_met = False
                    break
                else:
                    print(f"{indent}  ✓ GPA condition '{cond}' MET (GPA={student['GPA']})")
            else:
                # Recursively try to prove this sub-condition
                if not backward_chaining(student, cond, inferred, depth + 1):
                    all_met = False
                    break

        if all_met:
            print(f"{indent}✓ PROVED: '{goal}' via Rule {rule['id']}")
            return True
        else:
            print(f"{indent}✗ Rule {rule['id']} failed for '{goal}'")

    print(f"{indent}✗ NOT PROVED: '{goal}'")
    return False


# -------------------------------
# Run a single student test case
# -------------------------------
def run_student(student: dict, bc_query: str):
    print("=" * 60)
    print(f"  Student : {student['name']}")
    print(f"  Courses : {sorted(student['completed_courses'])}")
    print(f"  GPA     : {student['GPA']}")
    print("=" * 60)

    # Forward chaining
    inferred = forward_chaining(student)

    # Backward chaining
    print(f"\n  --- Backward Chaining Query ---")
    print(f"  Is {student['name']} eligible for '{bc_query}'?\n")
    result = backward_chaining(student, bc_query, inferred)
    print(f"\n  Result: {'PROVED ✓' if result else 'NOT PROVED ✗'}")
    print()


# -------------------------------
# Interactive Mode (Bonus)
# -------------------------------
def interactive_mode():
    print("\n=== Interactive Mode ===\n")
    name = input("Enter student name: ").strip()
    courses_input = input("Enter completed courses (comma-separated): ").strip()
    completed_courses = {c.strip() for c in courses_input.split(",") if c.strip()}
    gpa = float(input("Enter GPA: ").strip())

    student = {"name": name, "completed_courses": completed_courses, "GPA": gpa}

    inferred = forward_chaining(student)

    while True:
        goal = input("\nBackward chaining — enter a course to check (or 'exit'): ").strip()
        if goal.lower() == "exit":
            print("Goodbye!")
            break
        print()
        result = backward_chaining(student, goal, inferred)
        print(f"\nResult: {'PROVED ✓' if result else 'NOT PROVED ✗'}\n")


# -------------------------------
# Main Entry Point
# -------------------------------
if __name__ == "__main__":
    # --- Required: 3 predefined test cases ---
    queries = [
        "Machine Learning Basics",   # Alice: should PROVE
        "Advanced AI",               # Bob:   should PROVE (Data Structures inferred → Algorithms → Advanced AI)
        "Advanced AI",               # Carol: should NOT PROVE (GPA < 2.5)
    ]

    for student, query in zip(test_students, queries):
        run_student(student, query)

    # --- Bonus: Interactive mode ---
    print("\n" + "=" * 60)
    choice = input("Launch interactive mode? (yes/no): ").strip().lower()
    if choice == "yes":
        interactive_mode()
        