from pathlib import Path
import shutil

# copyu file including meeta data 
src_file = Path.cwd()/"notes.txt"

dst_file = Path.cwd()/ "dest"/"notes.txt" 
if src_file.exists():
    dst_file.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src_file, dst_file)

#  copy folder including files in folder 
shutil.copytree(Path.cwd()/ "dest", "project_data_backup", dirs_exist_ok=True)

# delete exist file and copy file 
shutil.move(Path.cwd()/ "dest"/"notes.txt" , Path.cwd()/"by_move.txt")

# move can be done on folder 
# shutil.move(Path.cwd()/ "dest" , Path.cwd()/"backup_by_move")

# delete all folder and content inside 
shutil.rmtree(Path.cwd()/"backup_by_move")

