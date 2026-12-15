

import os
import time


path = os.getcwd()  # getting the current path 

os.makedirs(f"{path}\demo_v2",exist_ok=True)
current_ms = str(time.time() * 1000)
current_ms=current_ms[-4:]
# os.mkdir(f"..\\my_folder")  # going to relative to root folder , if exist failed 
print ("code end")



