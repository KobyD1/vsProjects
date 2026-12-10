set_1 = {"a","b","c","d"}
set_2 = {"e","f","c","d"}


list_1 = ["a","b","c","d"]
list_2 = ["e","f","c","d"]

list_1_as_set = set(list_1)
list_2_as_set = set(list_2)

diff_set_cast = list_1_as_set - list_2_as_set
xor_set = set_1 ^ set_2
diff_set = set_1-set_2
print (xor_set)
