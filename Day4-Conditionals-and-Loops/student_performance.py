from statistics import mean


SUBJECTS = ("Python", "DBMS", "Mathematics")
PASS_MARK = 35


def read_number(prompt, low, high):
    while True:
        try:
            number = int(input(prompt))
        except ValueError:
            print("Please enter a whole number.")
            continue

        if low <= number <= high:
            return number

        print(f"Enter a number from {low} to {high}.")


def grade(average):
    if average >= 90:
        return "A+"
    if average >= 80:
        return "A"
    if average >= 70:
        return "B"
    if average >= 60:
        return "C"
    if average >= 50:
        return "D"
    return "E"


def read_student(index):
    print(f"=== Student {index} ===")
    name = input("Name: ").strip() or f"Student {index}"

    marks = []
    for subject in SUBJECTS:
        mark = read_number(f"{subject} (0-100): ", 0, 100)
        marks.append(mark)

    average = mean(marks)
    passed = min(marks) >= PASS_MARK

    return {
        "name": name,
        "marks": marks,
        "total": sum(marks),
        "average": average,
        "passed": passed,
        "grade": grade(average) if passed else "F",
    }


def print_report(student):
    print("Marks:", student["marks"])
    print("Total:", student["total"])
    print(f"Average: {student['average']:.2f}")
    print("Grade:", student["grade"])
    print("Result:", "PASS" if student["passed"] else "FAIL")


def print_summary(students):
    ranked = sorted(students, key=lambda student: student["total"], reverse=True)
    highest = ranked[0]["total"]
    toppers = [s["name"] for s in ranked if s["total"] == highest]
    passed = sum(s["passed"] for s in students)
    average = mean(s["average"] for s in students)

    print("=== CLASS ANALYSIS ===")
    print(f"Class average: {average:.2f}")
    print("Students passed:", passed)
    print("Students failed:", len(students) - passed)
    print("Highest total:", highest)
    print("Topper(s):", ", ".join(toppers))

    print("=== Student Ranking ===")
    previous_total = None

    # Students with equal totals share the same rank.
    for position, student in enumerate(ranked, 1):
        total = student["total"]
        if total != previous_total:
            rank = position
            previous_total = total

        print(f"{rank}. {student['name']} - {total}")


def main():
    count = read_number("Number of students: ", 1, 1000)
    students = []

    for index in range(1, count + 1):
        student = read_student(index)
        students.append(student)
        print_report(student)

    print_summary(students)


if __name__ == "__main__":
    main()
