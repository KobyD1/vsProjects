file = "notes.txt"

with open(file, "w", encoding="utf-8") as f:
    f.write("first line \n")
    f.write("second line \n")
    f.write("third line \n")


with open(file, "r", encoding="utf-8") as f:
    lines = f.readlines()

with open("notes.txt", "r", encoding="utf-8") as f:
    lines = f.read().splitlines()   # without the /n


print(lines)
