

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

    def create_folder_and_files(self,logs_amount,data_amount,)

