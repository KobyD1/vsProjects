nums = [4,6,7,2123,0,78,98]


for num in nums:
    if num ==0:
        print ("zero found no action needed")
    else: 
        print (num)
        num_new = num *10 
        print (num_new)

l = len(nums)
nums.append(23)  # adding value to list allways at the end of the list 
nums.insert(3,43434)  # adding object at dediceted position into list 

num_to_find = 4

if num_to_find in nums :


    index = nums.index(num_to_find)
    print (f"num to find found at index :{index}")


object_in_index = nums[5]
sub_list = nums[2:5]
object_from_last = nums[-2]

print ("end")