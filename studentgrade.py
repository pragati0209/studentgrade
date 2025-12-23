import sys

def calculate_grade(avg):
    if 90 <= avg <= 100:
        return "S"
    elif 80 <= avg < 90:
        return "A"
    elif 65 <= avg < 80:
        return "B"
    elif 50 <= avg < 65:
        return "C"
    elif 40 <= avg < 50:
        return "D"
    else:
        return "F"


if len(sys.argv) != 7:
    print("Usage:")
    print("python student_grade.py <name> <department> <semester> <m1> <m2> <m3>")
    sys.exit(1)

name = sys.argv[1]
department = sys.argv[2]
semester = sys.argv[3]
m1 = float(sys.argv[4])
m2 = float(sys.argv[5])
m3 = float(sys.argv[6])

average = (m1 + m2 + m3) / 3
grade = calculate_grade(average)

print("\n--- Student Report ---")
print(f"Name       : {name}")
print(f"Department : {department}")
print(f"Semester   : {semester}")
print(f"Average    : {average:.2f}")
print(f"Grade      : {grade}")
