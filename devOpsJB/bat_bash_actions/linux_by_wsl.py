import subprocess

result = subprocess.run(["wsl", "bash", "-c", "echo Hello World"],
        capture_output=True,
        text=True
)

output = result.stdout.strip()
print(output)
result_multiple = subprocess.run(
    ["wsl", "bash", "-c", "pwd; ls; whoami"],
    capture_output=True,
    text=True
)

# print(result_multiple.stdout)

