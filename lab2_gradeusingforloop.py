for i in range(1):
    score = float(input("Please enter your marks (0–100): "))

    def get_grade(score):
        if score >= 80:
            return "A"
        elif score >= 60:
            return "B"
        elif score >= 40:
            return "C"
        else:
            return "Fail"

    grade = get_grade(score)
    print(f"You scored {score} and your grade is: {grade}")