from pathlib import Path
import subprocess

bat_path = Path(__file__).resolve().parent / "script_no_arg.bat"
print("BAT exists:", bat_path.exists(), "| Path:", bat_path)

result = subprocess.run(
    ["cmd.exe", "/c", str(bat_path)],
    cwd=str(bat_path.parent),
    capture_output=True,
    text=True,
    encoding="utf-8",
    errors="replace",  # error printing 
)

print("Return code:", result.returncode)
print("STDOUT:", repr(result.stdout))
print("STDERR:", repr(result.stderr))
