from pathlib import Path
import statistics
import yaml
# getting the file dynamic
current_file = Path(__file__)
file  = current_file.parent/"example.yaml"




with open(file, "r", encoding="utf-8") as f:
    data = yaml.safe_load(f)


student = data["student"]
student_name = data["student"]["name"]
grades = data["grades"]

average = statistics.mean(grades)
print (average)
print ("end code")


