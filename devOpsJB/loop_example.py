# 1 digit - start with 0 , end with the digit 
# 2 digits - start with first number , end with second number
# 3 - digits -  start with first number , end with second number , with sterp according the third number 
for count in range(100):
    print("$$interaction " + str(count + 1) + ": the value of count is " + str(count))
    if count == 2:
        continue
    if count == 3:
        break
    print("$$interaction " + str(count + 1) + ": the new value of count is " + str(count))

# for loop

num = 1
counter = 25
count = 0
while count < counter and count < 100:
    result = num % 5
    print("$$interaction " + str(count + 1) + ": num=" + str(num) + ", result=" + str(result) + ", counter=" + str(counter))
    num += 1
    count += 1

