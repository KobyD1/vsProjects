import os


env_variable = os.getenv("MY_NAME","David")   # get with default value 
os.environ["MY_ENV"] = "David" #  set Env. variable 

path = os.getenv("Path")       # get Env. variable 
print (path) 