"""Student Grade Analyzer: reads student marks and prints grade reports."""

SUBJECTS = ["Python", "Mathematics", "AI/ML"]
MIN_MARK = 0
MAX_MARK = 100
PASS_MARK = 35
MAX_STUDENTS = 500


def get_student_count():
    """Ask until the user enters a whole number between 1 and MAX_STUDENTS."""
    while True:
        text = input("Enter the number of students: ").strip()
        try:
            count = int(text)
        except ValueError:
            print("  Invalid input. Please enter a whole number (e.g. 3).")
            continue
        if count < 1:
            print("  The number of students must be at least 1.")
        elif count > MAX_STUDENTS:
            print(f"  Please enter {MAX_STUDENTS} or fewer students.")
        else:
            return count


def get_student_name(number, existing_names):
    """Ask until the user enters a non-empty name that is not a duplicate."""
    while True:
        name = input(f"Enter name of student {number}: ").strip()
        if not name:
            print("  Name cannot be empty.")
        elif name.lower() in existing_names:
            print("  That name has already been entered. Use a different name.")
        else:
            return name


def get_mark(subject):
    """Ask until the user enters a number from 0 to 100."""
    while True:
        text = input(f"  Marks in {subject} (0-100): ").strip()
        try:
            mark = float(text)
        except ValueError:
            print("  Invalid input. Please enter a number.")
            continue
        # "nan" and "inf" convert to float, so the range check must reject them.
        if MIN_MARK <= mark <= MAX_MARK:
            return mark
        print(f"  Marks must be between {MIN_MARK} and {MAX_MARK}.")


def calculate_total(marks):
    """Return the sum of all subject marks."""
    return sum(marks.values())


def calculate_average(total, count):
    """Return total / count, or 0 if count is zero (avoids division by zero)."""
    if count == 0:
        return 0.0
    return total / count


def assign_grade(average):
    """Return a letter grade for an average mark."""
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def has_passed(marks):
    """A student passes only if every subject mark is at least PASS_MARK."""
    return all(mark >= PASS_MARK for mark in marks.values())


def build_student_record(name, marks):
    """Combine a name and marks into one dictionary with all results."""
    total = calculate_total(marks)
    average = calculate_average(total, len(marks))
    return {
        "name": name,
        "marks": marks,
        "total": total,
        "average": average,
        "grade": assign_grade(average),
        "passed": has_passed(marks),
    }


def calculate_class_summary(students):
    """Return a dictionary of class-level statistics."""
    total_students = len(students)
    passed = sum(1 for s in students if s["passed"])
    average_sum = sum(s["average"] for s in students)
    top = max(students, key=lambda s: s["total"]) if students else None
    return {
        "total_students": total_students,
        "passed": passed,
        "failed": total_students - passed,
        "class_average": calculate_average(average_sum, total_students),
        "top_student": top,
    }


def display_student_report(student):
    """Print one student's report."""
    print("\n" + "=" * 40)
    print(f"Student Report: {student['name']}")
    print("=" * 40)
    for subject, mark in student["marks"].items():
        print(f"  {subject:<12}: {mark:6.2f}")
    print("-" * 40)
    print(f"  {'Total':<12}: {student['total']:6.2f} / {MAX_MARK * len(SUBJECTS)}")
    print(f"  {'Average':<12}: {student['average']:6.2f}")
    print(f"  {'Grade':<12}: {student['grade']}")
    print(f"  {'Result':<12}: {'PASS' if student['passed'] else 'FAIL'}")


def display_class_summary(summary):
    """Print the class summary."""
    print("\n" + "=" * 40)
    print("Class Summary")
    print("=" * 40)
    print(f"  Total students : {summary['total_students']}")
    print(f"  Passed         : {summary['passed']}")
    print(f"  Failed         : {summary['failed']}")
    print(f"  Class average  : {summary['class_average']:.2f}")
    top = summary["top_student"]
    if top:
        print(f"  Top performer  : {top['name']} "
              f"(Total: {top['total']:.2f}, Average: {top['average']:.2f})")
    else:
        print("  Top performer  : N/A")


def main():
    print("=== Student Grade Analyzer ===\n")
    count = get_student_count()

    students = []
    used_names = set()
    for number in range(1, count + 1):
        print(f"\n--- Student {number} of {count} ---")
        name = get_student_name(number, used_names)
        used_names.add(name.lower())
        marks = {subject: get_mark(subject) for subject in SUBJECTS}
        students.append(build_student_record(name, marks))

    for student in students:
        display_student_report(student)
    display_class_summary(calculate_class_summary(students))


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n\nInput cancelled. Exiting.")
