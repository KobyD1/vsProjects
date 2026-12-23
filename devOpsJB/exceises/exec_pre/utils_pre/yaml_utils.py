from pathlib import Path

import yaml


class yamlUtils:


    def __init__(self,file_name):
        self.file_name = file_name
        current_file = Path(__file__)
        file  = current_file.parent.parent/str(file_name)

        with open(file, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f)
        self.data = data

    def get_users(self):
        users_yaml = self.data["users"]
        if len(users_yaml)==0 : 
            print ("Users did not found into YAML file")
        return users_yaml

    
    def get_files(self):
        files_yaml = self.data["files"]
        if len(files_yaml)==0 : 
            print ("Users did not found into YAML file")
        return files_yaml
    
    
    def get_text_to_find(self):
        pass

