



from pathlib import Path

from utils_18122026.file_utils import fileUtils
from utils_18122026.disk_utils import diskUtils

current_file = Path(__file__)
path = current_file.parent/"files_to_analyze"
disk_oper = diskUtils()
file_oper = fileUtils()

disk_oper.get_disk_ussage()
disk_oper.create_folder_and_files(3,4,path)


disk_oper.get_disk_ussage()
