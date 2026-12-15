from pathlib import Path
import shutil


usage = shutil.disk_usage(".")

gb = 1024**3  # GiB 

print(f"Total: {usage.total / gb:.2f} GiB")
print(f"Used:  {usage.used / gb:.2f} GiB")
print(f"Free:  {usage.free / gb:.2f} GiB")
