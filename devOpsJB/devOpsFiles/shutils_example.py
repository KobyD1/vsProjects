from pathlib import Path
import shutil


src_file = Path.cwd()/"notes_1.txt"
dst_file = Path.cwd()/"target"/ "notes_2.txt" 

if src_file.exists():
     dst_file.parent.mkdir(parents=True, exist_ok=True)
     shutil.copy2(src_file, dst_file)


