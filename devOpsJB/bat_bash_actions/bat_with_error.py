from pathlib import Path
import subprocess

bat_path = Path(__file__).resolve().parent / "rename.bat"

try:
  result = subprocess.run(
      [
          "cmd.exe",
          "/c",
          str(bat_path),
          "renamed_example.txt",
          "renamed_by_bat.txt",
      ],
      cwd=bat_path.parent,
      capture_output=True,
      text=True,
      check=True,
  )
  print(result.stdout)
except subprocess.CalledProcessError as e:
  print("exit code:", e.returncode)
  print("stdout:", e.stdout)
  print("stderr:", e.stderr)
