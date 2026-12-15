import os
from pathlib import Path
default_base = Path.home() / "automation_workspace" # getting the home path 
parent_dir = default_base.parent # getting one level up 
current_path= Path.cwd()
print (f"current path = {current_path}")
reports_dir = parent_dir / "automation_workspace"/"reports" / "monthly"
reports_dir.mkdir(parents=True, exist_ok=True)
target_file = reports_dir / "summary.csv"
print("path", target_file)
