#Unit 4 Practical Task: Grade Classifier
name = str(input("Enter your name: ")).upper().title()
marks_a = float(input("Enter your marks for subjectA: "))
marks_b = float(input("Enter your marks for subjectB: "))
marks_c = float(input("Enter your marks for subjectC: "))
average = round((marks_a + marks_b + marks_c) / 3, 2)

if average >= 80:
    grade = "A"
elif average >= 70:
    grade = "B"
elif average >= 60:
    grade = "C"
elif average >= 50:
    grade = "D"
else:
    grade = "F"

if average >= 50:
    status = "Pass"
else:
    status = "Fail"

intervention_flags = []
for subject_name, mark in [("Subject A", marks_a), ("Subject B", marks_b), ("Subject C", marks_c)]:
    if mark < 40:
        intervention_flags.append(f"{subject_name} needs intervention")

print("\n===== REPORT CARD =====")
print(f"Name: {name}")
print(f"Subject A: {marks_a}")
print(f"Subject B: {marks_b}")
print(f"Subject C: {marks_c}")
print(f"Average: {average}")
print(f"Grade: {grade}")
print(f"Status: {status}")
print("Intervention Flags:")
if intervention_flags:
    for flag in intervention_flags:
        print(f" {flag}")
else:
    print("None")
