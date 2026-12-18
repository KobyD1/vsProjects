



from pathlib import Path
import shutil

from utils_18122026.file_utils import fileUtils
from utils_18122026.disk_utils import diskUtils

current_file = Path(__file__)
path_dest = current_file.parent/"files_to_analyze"
disk_oper = diskUtils()
file_oper = fileUtils()
user_home = Path.home()  
# need to verify source files exist at home/temp  
src_file = user_home / "temp" / "brureforce.log"

disk_oper.get_disk_ussage()
path_dest = disk_oper.create_folder_and_files(3,4,path_dest)
shutil.copy2 (str(src_file), str(path_dest/"bruteForce_crash_Logs.log"))





disk_oper.get_disk_ussage()
