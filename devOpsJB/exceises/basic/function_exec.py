# we have list with 3 grades 
#     we want to calculate if any grade is above 90 
#     and if so we will print "excellent" otherwise we will print "not excellent"
# adding factor with 10 points id the grade is > 90 
# calculate the total factor 


def grade_calc(grade):
    demo =  ""
    if grade > 90:
        print ("excellent")
        factor = 10
        return factor,grade    # example of returning multiple values from function
    else:
        print ("not excellent")
        return 0, grade

    # return factor 

def demo_fanction():
    print ("this is demo function")

grades = [91, 80, 70,65, 95, 100]
total_factor = 0 

for grade in grades:

    factor,grade_from_function  = grade_calc(grade)
    total_factor += factor
    a= a+1

print (f"the total factor is {total_factor}")

