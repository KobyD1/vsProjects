

from datetime import datetime


month_num = datetime.now().month 
day_num = datetime.now().day

day_name = datetime.now().strftime("%A")
month_name = datetime.now().strftime("%B")
print (f"month_num = {month_num} , month_name = {month_name}")
print (f"day_num = {day_num} , day_name = {day_name}")