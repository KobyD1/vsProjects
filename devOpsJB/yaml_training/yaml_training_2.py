from pathlib import Path
import statistics
import yaml
# getting the file dynamic
current_file = Path(__file__)
file  = current_file.parent/"example_2.yaml"




with open(file, "r", encoding="utf-8") as f:
    content = yaml.safe_load(f)

student = content["student"]

print(f"&&code end")