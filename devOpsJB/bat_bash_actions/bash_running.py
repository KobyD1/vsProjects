
import os
from pathlib import Path
import subprocess

script_path = Path(__file__).resolve().parent / "create_and_rename.sh"

# add git bash bin file to enviroment variables 

git_bin = Path(r"C:\Program Files\Git\bin")
if (git_bin / "bash.exe").is_file():
    os.environ["PATH"] = f"{git_bin}{os.pathsep}{os.environ.get('PATH', '')}"

result = subprocess.run(
    ["sh", str(script_path)],  # define the bash 
    cwd=script_path.parent,   # the folder that the script will run from 
    capture_output=True,       # capturing the output to result object  
    text=True,                 # return the output as text file      
    check=True,                 # verify for failure at bash running 
)
print(result.stdout)

