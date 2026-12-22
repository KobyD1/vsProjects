import subprocess
from pathlib import Path

# Find the Bash script
script = Path(__file__).parent / "script_bash.sh"

linux_path = "/mnt/" + script.drive[0].lower() + script.as_posix()[2:]

text = subprocess.run(["wsl","bash",linux_path],
               capture_output=True,
               text = True
               
               )



print (text.stdout)
