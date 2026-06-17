# Q. write a program to calculate the
#     grade of a student.

marks = int(input("enter your score"))

if marks >= 90:
    grade="Excellent"
elif marks >= 80:
    grade="A+"
elif marks >= 70:
    grade="B+"
elif marks >= 60:
    grade="B"
elif marks >= 50:
    grade="C"
elif marks >= 40:
    grade="D+"
else:
    grade="Fail"

print(" Grade: ", grade )
   