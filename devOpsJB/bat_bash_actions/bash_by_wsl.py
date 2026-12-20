import subprocess
from pathlib import Path

# Find the Bash script
script = Path(__file__).parent / "script_bash.sh"

# Convert Windows path to Linux path
linux_path = "/mnt/" + script.drive[0].lower() + script.as_posix()[2:]

# Run Bash script
result = subprocess.run( ["wsl", "bash", linux_path],
   
    capture_output=True,
    text=True
)

print(f"**the output is {result.stdout}")
print(f"**the return code is {result.returncode}")