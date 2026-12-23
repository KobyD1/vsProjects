import subprocess


class linuxUtils():
    def __init__(self) -> None:
        pass


    def create_file_if_not_exit(self, files: list[str]) -> None:
        print("trying to create file")

        files_ls = subprocess.run(
            ["wsl", "bash", "-c", "ls"],
            capture_output=True,
            text=True,
        )
        existing_files = files_ls.stdout.splitlines()

        for file in files:
            if file not in existing_files:
                print (f"file {file}  creted  ")

                text = subprocess.run(
                    ["wsl", "bash", "-c", f"touch {file};ls"],
                    capture_output=True,
                    text=True,
            )
            else:
                print (f"file {file} allready exist - did not creted  ")
           



    def create_and_delete_folder(self,folder):
        text = subprocess.run(["wsl", "bash", "-c", f"mkdir {folder} ;ls"],
        
            capture_output=True,
            text=True,
         )
        if folder not in text.stdout:
              print ("something went wrong in create file ")

        text = subprocess.run(["wsl", "bash", "-c", f"rmdir {folder} ;ls"],
            
            capture_output=True,
            text=True,
            )
        if folder  in text.stdout:
            print ("something went wrong in delete file ")
        print ("create and  delete folder success")

        return text.stdout

