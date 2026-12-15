import os
import time


path = os.getcwd() 
os.makedirs(f"{path}\demo_v2",exist_ok=True)
current_ms = str(time.time() * 1000)
current_ms=current_ms[-4:]

os.makedirs(f"{path}\demo_{current_ms}")
os.mkdir(f"..\\my_folder_jb") # .. represent the root folder 



print (path)