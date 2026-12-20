from pathlib import Path
import subprocess

bat_path = Path(__file__).parent / "script_no_arg.bat"
print(f"&& BAT exists: {bat_path.exists()} | Path: {bat_path}")

result = subprocess.run(
    ["cmd.exe", "/c", str(bat_path)],
    cwd=str(bat_path.parent),
    capture_output=True,
    text=True,
    encoding="utf-8",
    errors="replace",  # error printing 
)

print(f"&& Return code: {result.returncode}")
print(f"&& STDOUT: {result.stdout!r}")
print(f"&& STDERR: {result.stderr!r}")
