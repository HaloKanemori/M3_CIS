
# M3P2 Student Exam

#Input
last_name = input("Enter student last name: ")
midterm_grade = float(input("Enter midterm grade: "))
final_exam_grade = float(input("Enter final exam grade: "))

#Process
total_exam_points = (
    (midterm_grade * 0.40)
    + (final_exam_grade * 0.60)
)

#Output
print(last_name, f"{total_exam_points:.2f}")

#copy
#String = string(input("Enter ___: "))
#Float = float(input("Enter ___: "))
#int = int(input("Enter ___: "))
