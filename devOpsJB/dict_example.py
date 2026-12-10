# start ande stop by {}
# , must be between each key-value pairs
# : must be between key to value  

person_1 = {
    "first_name":"Leo",
    "is_artist":False,
    "last_name":"Messi",
    "age":34

}
person_2 = {
    "first_name":"John",
    "last_name":"Due",
    "is_artist":True,
    "age":44

}

person_1_name = person_1["first_name"]
person_1_updated = person_1.get("First_name","Leonid")
person_1["first_name"] = "Leonal"
person_1["Country"] = "Spain"


if person_1.get("age",0) < person_2.get("age",0):

    print ("Person 1 is older")

print ("code end")


