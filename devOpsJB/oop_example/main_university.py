


from student import Student


grades_2 = [45,66,77,77,56,90,100]
age_1 = 30
grades_1 = [45,67,77,88,90,100]
student_1 = Student("John Due",False,age_1)
student_2 = Student("Jane Due",True,45)
student_1.grade_avg_calc(grades_1)
student_2.grade_avg_calc(grades_2)
student_1.analyze_student_age(age_1)


