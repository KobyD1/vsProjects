from pathlib import Path
import statistics
import yaml
# getting the file dynamic
current_file = Path(__file__)
file  = current_file.parent/"example_2.yaml"




with open(file, "r", encoding="utf-8") as f:
    content = yaml.safe_load(f)

student = content["student"]
grades = content["grades"]
average_grade = statistics.mean(grades)
is_female = content["isFemale"]

print(f"**student: {student}**")
print(f"**grades: {grades}**")
print(f"**average grade: {average_grade}**")
print(f"**is female: {is_female}**")
print(f"**code end**")