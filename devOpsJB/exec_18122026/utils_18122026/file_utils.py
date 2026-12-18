

class fileUtils():

    def __init__(self, path):
        self.path = path

    def get_text_from_logs(self,text_to_find,path):
        print (f"Analyze the file into {self.path}  for {text_to_find}")
        print (f"Trying to use {self.path}")
        with open(path, "r", encoding="utf-8") as f:
            lines = f.read().splitlines() 

        for line in lines:
            if text_to_find in line:
                print (f"#### text found {text_to_find}###")
                break

        