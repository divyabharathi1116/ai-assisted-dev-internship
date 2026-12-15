"""Student Grade Calculator - Generated and improved from a structured prompt.

Accepts marks for five subjects (0 to 100), validates all inputs,
calculates total and average marks, and displays the final grade.
"""


def get_valid_mark(subject_number):
    """Prompt for a single subject mark between 0 and 100."""
    while True:
        raw_input = input(f"Enter marks for subject {subject_number} (0-100): ").strip()
        try:
            mark = float(raw_input)
        except ValueError:
            print("Invalid input. Please enter a numeric value.")
            continue

        if 0 <= mark <= 100:
            return mark
        print("Invalid marks. Please enter a number between 0 and 100.")


def determine_grade(average):
    """Return the letter grade based on the average mark."""
    if average >= 90:
        return "A"
    elif average >= 75:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "Fail"


def main():
    """Collect five subject marks, compute results, and print the grade."""
    print("=== Student Grade Calculator (5 Subjects) ===")
    marks = []

    for subject_number in range(1, 6):
        marks.append(get_valid_mark(subject_number))

    total = sum(marks)
    average = total / len(marks)
    grade = determine_grade(average)

    print("\n--- Student Result ---")
    print(f"Marks: {marks}")
    print(f"Total Marks: {total:.2f} / 500")
    print(f"Average Marks: {average:.2f}")
    print(f"Grade: {grade}")


if __name__ == "__main__":
    main()
