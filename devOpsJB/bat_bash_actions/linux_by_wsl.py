import subprocess

result = subprocess.run(["wsl", "bash", "-c", "echo Hello World"],
        capture_output=True,
        text=True
)

output = result.stdout.strip()
print(f"**echo command output: {output}")
result_multiple = subprocess.run(
    ["wsl", "bash", "-c", "pwd; ls; whoami"],
    capture_output=True,
    text=True
)
print(f"**directory, files, and user information: {result_multiple.stdout}")

import subprocess

result = subprocess.run(
    [
        "wsl",
        "bash",
        "-c",
        ' echo "Hello World" ; echo "Goodbye"'
    ],
    capture_output=True,
    text=True
)
print(f"**Hello and goodbye command stderr: {result.stderr}")
print(f"**Hello and goodbye command stdout: {result.stdout}")
