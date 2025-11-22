
marks = float(input("Enter marks obtained: "))
total = float(input("Enter total marks: "))

percentage = (marks / total) * 100

print(f"\nPercentage: {percentage:.2f}%")

if percentage >= 90:
    grade = "A"
elif percentage >= 75:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 40:
    grade = "D"
else:
    grade = "F (Fail)"

print("Grade:", grade)