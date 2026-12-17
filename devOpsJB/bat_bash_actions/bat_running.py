from pathlib import Path
import subprocess

bat_path = Path(__file__).resolve().parent / "rename.bat"

result = subprocess.run(
    ["cmd.exe", "/c", str(bat_path), "renamed_by_bat.txt","1.txt", ],
    cwd=bat_path.parent,
    capture_output=True,
    text=True,
    check=True,
)

print(result.stdout)

