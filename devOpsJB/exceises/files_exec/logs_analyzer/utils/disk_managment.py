import os
from pathlib import Path
import shutil


class diskManagment():

    def __init__(self, is_windows):
        self.is_windows = is_windows

    def get_disk_ussage(self):
        
        usage = shutil.disk_usage(".")

        gb = 1024**3  # GiB 

        print(f"Total: {usage.total / gb:.2f} GiB")
        print(f"Used:  {usage.used / gb:.2f} GiB")
        print(f"Free:  {usage.free / gb:.2f} GiB")


    def create_folder_and_files_into(self,text_amount,logs_amount):
        default_base = Path.cwd()
        dest = default_base / "exceises"/"files_exec"/"files"
        os.makedirs(dest,exist_ok=True)
        print (f"folders createed in {dest}")
        for i in range (text_amount):
            with open(f"{dest}/text_{i}.txt", "w", encoding="utf-8") as f:
                f.write("Demo text \n")
                f.close

        for i in  range (logs_amount):
            with open(f"{dest}/logs_{i}.logs", "w", encoding="utf-8") as f:
                        f.write("logs text \n")
                        f.close

        return dest
   
        
