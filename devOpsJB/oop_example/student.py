class Student:
    def __init__(self, name, in_female, age):
        print ("into Student constructor ")
        self.name = name
        self.in_female = in_female
        self.age = age

    def grade_avg_calc(self, grades):
        print ("into Student grade_avg_calc method ")
        sum = 0 
        for grade in grades:
            print (f"grade = {grade}")
            sum += grade
        avg = sum / len(grades)
        print (f"average = {avg}")
        return avg

    def analyze_student_age(self, age):
        print ("into Student analyze_student_age method ")
        if age < 18:
            print (f"student  is a junior")
        else:
            print (f"student  is an adult")

