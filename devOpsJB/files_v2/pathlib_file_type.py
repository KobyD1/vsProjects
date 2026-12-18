from pathlib import Path

running_folder = Path.cwd()
current_file = Path(__file__)
current_folder = current_file.parent



direct_text = [p for p in running_folder.glob("*.txt") if p.is_file()]

for p in running_folder.iterdir():
  if p.is_file():
    print(p.name)

for p in running_folder.iterdir():
  if p.is_file() and p.suffix == ".txt":
    print(f"with suffix {p.name}")

print("direct_text:", direct_text)
