# try:
#     number = int(input("Enter a number: "))
#     result = 100 / number
#     print(f" the results is {result}")

# except Exception as e:
#     print("An error occurred:", e)

# finally:
#     print("Program finished")

try : 
    number = int(input("Enter a number(0 is not supprted ):"))
    result = 100 / number
    print(f" the results is {result}")

except Exception as e :
    number = number+1 
    result = 100/number 
    print (result)

finally:



    print("Program finished")