

import os


file_text_name = "notes_with_text1.txt" #  create file with text , into diffrent lines 
with open(file_text_name, "w", encoding="utf-8") as f:
    f.write(f"Line1\n")
    f.write(f"Line2\n")
    f.write(f"Line3\n")


with open (file_text_name,"r", encoding="utf-8") as f:
    content = f.read()
    lines = f.readline()

    f.close() 


file = "notes.txt"
with open(file, "w", encoding="utf-8") as f:
    f.write("first line \n")
    f.write("second line \n")
    f.write("third line \n")
with open(file, "r", encoding="utf-8") as f:
    lines = f.readlines()

with open("notes.txt", "r", encoding="utf-8") as f:
    lines_no_chars = f.read().splitlines() 
print (content)

path = os.getcwd()
files_all = os.walk(".")
files = os.listdir(path)
print (files)
print (files_all)


    
