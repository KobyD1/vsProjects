from pathlib import Path
folder = Path.cwd()
direct_text = [p for p in folder.glob("*.py") if p.is_file()]
print ("************")
print (folder.iterdir())
for p in folder.iterdir():
    if p.is_file():
        print(p.name)
for p in folder.iterdir():
    if p.is_file() and p.suffix == ".txt":
        print(f"with suffix {p.name}")
# print("direct_text:", direct_text)
