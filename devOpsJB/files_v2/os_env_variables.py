import os



if os.getenv("MY_NAME") is None:  # create env variable 
    os.environ["MY_NAME"] = "David"

print(os.getenv("MY_NAME"))
name = os.getenv("MY_NAME", "Guest")  # if not exist will return guest 
print(f"Hello {name}")

print(os.getenv("path"))
