file_name = "notes.txt" #  Create empty file in  directory
open(file_name, "w", encoding="utf-8").close()

file_text_name = "notes_with_text.txt" #  create file with text 
with open(file_text_name, "w", encoding="utf-8") as f:
  f.write(f"Sample Example content for {file_name}\n")

#  read file text  
with open(file_text_name, "r", encoding="utf-8") as f:
  content = f.read()
  f.close() # close already auto done by with open   
  print(f"file content {content}")


file = "notes_line.txt"
with open(file, "w", encoding="utf-8") as f:
  f.write("first line \n")
  f.write("second line \n")
  f.write("third line \n")
with open(file, "r", encoding="utf-8") as f:
  lines = f.readlines()
with open(file, "r", encoding="utf-8") as f:
  lines = f.read().splitlines()  # without the /n
print ("%%%% file content by lines %%%%%")
print(lines)



