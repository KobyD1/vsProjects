

import os
import shutil


class diskUtils():
    def __init__(self):
        pass


    def get_disk_ussage(self):
        usage =shutil.disk_usage(".")
        gb = 1024**3  # GiB 

        print(f"Total: {usage.total / gb:.2f} GiB")
        print(f"Used:  {usage.used / gb:.2f} GiB")
        print(f"Free:  {usage.free / gb:.2f} GiB")

        return usage.total,usage.used,usage.free

    def create_folder_and_files(self,logs_amount,data_amount,folder_path):
        os.makedirs(f"{folder_path}",exist_ok=True)
        print (f" folder created at {folder_path}")

        for i in range(logs_amount):
            with open(f"{folder_path}\logs_{i}.log", "w", encoding="utf-8") as f:
                print (f" creating  file  at {folder_path}")

                f.write("first line log \n")
                f.write("second line log\n")
                f.write("third line log\n")

        for i in range(data_amount):
          with open(f"{folder_path}\data_{i}.text", "w", encoding="utf-8") as f:
            print (f" creating  file  at {folder_path}")

            f.write("first line data \n")
            f.write("second line data\n")
            f.write("third line data\n")

        return folder_path



