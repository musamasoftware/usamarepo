def calculate_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    else:
        return "F"

def print_student_result(name, scores):
    print("-------------------------")
    print(f"Student: {name}")
    subjects = ["Math", "Physics", "Chemistry"]
    for subject, score in zip(subjects, scores):
        print(f"{subject}: {score}")
    total = sum(scores)
    percentage = total / len(scores)
    grade = calculate_grade(percentage)
    print(f"Grade: {grade}")

# Sample data
students = {
    "John": [70, 75, 80],
    "Mike": [60, 65, 55],
    "Emma": [100, 98, 95]
}

for name, scores in students.items():
    print_student_result(name, scores)