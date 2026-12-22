from pathlib import Path
import statistics
import yaml
# getting the file dynamic
current_file = Path(__file__)
file  = current_file.parent/"example_boolean.yaml"


with open(file, "r", encoding="utf-8") as f:
    data = yaml.safe_load(f)


with open(file, "r", encoding="utf-8") as f:
    data_by_load = yaml.load(f, Loader=yaml.FullLoader)


student = data["student"]

is_adult = student["is_adult"]
print (f"is_adult : {is_adult}")

is_active = student["is_active"]
print (f"is_active : {is_active}")

has_pass = student["has_pass"]
print (f"has_pass : {has_pass}")

has_paid = student["has_paid"]
print (f"has_paid : {has_paid}")



print ("end code")


