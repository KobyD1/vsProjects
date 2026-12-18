from pathlib import Path
import shutil



disk_ussage =shutil.disk_usage(".")




usage = shutil.disk_usage(".")

gb = 1024**3  # GiB 

print(f"Total: {usage.total / gb:.3f} GiB")
print(f"Used:  {usage.used / gb:.3f} GiB")
print(f"Free:  {usage.free / gb:.3f} GiB")
