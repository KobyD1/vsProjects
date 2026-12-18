


import os
from pathlib import Path
import shutil

from logs_analyzer.utils.logs_parser import logParser
from logs_analyzer.utils.disk_managment import diskManagment

logs_utils = logParser()
disk_utils = diskManagment(True)
disk_utils.get_disk_ussage()
default_base = Path.cwd()
base_dir = default_base / "exceises"/"files_exec"
current_path = Path(__file__).parent



dest = disk_utils.create_folder_and_files_into(3,4)
src = current_path / "bruteForce_crash_Logs.log"
assert src.exists(), f"Missing source: {src}"
shutil.copy2(src, dest)

# logs_files = logs_utils.get_logs_file(dest)
# logs_utils.get_kernel_panic(logs_files,"Kernel panic")

disk_utils.get_disk_ussage()





print ("Code End")


