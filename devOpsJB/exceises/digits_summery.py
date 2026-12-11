import math


num = 234

sqr = math.sqrt(9)
num_as_str  = str(num)
l = len(num_as_str)
if l ==3:
    summery = 0 
    for i in range (l):
        digit = int(num_as_str[i])
        summery += digit

else:
    print ("Analyzed number is not 3 digits length ")

print (f"the summery of {num} digits is {summery} ")
