



from pathlib import Path
import shutil
from utils_18122026.file_utils import fileUtils
from utils_18122026.disk_utils import diskUtils

current_file = Path(__file__)
path_dest = current_file.parent/"files_to_analyze"
disk_oper = diskUtils()
file_utils = fileUtils(path_dest)
user_home = Path.home() 
ip_to_find = "185.231.219.77"
kernel_text =  "Kernel panic"
disk_ussage= 0.6
# need to verify source files exist at home/temp  
src_file_logs = user_home / "temp" / "brureforce.log"
src_file_data = user_home / "temp" / "employees_data_v3.txt"


disk_oper.get_disk_ussage()
path_dest = disk_oper.create_folder_and_files(3,4,path_dest)
shutil.copy2 (src_file_logs, path_dest/"bruteForce_crash_Logs.log")
shutil.copy2 (src_file_data, path_dest/"data.text")

file_utils.get_text_from_logs(kernel_text,path_dest/"bruteForce_crash_Logs.log")
file_utils.get_text_from_logs(ip_to_find,path_dest/"bruteForce_crash_Logs.log")



total,used,free = disk_oper.get_disk_ussage()
if (used/total>disk_ussage):
    print ("Disk ussage is above the break point")

else:
     print ("Disk ussage is normal")


print ("Code End")
