# 1 digit - start with 0 , end with the digit 
# 2 digits - start with first number , end with second number
# 3 - digits -  start with first number , end with second number , with sterp according the third number 
count = 0
while count < 100:
    print(f"**interaction {count + 1}: the value of count is {count}")
    if count ==2:
        count += 1
        continue
    print(f"**interaction {count + 1}: the new value of count is {count}")
    if count == 3:
        break
    count += 1

# while loop

num = 1
counter = 25
count = 0

while count < counter and count < 100:
    result = num % 5
    print(f"**interaction {count + 1}: num={num}, result={result}, counter={counter}")
    num += 1
    count += 1

