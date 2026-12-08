# Simple Student Grade Calculator

student_name = input("Enter your name: ").strip()

# Keep asking for a name if the user enters only spaces.
while student_name == "":
    print("Name cannot be empty. Please try again.")
    student_name = input("Enter your name: ").strip()

subject_marks = []

# Get the marks for 3 subjects.
for subject_number in range(1, 4):
    while True:
        try:
            marks = float(input(f"Enter marks for subject {subject_number}: "))

            # Marks must be from 0 to 100.
            if 0 <= marks <= 100:
                subject_marks.append(marks)
                break
            else:
                print("Invalid marks. Please enter a value from 0 to 100.")

        except ValueError:
            print("Invalid input. Please enter a number.")

# Calculate the total and average marks.
total_marks = sum(subject_marks)
average_marks = total_marks / 3

# Find the grade using the average.
if average_marks >= 90:
    grade = "A"
elif average_marks >= 75:
    grade = "B"
elif average_marks >= 50:
    grade = "C"
else:
    grade = "Fail"

# Display the result.
print("\nStudent Result")
print("Name:", student_name)
print("Total:", total_marks)
print("Average:", round(average_marks, 2))
print("Grade:", grade)
