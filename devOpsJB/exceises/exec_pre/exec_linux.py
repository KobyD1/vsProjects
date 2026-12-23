



from utils_pre.yaml_utils import yamlUtils
from utils_pre.linux_utils import linuxUtils


yaml_utils = yamlUtils("config.yaml")
linux_utils = linuxUtils()

files_from_yaml = yaml_utils.get_files()
linux_utils.create_file_if_not_exit(files_from_yaml)
linux_utils.create_and_delete_folder("folder_1")


print ("code end")
